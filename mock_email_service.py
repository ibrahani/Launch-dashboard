"""
Mock Email Service for Launch Dashboard
Provides sample launch-related emails for demonstration purposes
"""

from datetime import datetime, timedelta
import random

class MockEmailService:
    def __init__(self):
        self.sample_emails = [
            {
                'subject': 'Launch Announcement: New Feature Release v2.1',
                'from': 'Product Team',
                'fromEmail': 'product@amazon.com',
                'bodyPreview': 'We are excited to announce the launch of our new feature that will improve customer experience by 40%. This release includes enhanced performance, better UI, and new analytics capabilities.',
                'importance': 'high',
                'hasAttachments': True
            },
            {
                'subject': 'Service Launch: Customer Analytics Dashboard',
                'from': 'Engineering Team',
                'fromEmail': 'engineering@amazon.com',
                'bodyPreview': 'The new customer analytics dashboard is now live in production. This service provides real-time insights into customer behavior and helps teams make data-driven decisions.',
                'importance': 'normal',
                'hasAttachments': False
            },
            {
                'subject': 'Go Live Notification: Payment Processing Update',
                'from': 'DevOps Team',
                'fromEmail': 'devops@amazon.com',
                'bodyPreview': 'The payment processing system update has been successfully deployed to production. All systems are operational and monitoring shows normal performance metrics.',
                'importance': 'high',
                'hasAttachments': True
            },
            {
                'subject': 'Product Launch: Mobile App 3.0',
                'from': 'Mobile Team',
                'fromEmail': 'mobile@amazon.com',
                'bodyPreview': 'Our new mobile app version 3.0 is now available in app stores. Key features include offline mode, improved search, and enhanced security features.',
                'importance': 'normal',
                'hasAttachments': False
            },
            {
                'subject': 'Release Announcement: API Gateway v4.2',
                'from': 'Platform Team',
                'fromEmail': 'platform@amazon.com',
                'bodyPreview': 'API Gateway v4.2 has been released with improved rate limiting, better error handling, and enhanced monitoring capabilities. Migration guide attached.',
                'importance': 'normal',
                'hasAttachments': True
            },
            {
                'subject': 'Deployment Notification: Database Migration Complete',
                'from': 'Database Team',
                'fromEmail': 'dba@amazon.com',
                'bodyPreview': 'The database migration to the new cluster has been completed successfully. All applications are now pointing to the new infrastructure with improved performance.',
                'importance': 'high',
                'hasAttachments': False
            },
            {
                'subject': 'Launch Update: Customer Support Portal',
                'from': 'Support Team',
                'fromEmail': 'support@amazon.com',
                'bodyPreview': 'The new customer support portal is now live. Customers can now track their tickets, access knowledge base, and get faster resolution times.',
                'importance': 'normal',
                'hasAttachments': True
            },
            {
                'subject': 'Feature Launch: Real-time Notifications',
                'from': 'Notifications Team',
                'fromEmail': 'notifications@amazon.com',
                'bodyPreview': 'Real-time notification system is now active. Users will receive instant updates about order status, delivery updates, and important account changes.',
                'importance': 'normal',
                'hasAttachments': False
            }
        ]
    
    def search_launch_emails(self, days_back=7, max_results=20):
        """Return mock launch-related emails"""
        
        # Generate realistic timestamps
        now = datetime.now()
        emails = []
        
        for i, email_template in enumerate(self.sample_emails[:max_results]):
            # Create emails with dates within the last week
            days_ago = random.randint(0, min(days_back, 7))
            hours_ago = random.randint(0, 23)
            minutes_ago = random.randint(0, 59)
            
            email_date = now - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
            
            email = email_template.copy()
            email['id'] = f'mock_email_{i+1}'
            email['receivedDateTime'] = email_date.isoformat()
            
            emails.append(email)
        
        # Sort by date (newest first)
        emails.sort(key=lambda x: x['receivedDateTime'], reverse=True)
        
        return {
            'emails': emails,
            'total': len(emails),
            'error': None,
            'auth_required': False,
            'note': 'Showing sample launch emails for demonstration. Configure OUTLOOK_EMAIL and OUTLOOK_PASSWORD for real email integration.'
        }