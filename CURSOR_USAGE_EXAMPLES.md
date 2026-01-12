# Using Storage MCP in Cursor - Usage Examples

This guide shows practical examples of how to use the Storage MCP tools in Cursor's AI chat.

## Quick Start

After configuring the Storage MCP server in Cursor (see [CURSOR_SETUP.md](CURSOR_SETUP.md)), you can use it by simply asking questions in Cursor's AI chat.

## Basic Usage Examples

### 1. Check Disk Capacity

**You ask:**
```
Check my disk usage
```

**What happens:**
- Cursor AI automatically calls `get_disk_capacity` tool
- Returns current disk usage statistics

**Expected response:**
```
Disk Usage: 3.5% (11.35 GB used of 460.43 GB total)
Status: OK
Free Space: 309.21 GB
Mount Point: /
```

### 2. Check Storage Health

**You ask:**
```
What's the health of my storage system?
```

**What happens:**
- Cursor AI calls `get_disk_health` tool
- Returns health score and performance metrics

**Expected response:**
```
Storage Health Score: 85/100
Status: HEALTHY
I/O Wait: 2.5%
Read Speed: 150.5 MB/s
Write Speed: 75.2 MB/s
```

### 3. Find Top I/O Processes

**You ask:**
```
Which processes are using the most disk I/O?
```

**What happens:**
- Cursor AI calls `get_top_io_processes` tool
- Returns list of top processes by I/O activity

**Expected response:**
```
Top I/O Processes:
1. python (PID 1234): 0.98 GB read, 0.50 GB write
2. node (PID 5678): 0.45 GB read, 0.23 GB write
...
```

## Advanced Usage Examples

### 4. Complete Storage Analysis

**You ask:**
```
Give me a complete storage analysis including capacity, performance, health, and any issues.
```

**What happens:**
- Cursor AI calls multiple tools:
  - `get_disk_capacity`
  - `get_disk_iops`
  - `get_disk_latency`
  - `get_disk_health`
  - `generate_storage_rca`
- Combines all data for comprehensive analysis

**Expected response:**
```
Complete Storage Analysis:

Capacity: 3.5% used (OK)
IOPS: 980 total (OK)
Latency: 0.3ms read, 0.12ms write (OK)
Health Score: 85/100 (HEALTHY)

Summary: Storage system is operating normally.
No issues detected.
```

### 5. Storage Troubleshooting

**You ask:**
```
My system is slow. Is it a storage issue? Investigate and provide RCA.
```

**What happens:**
- Cursor AI runs comprehensive diagnostics
- Calls all relevant tools
- Generates detailed RCA report

**Expected response:**
```
Storage Investigation Results:

Issues Found:
- DEGRADED: Low IOPS detected (40.00 IOPS)

Root Cause Analysis:
The system shows low I/O performance which may be causing slowdowns.

Recommendations:
1. Investigate disk I/O bottlenecks
2. Check for high I/O wait times
3. Consider upgrading to faster storage (SSD)
```

### 6. Cleanup Recommendations

**You ask:**
```
What can I clean up to free disk space? Show me recommendations.
```

**What happens:**
- Cursor AI calls `get_cleanup_recommendations` tool
- Analyzes storage and identifies cleanup opportunities

**Expected response:**
```
Cleanup Recommendations (Priority: MEDIUM):

Large Directories Found:
1. /var/log: 10.5 GB (Log files)
2. ~/.cache: 5.2 GB (Cache files)

Estimated Savings: 15.8 GB

Recommended Actions:
1. Clean log files in /var/log
2. Clear cache in ~/.cache
3. Review and remove unused applications
```

### 7. Storage Trends

**You ask:**
```
Is my disk usage increasing? Show me storage trends over time.
```

**What happens:**
- Cursor AI calls `get_storage_trends` tool
- Takes multiple samples and analyzes trend

**Expected response:**
```
Storage Trend Analysis:

Trend: STABLE
Average Usage: 70.2%
Range: 70.0% - 70.5%

Sample Data:
- Sample 1: 70.0%
- Sample 2: 70.2%
- Sample 3: 70.5%

Conclusion: Disk usage is stable, no significant increase detected.
```

### 8. Multi-Partition Analysis

**You ask:**
```
Show me all disk partitions and their usage.
```

**What happens:**
- Cursor AI calls `get_disk_partitions` tool
- Returns information about all partitions

**Expected response:**
```
Disk Partitions (9 total):

1. /dev/disk3s3s1 → / (apfs)
   Usage: 3.5% (11.35 GB / 460.43 GB)

2. /dev/disk3s6 → /System/Volumes/VM (apfs)
   Usage: 4.6%

3. /dev/disk3s4 → /System/Volumes/Preboot (apfs)
   Usage: 2.4%

File Systems: apfs, hfs
```

### 9. Swap Space Check

**You ask:**
```
Check swap space usage
```

**What happens:**
- Cursor AI calls `get_swap_usage` tool
- Returns swap statistics

**Expected response:**
```
Swap Space Usage:
Total: 4.0 GB
Used: 2.5 GB (62.5%)
Free: 1.5 GB
Status: WARNING

Swap Activity:
- Pages Swapped In: 12,345
- Pages Swapped Out: 67,890
```

### 10. Inode Usage (Linux/Unix)

**You ask:**
```
Check inode usage on the root filesystem
```

**What happens:**
- Cursor AI calls `get_inode_usage` tool
- Returns inode statistics

**Expected response:**
```
Inode Usage at /:
Total: 1,000,000 inodes
Used: 450,000 (45.0%)
Free: 550,000
Status: OK
```

## Pro Tips

### Tip 1: Be Specific

**Good**: "Check disk capacity on /home"
**Less effective**: "disk"

### Tip 2: Ask for Analysis

**Good**: "Analyze storage performance and generate RCA"
**Less effective**: "storage"

### Tip 3: Request Multiple Tools

**Good**: "Give me complete storage analysis with health, trends, and recommendations"
**Less effective**: "check storage"

### Tip 4: Use Natural Language

Cursor AI understands natural language, so you can ask:
- "Is my disk full?"
- "What's eating up my disk space?"
- "Why is my disk slow?"
- "Should I be worried about storage?"

## Workflow Examples

### Daily Monitoring Workflow

```
Morning Check:
You: "Check storage health and capacity"
Cursor: [Provides quick status]

If issues detected:
You: "Generate detailed RCA"
Cursor: [Provides comprehensive analysis]
```

### Troubleshooting Workflow

```
Problem reported:
You: "System is slow, investigate storage"
Cursor: [Runs diagnostics]

Analysis:
You: "What's the root cause?"
Cursor: [Provides RCA with issues and recommendations]

Action:
You: "What should I do?"
Cursor: [Provides cleanup recommendations]
```

### Capacity Planning Workflow

```
Current state:
You: "Check current disk usage and trends"
Cursor: [Shows usage and trend analysis]

Planning:
You: "Will I run out of space soon?"
Cursor: [Analyzes trends and predicts]

Prevention:
You: "What cleanup can I do?"
Cursor: [Provides recommendations]
```

## What Cursor AI Can Do Automatically

✅ **Detect storage issues** from your questions  
✅ **Choose appropriate tools** based on context  
✅ **Combine multiple tools** for comprehensive analysis  
✅ **Generate insights** from tool data  
✅ **Provide recommendations** based on analysis  
✅ **Answer follow-up questions** using tool data  

## Limitations

- Tools are **read-only** (safe to use)
- Some tools require **measurement intervals** (may take 1-2 seconds)
- **Inode tool** not available on Windows
- **Cleanup tool** may take longer on large file systems

## Getting Help

If tools aren't working:

1. Check [CURSOR_SETUP.md](CURSOR_SETUP.md) for configuration
2. Verify MCP server is connected in Cursor
3. Test tools manually: `python test_tools.py`
4. Check Cursor's developer console for errors

## Summary

The Storage MCP server integrates seamlessly with Cursor's AI. Just ask questions naturally, and Cursor will automatically use the appropriate tools to provide accurate, real-time storage information and analysis!
