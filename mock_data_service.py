"""
Mock Data Service for Launch Dashboard
Provides sample data when real services are unavailable
"""

from datetime import datetime, timedelta
import random

class MockDataService:
    def __init__(self):
        pass
    
    def get_mock_tickets(self):
        """Generate mock SEV-2 tickets"""
        tickets = [
            {
                'id': 'mock-ticket-1',
                'title': '[ALARM] Production API Gateway High Error Rate',
                'status': 'Open',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Platform Engineering',
                        'impact': 2
                    }
                },
                'createDate': (datetime.now() - timedelta(hours=2)).isoformat() + 'Z',
                'lastUpdatedDate': (datetime.now() - timedelta(minutes=30)).isoformat() + 'Z'
            },
            {
                'id': 'mock-ticket-2', 
                'title': 'Database Connection Pool Exhaustion - Customer Impact',
                'status': 'Assigned',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Database Team',
                        'impact': 2
                    }
                },
                'createDate': (datetime.now() - timedelta(hours=4)).isoformat() + 'Z',
                'lastUpdatedDate': (datetime.now() - timedelta(minutes=15)).isoformat() + 'Z'
            },
            {
                'id': 'mock-ticket-3',
                'title': 'Payment Processing Service Degradation',
                'status': 'Work In Progress', 
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Payments Team',
                        'impact': 1
                    }
                },
                'createDate': (datetime.now() - timedelta(hours=1)).isoformat() + 'Z',
                'lastUpdatedDate': (datetime.now() - timedelta(minutes=5)).isoformat() + 'Z'
            },
            {
                'id': 'mock-ticket-4',
                'title': 'CDN Cache Miss Rate Spike Affecting Performance',
                'status': 'Researching',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Infrastructure Team', 
                        'impact': 2
                    }
                },
                'createDate': (datetime.now() - timedelta(hours=6)).isoformat() + 'Z',
                'lastUpdatedDate': (datetime.now() - timedelta(minutes=45)).isoformat() + 'Z'
            },
            {
                'id': 'mock-ticket-5',
                'title': 'Authentication Service Intermittent Failures',
                'status': 'Open',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Security Team',
                        'impact': 2
                    }
                },
                'createDate': (datetime.now() - timedelta(hours=3)).isoformat() + 'Z',
                'lastUpdatedDate': (datetime.now() - timedelta(minutes=20)).isoformat() + 'Z'
            }
        ]
        
        return {
            'tickets': tickets,
            'totalResults': len(tickets),
            'error': None,
            'note': 'Showing sample SEV-2 tickets. Configure Builder MCP for real SIM-T data.'
        }
    
    def get_mock_announcements(self):
        """Generate mock launch announcements"""
        announcements = [
            {
                'url': 'https://broadcast.amazon.com/videos/mock1',
                'displayTitle': 'Q1 Product Launch: Customer Experience Platform 2.0',
                'body': 'Announcing the launch of our next-generation customer experience platform with AI-powered recommendations, real-time personalization, and enhanced analytics capabilities.',
                'modificationDate': int((datetime.now() - timedelta(days=1)).timestamp() * 1000),
                'categoryList': ['Product Launches']
            },
            {
                'url': 'https://broadcast.amazon.com/videos/mock2', 
                'displayTitle': 'Service Launch: Global Content Delivery Network',
                'body': 'Our new global CDN is now live, providing 40% faster content delivery worldwide with edge locations in 15 new regions.',
                'modificationDate': int((datetime.now() - timedelta(days=2)).timestamp() * 1000),
                'categoryList': ['Infrastructure']
            },
            {
                'url': 'https://broadcast.amazon.com/videos/mock3',
                'displayTitle': 'Feature Release: Advanced Security Dashboard',
                'body': 'The new security dashboard provides real-time threat detection, compliance monitoring, and automated incident response capabilities.',
                'modificationDate': int((datetime.now() - timedelta(days=3)).timestamp() * 1000),
                'categoryList': ['Security Updates']
            },
            {
                'url': 'https://broadcast.amazon.com/videos/mock4',
                'displayTitle': 'Mobile App Launch: iOS and Android v3.5',
                'body': 'Our mobile applications have been updated with offline capabilities, improved search functionality, and enhanced user interface design.',
                'modificationDate': int((datetime.now() - timedelta(days=4)).timestamp() * 1000),
                'categoryList': ['Mobile Releases']
            },
            {
                'url': 'https://broadcast.amazon.com/videos/mock5',
                'displayTitle': 'API Gateway v4.0 Release Announcement',
                'body': 'The latest API Gateway release includes improved rate limiting, enhanced monitoring, better error handling, and support for GraphQL endpoints.',
                'modificationDate': int((datetime.now() - timedelta(days=5)).timestamp() * 1000),
                'categoryList': ['Platform Updates']
            }
        ]
        
        return {
            'announcements': announcements,
            'totalResults': len(announcements),
            'error': None,
            'note': 'Showing sample launch announcements. Configure Builder MCP for real broadcast data.'
        }
    
    def get_mock_code_changes(self):
        """Generate mock code changes"""
        changes = [
            {
                'repository': 'CustomerService',
                'file': 'src/main/java/com/amazon/service/LaunchController.java',
                'snippet': 'public ResponseEntity<LaunchStatus> deployFeature(@RequestBody LaunchRequest request) {',
                'lineNumber': 45,
                'title': 'Launch Controller Implementation'
            },
            {
                'repository': 'PaymentGateway',
                'file': 'deployment/production/release-config.yaml',
                'snippet': 'version: "2.1.0"\nfeatures:\n  - enhanced_fraud_detection: true\n  - real_time_processing: true',
                'lineNumber': 12,
                'title': 'Production Release Configuration'
            },
            {
                'repository': 'MobileApp',
                'file': 'src/components/LaunchNotification.tsx',
                'snippet': 'const LaunchNotification: React.FC = () => {\n  const [isVisible, setIsVisible] = useState(false);',
                'lineNumber': 23,
                'title': 'Launch Notification Component'
            },
            {
                'repository': 'APIGateway',
                'file': 'config/deployment/prod/gateway.conf',
                'snippet': 'upstream launch_service {\n  server launch-prod-1.internal:8080;\n  server launch-prod-2.internal:8080;',
                'lineNumber': 67,
                'title': 'Production Gateway Configuration'
            },
            {
                'repository': 'DatabaseMigrations',
                'file': 'migrations/2025_01_launch_features.sql',
                'snippet': 'CREATE TABLE launch_metrics (\n  id BIGINT PRIMARY KEY,\n  feature_name VARCHAR(255),\n  launch_date TIMESTAMP',
                'lineNumber': 1,
                'title': 'Launch Metrics Table Migration'
            }
        ]
        
        return {
            'changes': changes,
            'error': None,
            'note': 'Showing sample code changes. Configure Builder MCP for real repository data.'
        }