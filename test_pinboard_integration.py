#!/usr/bin/env python3
"""
Test Pinboard Integration
"""

import json
from pinboard_service import PinboardService

def test_pinboard_integration():
    """Test Pinboard service integration"""
    print("Testing Pinboard Integration...")
    print("=" * 50)
    
    # Create Pinboard service
    pinboard = PinboardService()
    
    # Test connection
    print("1. Testing Pinboard connection...")
    connection_result = pinboard.test_connection()
    print(f"   Connection: {connection_result}")
    
    # Test authentication
    print("\n2. Testing authentication...")
    auth_result = pinboard.authenticate_with_session()
    print(f"   Authentication: {auth_result}")
    
    # Test operational metrics
    print("\n3. Testing operational metrics...")
    metrics = pinboard.get_operational_metrics()
    print(f"   Metrics count: {metrics['total']}")
    print(f"   Sample metric: {metrics['metrics'][0] if metrics['metrics'] else 'None'}")
    
    # Test active alarms
    print("\n4. Testing active alarms...")
    alarms = pinboard.get_active_alarms()
    print(f"   Alarms count: {alarms['total']}")
    print(f"   Sample alarm: {alarms['alarms'][0] if alarms['alarms'] else 'None'}")
    
    # Test service health
    print("\n5. Testing service health...")
    health = pinboard.get_service_health()
    print(f"   Services count: {health['total']}")
    print(f"   Sample service: {health['services'][0] if health['services'] else 'None'}")
    
    # Test sample data
    print("\n6. Testing sample data...")
    sample = pinboard.get_sample_data()
    print(f"   Sample data keys: {list(sample.keys())}")
    
    print("\n" + "=" * 50)
    print("Pinboard Integration Test Complete!")
    
    return {
        'connection': connection_result,
        'auth': auth_result,
        'metrics': metrics,
        'alarms': alarms,
        'health': health,
        'sample': sample
    }

if __name__ == '__main__':
    results = test_pinboard_integration()
    
    # Save results to file for inspection
    with open('pinboard_test_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\nTest results saved to: pinboard_test_results.json")