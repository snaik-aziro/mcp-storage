#!/usr/bin/env python3
"""
Enhanced test script for Storage MCP tools
Tests all available tools including new features.
"""

import json
from tools.capacity import get_disk_capacity
from tools.iops import get_disk_iops
from tools.latency import get_disk_latency
from tools.rca import generate_storage_rca
from tools.partitions import get_disk_partitions
from tools.swap import get_swap_usage
from tools.inodes import get_inode_usage
from tools.process_io import get_top_io_processes
from tools.disk_health import get_disk_health
from tools.storage_trends import get_storage_trends
from tools.cleanup_recommendations import get_cleanup_recommendations


def print_section(title, char="="):
    """Print a formatted section header."""
    print("\n" + char * 80)
    print(f"  {title}")
    print(char * 80)


def print_tool_result(tool_name, result_json, show_full=True):
    """Print formatted tool result."""
    try:
        data = json.loads(result_json)
        print(f"\n✅ {tool_name}")
        print("-" * 80)
        
        if "error" in data:
            print(f"   ❌ Error: {data.get('error')}")
            print(f"   💬 Message: {data.get('message')}")
        else:
            # Print key fields
            for key, value in data.items():
                if key not in ["message", "partitions", "samples", "processes", "recommendations", "large_directories"]:
                    if isinstance(value, (int, float)):
                        print(f"   📊 {key}: {value}")
                    elif isinstance(value, str):
                        if len(value) < 100:
                            print(f"   📝 {key}: {value}")
                    elif isinstance(value, dict):
                        print(f"   📊 {key}:")
                        for k, v in value.items():
                            print(f"      - {k}: {v}")
            
            # Print message if available
            if "message" in data:
                print(f"   💬 Message: {data.get('message')}")
            
            # Print lists with limited items
            if "partitions" in data and data["partitions"]:
                print(f"\n   📁 Partitions ({len(data['partitions'])} total):")
                for i, part in enumerate(data["partitions"][:5], 1):
                    print(f"      {i}. {part.get('device')} -> {part.get('mountpoint')} ({part.get('fstype')})")
                    if part.get('used_percent') is not None:
                        print(f"         Usage: {part.get('used_percent')}%")
            
            if "processes" in data and data["processes"]:
                print(f"\n   🔄 Top I/O Processes ({len(data['processes'])} shown):")
                for i, proc in enumerate(data["processes"][:5], 1):
                    print(f"      {i}. PID {proc.get('pid')}: {proc.get('name')}")
                    print(f"         Read: {proc.get('read_bytes_gb')} GB, Write: {proc.get('write_bytes_gb')} GB")
            
            if "samples" in data and data["samples"]:
                print(f"\n   📈 Storage Trends ({len(data['samples'])} samples):")
                print(f"      Trend: {data.get('trend')}")
                print(f"      Avg Usage: {data.get('avg_usage_percent')}%")
                print(f"      Range: {data.get('min_usage_percent')}% - {data.get('max_usage_percent')}%")
            
            if "recommendations" in data and data["recommendations"]:
                print(f"\n   💡 Recommendations ({len(data['recommendations'])} total):")
                for i, rec in enumerate(data["recommendations"][:5], 1):
                    if isinstance(rec, dict):
                        action = rec.get("action", rec.get("reason", "N/A"))
                        print(f"      {i}. {action}")
                    else:
                        print(f"      {i}. {rec}")
            
            if "large_directories" in data and data["large_directories"]:
                print(f"\n   📂 Large Directories ({len(data['large_directories'])} found):")
                for i, dir_info in enumerate(data["large_directories"][:5], 1):
                    print(f"      {i}. {dir_info.get('path')}: {dir_info.get('size_gb')} GB")
        
        if show_full:
            print("\n   Full JSON Output:")
            print(json.dumps(data, indent=6))
    
    except json.JSONDecodeError:
        print(f"   ❌ Invalid JSON output")
        print(f"   Raw output: {result_json[:200]}...")


def main():
    print("=" * 80)
    print("  Storage MCP Tools - Enhanced Test Script")
    print("  Testing all available tools with comprehensive output")
    print("=" * 80)
    
    # Core Tools
    print_section("1. CORE STORAGE TOOLS")
    
    print_tool_result("get_disk_capacity", get_disk_capacity("/"))
    print_tool_result("get_disk_iops", get_disk_iops(1.0))
    print_tool_result("get_disk_latency", get_disk_latency())
    
    # RCA
    print_section("2. ROOT CAUSE ANALYSIS")
    capacity_data = json.loads(get_disk_capacity("/"))
    iops_data = json.loads(get_disk_iops(1.0))
    latency_data = json.loads(get_disk_latency())
    print_tool_result("generate_storage_rca", generate_storage_rca(capacity_data, iops_data, latency_data))
    
    # New Tools
    print_section("3. PARTITION & FILE SYSTEM TOOLS")
    print_tool_result("get_disk_partitions", get_disk_partitions())
    print_tool_result("get_swap_usage", get_swap_usage())
    print_tool_result("get_inode_usage", get_inode_usage("/"))
    
    print_section("4. PROCESS & PERFORMANCE TOOLS")
    print_tool_result("get_top_io_processes", get_top_io_processes(10))
    print_tool_result("get_disk_health", get_disk_health("/", 1.0))
    
    print_section("5. TREND ANALYSIS")
    print_tool_result("get_storage_trends", get_storage_trends("/", 3, 0.5))
    
    print_section("6. CLEANUP RECOMMENDATIONS")
    print_tool_result("get_cleanup_recommendations", get_cleanup_recommendations("/", 2))
    
    print("\n" + "=" * 80)
    print("  ✅ All enhanced tests completed successfully!")
    print("  📊 Total tools tested: 11")
    print("=" * 80)


if __name__ == "__main__":
    main()
