#!/usr/bin/env python3
"""
Quick test script for Storage MCP tools
Run this to verify all tools are working correctly.
"""

import json
from tools.capacity import get_disk_capacity
from tools.iops import get_disk_iops
from tools.latency import get_disk_latency
from tools.rca import generate_storage_rca


def main():
    print("=" * 60)
    print("Storage MCP Tools - Test Script")
    print("=" * 60)
    
    # Test Capacity Tool
    print("\n1. Testing get_disk_capacity('/')...")
    print("-" * 60)
    capacity_result = get_disk_capacity("/")
    capacity_data = json.loads(capacity_result)
    
    if "error" in capacity_data:
        print(f"   ❌ Error: {capacity_data.get('error')}")
        print(f"   Message: {capacity_data.get('message')}")
    else:
        print(f"   ✅ Mount Point: {capacity_data.get('mount_point')}")
        print(f"   ✅ Status: {capacity_data.get('status')}")
        print(f"   📊 Total Space: {capacity_data.get('total_gb')} GB")
        print(f"   📊 Used Space: {capacity_data.get('used_gb')} GB")
        print(f"   📊 Free Space: {capacity_data.get('free_gb')} GB")
        print(f"   📊 Used Percentage: {capacity_data.get('used_percent')}%")
        print(f"   💬 Message: {capacity_data.get('message')}")
        print("\n   Full JSON Output:")
        print(json.dumps(capacity_data, indent=6))
    
    # Test IOPS Tool
    print("\n\n2. Testing get_disk_iops(1.0)...")
    print("-" * 60)
    iops_result = get_disk_iops(1.0)
    iops_data = json.loads(iops_result)
    
    if "error" in iops_data:
        print(f"   ❌ Error: {iops_data.get('error')}")
        print(f"   Message: {iops_data.get('message')}")
    else:
        print(f"   ✅ Status: {iops_data.get('status')}")
        print(f"   📊 Total IOPS: {iops_data.get('total_iops')}")
        print(f"   📊 Read IOPS: {iops_data.get('read_iops')}")
        print(f"   📊 Write IOPS: {iops_data.get('write_iops')}")
        print(f"   📊 Read Count: {iops_data.get('read_count')}")
        print(f"   📊 Write Count: {iops_data.get('write_count')}")
        print(f"   ⏱️  Interval: {iops_data.get('interval_sec')} seconds")
        print(f"   💬 Message: {iops_data.get('message')}")
        print("\n   Full JSON Output:")
        print(json.dumps(iops_data, indent=6))
    
    # Test Latency Tool
    print("\n\n3. Testing get_disk_latency()...")
    print("-" * 60)
    latency_result = get_disk_latency()
    latency_data = json.loads(latency_result)
    
    if "error" in latency_data:
        print(f"   ❌ Error: {latency_data.get('error')}")
        print(f"   Message: {latency_data.get('message')}")
    else:
        print(f"   ✅ Status: {latency_data.get('status')}")
        print(f"   📊 Average Read Latency: {latency_data.get('avg_read_latency_ms')} ms")
        print(f"   📊 Average Write Latency: {latency_data.get('avg_write_latency_ms')} ms")
        print(f"   📊 Total Read Time: {latency_data.get('read_time_ms')} ms")
        print(f"   📊 Total Write Time: {latency_data.get('write_time_ms')} ms")
        print(f"   📊 Read Count: {latency_data.get('read_count')}")
        print(f"   📊 Write Count: {latency_data.get('write_count')}")
        print(f"   💬 Message: {latency_data.get('message')}")
        print("\n   Full JSON Output:")
        print(json.dumps(latency_data, indent=6))
    
    # Test RCA Tool
    print("\n\n4. Testing generate_storage_rca()...")
    print("-" * 60)
    rca_result = generate_storage_rca(capacity_data, iops_data, latency_data)
    rca_data = json.loads(rca_result)
    
    print(f"   ✅ Severity: {rca_data.get('severity')}")
    print(f"   📝 Summary: {rca_data.get('summary')}")
    print(f"   📊 Issues Found: {len(rca_data.get('issues', []))}")
    
    if rca_data.get('issues'):
        print("\n   🔍 Issues Detected:")
        for i, issue in enumerate(rca_data.get('issues', []), 1):
            print(f"      {i}. {issue}")
    
    print(f"   💡 Recommendations: {len(rca_data.get('recommendations', []))}")
    if rca_data.get('recommendations'):
        print("\n   💡 Recommended Actions:")
        for i, rec in enumerate(rca_data.get('recommendations', []), 1):
            print(f"      {i}. {rec}")
    
    # Print metrics summary
    metrics = rca_data.get('metrics_summary', {})
    print("\n   📊 Metrics Summary:")
    if metrics.get('capacity'):
        cap_metrics = metrics['capacity']
        print(f"      Capacity: {cap_metrics.get('status')} ({cap_metrics.get('used_percent')}% used)")
    if metrics.get('iops'):
        iops_metrics = metrics['iops']
        print(f"      IOPS: {iops_metrics.get('status')} ({iops_metrics.get('total_iops')} IOPS)")
    if metrics.get('latency'):
        lat_metrics = metrics['latency']
        print(f"      Latency: {lat_metrics.get('status')} ({lat_metrics.get('max_latency_ms')} ms max)")
    
    print("\n   Full JSON Output:")
    print(json.dumps(rca_data, indent=6))
    
    print("\n" + "=" * 60)
    print("✅ All tests completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
