#!/usr/bin/env python3
"""
Slack Integration Service for Launch Dashboard
"""

import os
import json
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import re

class SlackService:
    def __init__(self):
        self.bot_token = os.getenv('SLACK_BOT_TOKEN')
        self.user_token = os.getenv('SLACK_USER_TOKEN')  # For reading private channels
        self.base_url = "https://slack.com/api"
        
        # Default channels to monitor (can be configured)
        self.monitored_channels = [
            'incidents',
            'deployments', 
            'alerts',
            'general',
            'engineering',
            'ops-updates',
            'launch-updates'
        ]
        
        # Keywords to filter for operational relevance
        self.operational_keywords = [
            'incident', 'outage', 'down', 'error', 'alert', 'critical',
            'deploy', 'deployment', 'release', 'launch', 'rollback',
            'sev-1', 'sev-2', 'sev1', 'sev2', 'p0', 'p1',
            'maintenance', 'scheduled', 'emergency'
        ]
    
    def is_configured(self) -> bool:
        """Check if Slack is properly configured"""
        return bool(self.bot_token or self.user_token)
    
    def test_connection(self) -> Dict[str, Any]:
        """Test Slack API connection"""
        if not self.is_configured():
            return {
                'success': False,
                'error': 'No Slack token configured'
            }
        
        try:
            token = self.bot_token or self.user_token
            headers = {'Authorization': f'Bearer {token}'}
            
            response = requests.get(f'{self.base_url}/auth.test', headers=headers, timeout=10)
            data = response.json()
            
            if data.get('ok'):
                return {
                    'success': True,
                    'team': data.get('team'),
                    'user': data.get('user'),
                    'url': data.get('url')
                }
            else:
                return {
                    'success': False,
                    'error': data.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_channels(self) -> List[Dict[str, Any]]:
        """Get list of available channels"""
        if not self.is_configured():
            return []
        
        try:
            token = self.bot_token or self.user_token
            headers = {'Authorization': f'Bearer {token}'}
            
            # Get public channels
            response = requests.get(
                f'{self.base_url}/conversations.list',
                headers=headers,
                params={'types': 'public_channel,private_channel', 'limit': 100},
                timeout=10
            )
            
            data = response.json()
            if data.get('ok'):
                channels = []
                for channel in data.get('channels', []):
                    channels.append({
                        'id': channel['id'],
                        'name': channel['name'],
                        'is_private': channel.get('is_private', False),
                        'is_member': channel.get('is_member', False),
                        'purpose': channel.get('purpose', {}).get('value', ''),
                        'member_count': channel.get('num_members', 0)
                    })
                return channels
            
            return []
            
        except Exception as e:
            print(f"Error getting channels: {e}")
            return []
    
    def get_channel_messages(self, channel_id: str, hours_back: int = 24) -> List[Dict[str, Any]]:
        """Get recent messages from a specific channel"""
        if not self.is_configured():
            return []
        
        try:
            token = self.bot_token or self.user_token
            headers = {'Authorization': f'Bearer {token}'}
            
            # Calculate timestamp for messages (24 hours back by default)
            oldest_time = datetime.now() - timedelta(hours=hours_back)
            oldest_ts = oldest_time.timestamp()
            
            response = requests.get(
                f'{self.base_url}/conversations.history',
                headers=headers,
                params={
                    'channel': channel_id,
                    'oldest': oldest_ts,
                    'limit': 50
                },
                timeout=10
            )
            
            data = response.json()
            if data.get('ok'):
                messages = []
                for msg in data.get('messages', []):
                    # Skip bot messages and system messages
                    if msg.get('subtype') in ['bot_message', 'channel_join', 'channel_leave']:
                        continue
                    
                    # Parse message
                    parsed_msg = self._parse_message(msg)
                    if parsed_msg:
                        messages.append(parsed_msg)
                
                return messages
            
            return []
            
        except Exception as e:
            print(f"Error getting messages for channel {channel_id}: {e}")
            return []
    
    def _parse_message(self, msg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Parse a Slack message into a standardized format"""
        try:
            text = msg.get('text', '')
            if not text:
                return None
            
            # Convert Slack timestamp to datetime
            ts = float(msg.get('ts', 0))
            timestamp = datetime.fromtimestamp(ts)
            
            # Extract user info
            user_id = msg.get('user', '')
            
            # Clean up text (remove Slack formatting)
            clean_text = self._clean_slack_text(text)
            
            # Determine if message is operationally relevant
            is_operational = self._is_operational_message(clean_text)
            
            # Extract urgency level
            urgency = self._extract_urgency(clean_text)
            
            return {
                'id': msg.get('ts'),
                'text': clean_text,
                'original_text': text,
                'user_id': user_id,
                'timestamp': timestamp.isoformat(),
                'is_operational': is_operational,
                'urgency': urgency,
                'thread_ts': msg.get('thread_ts'),
                'reactions': msg.get('reactions', [])
            }
            
        except Exception as e:
            print(f"Error parsing message: {e}")
            return None
    
    def _clean_slack_text(self, text: str) -> str:
        """Clean Slack formatting from text"""
        # Remove user mentions
        text = re.sub(r'<@[UW][A-Z0-9]+>', '@user', text)
        
        # Remove channel mentions
        text = re.sub(r'<#[C][A-Z0-9]+\|([^>]+)>', r'#\1', text)
        
        # Remove URLs but keep the text
        text = re.sub(r'<(https?://[^|>]+)\|([^>]+)>', r'\2', text)
        text = re.sub(r'<(https?://[^>]+)>', r'\1', text)
        
        # Remove other formatting
        text = re.sub(r'[*_~`]', '', text)
        
        return text.strip()
    
    def _is_operational_message(self, text: str) -> bool:
        """Determine if a message is operationally relevant"""
        text_lower = text.lower()
        
        # Check for operational keywords
        for keyword in self.operational_keywords:
            if keyword in text_lower:
                return True
        
        # Check for patterns that indicate operational content
        patterns = [
            r'\bsev[- ]?[12]\b',  # SEV-1, SEV-2, etc.
            r'\bp[01]\b',         # P0, P1 priorities
            r'\b(down|outage|incident)\b',
            r'\b(deploy|deployment|release)\b',
            r'\b(alert|critical|urgent)\b'
        ]
        
        for pattern in patterns:
            if re.search(pattern, text_lower):
                return True
        
        return False
    
    def _extract_urgency(self, text: str) -> str:
        """Extract urgency level from message text"""
        text_lower = text.lower()
        
        # High urgency indicators
        high_urgency = ['sev-1', 'sev1', 'p0', 'critical', 'urgent', 'emergency', 'outage', 'down']
        for indicator in high_urgency:
            if indicator in text_lower:
                return 'high'
        
        # Medium urgency indicators
        medium_urgency = ['sev-2', 'sev2', 'p1', 'alert', 'incident', 'deploy', 'maintenance']
        for indicator in medium_urgency:
            if indicator in text_lower:
                return 'medium'
        
        return 'low'
    
    def get_operational_updates(self, hours_back: int = 24) -> Dict[str, Any]:
        """Get operational updates from monitored channels"""
        if not self.is_configured():
            return {
                'updates': [],
                'total': 0,
                'error': 'Slack not configured. Set SLACK_BOT_TOKEN or SLACK_USER_TOKEN environment variable.',
                'auth_required': True,
                'unavailable': True
            }
        
        # Test connection first
        connection_test = self.test_connection()
        if not connection_test['success']:
            return {
                'updates': [],
                'total': 0,
                'error': f'Slack connection failed: {connection_test["error"]}',
                'auth_required': True,
                'unavailable': True
            }
        
        try:
            all_updates = []
            channels = self.get_channels()
            
            # Filter to monitored channels
            monitored = []
            for channel in channels:
                if (channel['name'] in self.monitored_channels or 
                    any(keyword in channel['name'] for keyword in ['incident', 'alert', 'ops', 'deploy'])):
                    monitored.append(channel)
            
            # Get messages from each monitored channel
            for channel in monitored[:5]:  # Limit to 5 channels to avoid rate limits
                messages = self.get_channel_messages(channel['id'], hours_back)
                
                for msg in messages:
                    if msg['is_operational']:
                        all_updates.append({
                            'id': f"{channel['id']}_{msg['id']}",
                            'channel_name': channel['name'],
                            'channel_id': channel['id'],
                            'text': msg['text'],
                            'timestamp': msg['timestamp'],
                            'urgency': msg['urgency'],
                            'user_id': msg['user_id'],
                            'reactions': len(msg.get('reactions', [])),
                            'is_thread': bool(msg.get('thread_ts'))
                        })
            
            # Sort by timestamp (newest first)
            all_updates.sort(key=lambda x: x['timestamp'], reverse=True)
            
            # Limit to most recent 20 updates
            all_updates = all_updates[:20]
            
            return {
                'updates': all_updates,
                'total': len(all_updates),
                'error': None,
                'unavailable': False,
                'channels_monitored': [ch['name'] for ch in monitored],
                'source': 'slack_api'
            }
            
        except Exception as e:
            return {
                'updates': [],
                'total': 0,
                'error': f'Error fetching Slack updates: {str(e)}',
                'unavailable': True
            }
    
    def get_sample_updates(self) -> Dict[str, Any]:
        """Get sample Slack updates for demo purposes"""
        current_time = datetime.now()
        
        sample_updates = [
            {
                'id': 'incidents_001',
                'channel_name': 'incidents',
                'channel_id': 'C1234567890',
                'text': 'SEV-2: API Gateway experiencing increased latency in us-west-2. Investigating root cause.',
                'timestamp': (current_time - timedelta(minutes=15)).isoformat(),
                'urgency': 'high',
                'user_id': 'U1234567890',
                'reactions': 3,
                'is_thread': False
            },
            {
                'id': 'deployments_002',
                'channel_name': 'deployments',
                'channel_id': 'C2345678901',
                'text': 'Production deployment of auth-service v2.1.4 completed successfully. All health checks passing.',
                'timestamp': (current_time - timedelta(minutes=45)).isoformat(),
                'urgency': 'medium',
                'user_id': 'U2345678901',
                'reactions': 5,
                'is_thread': True
            },
            {
                'id': 'alerts_003',
                'channel_name': 'alerts',
                'channel_id': 'C3456789012',
                'text': 'Database connection pool utilization at 85% - scaling up additional read replicas.',
                'timestamp': (current_time - timedelta(hours=1, minutes=20)).isoformat(),
                'urgency': 'medium',
                'user_id': 'U3456789012',
                'reactions': 2,
                'is_thread': False
            },
            {
                'id': 'ops_updates_004',
                'channel_name': 'ops-updates',
                'channel_id': 'C4567890123',
                'text': 'Scheduled maintenance window for load balancer upgrades tonight 11 PM - 1 AM PST.',
                'timestamp': (current_time - timedelta(hours=2)).isoformat(),
                'urgency': 'low',
                'user_id': 'U4567890123',
                'reactions': 8,
                'is_thread': True
            },
            {
                'id': 'engineering_005',
                'channel_name': 'engineering',
                'channel_id': 'C5678901234',
                'text': 'New monitoring dashboard deployed - includes real-time error rate tracking and alerting.',
                'timestamp': (current_time - timedelta(hours=3)).isoformat(),
                'urgency': 'low',
                'user_id': 'U5678901234',
                'reactions': 12,
                'is_thread': False
            }
        ]
        
        return {
            'updates': sample_updates,
            'total': len(sample_updates),
            'error': None,
            'unavailable': False,
            'channels_monitored': ['incidents', 'deployments', 'alerts', 'ops-updates', 'engineering'],
            'source': 'sample_data',
            'note': 'Sample data - configure SLACK_BOT_TOKEN for real Slack integration'
        }

# Convenience function for easy import
def create_slack_service() -> SlackService:
    """Create and return a SlackService instance"""
    return SlackService()