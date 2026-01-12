# Storage MCP Server

A production-ready **Model Context Protocol (MCP) server** for AI-driven storage observability and Root Cause Analysis (RCA).

> 📖 **Want to use this in Cursor?** See [CURSOR_SETUP.md](CURSOR_SETUP.md) for detailed configuration instructions or [QUICK_START_CURSOR.md](QUICK_START_CURSOR.md) for quick setup.

## Overview

The Storage MCP server provides AI systems with real-time storage metrics and intelligent analysis capabilities. It exposes tools for monitoring disk capacity, IOPS, latency, and generating comprehensive RCA reports.

## Features

### Core Monitoring
- ✅ **Disk Capacity Monitoring** - Track usage, free space, and capacity thresholds
- ✅ **IOPS Measurement** - Monitor Input/Output Operations Per Second
- ✅ **Latency Analysis** - Measure read/write latency in milliseconds
- ✅ **Root Cause Analysis** - Intelligent issue detection and recommendations

### Advanced Features
- ✅ **Disk Partitions** - List all partitions, mount points, and file systems
- ✅ **Swap Space Monitoring** - Track swap usage and swap in/out statistics
- ✅ **Inode Usage** - Monitor inode consumption (Unix/Linux)
- ✅ **Process I/O Tracking** - Identify top processes by disk I/O activity
- ✅ **Disk Health Scoring** - Comprehensive health metrics with 0-100 score
- ✅ **Storage Trends** - Analyze storage usage trends over time
- ✅ **Cleanup Recommendations** - Automated cleanup suggestions with priority

### Production Features
- ✅ **Production-Ready** - Error handling, status indicators, and structured outputs
- ✅ **AI-Friendly** - JSON outputs optimized for AI consumption
- ✅ **Multi-Platform** - Works on Linux, macOS, and Windows (where applicable)

## Project Structure

```
storage-mcp/
├── app.py                      # Main MCP server application
├── tools/
│   ├── __init__.py            # Tools package initialization
│   ├── capacity.py            # Disk capacity tool
│   ├── iops.py                # IOPS measurement tool
│   ├── latency.py             # Latency measurement tool
│   ├── rca.py                 # Root Cause Analysis tool
│   ├── partitions.py          # Disk partitions tool
│   ├── swap.py                # Swap space tool
│   ├── inodes.py              # Inode usage tool
│   ├── process_io.py          # Process I/O tool
│   ├── disk_health.py        # Disk health scoring tool
│   ├── storage_trends.py      # Storage trends tool
│   └── cleanup_recommendations.py  # Cleanup recommendations tool
├── requirements.txt           # Python dependencies
├── test_tools.py             # Basic test script
├── test_tools_enhanced.py    # Enhanced test script (all tools)
└── README.md                  # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- Git (to clone the repository)
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/snaik-aziro/mcp-storage.git
   cd mcp-storage
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation:**
   ```bash
   python -c "import mcp, psutil; print('Installation successful!')"
   ```

5. **Get your repository path** (needed for Cursor configuration):
   ```bash
   pwd  # Copy this path - you'll need it for Cursor settings
   ```

### Configure in Cursor

After installation, see [CURSOR_SETUP.md](CURSOR_SETUP.md) for detailed instructions on configuring the MCP server in Cursor IDE.

**Quick configuration** (replace `/path/to/mcp-storage` with your actual repository path from `pwd`):

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/path/to/mcp-storage/venv/bin/python",
      "args": [
        "/path/to/mcp-storage/app.py"
      ]
    }
  }
}
```

## Running the MCP Server

### Standard MCP Server (stdio)

The server communicates via JSON-RPC over stdio, which is the standard MCP transport:

```bash
python app.py
```

### Integration with AI Systems

The MCP server is designed to be used with AI systems that support the Model Context Protocol. The server will:

1. Accept JSON-RPC requests via stdin
2. Process tool calls (capacity, iops, latency, rca)
3. Return structured JSON responses via stdout

### Example AI → MCP Flow

1. **AI System** sends JSON-RPC request:
   ```json
   {
     "jsonrpc": "2.0",
     "id": 1,
     "method": "tools/call",
     "params": {
       "name": "get_disk_capacity",
       "arguments": {
         "mount_point": "/"
       }
     }
   }
   ```

2. **MCP Server** processes request and returns:
   ```json
   {
     "jsonrpc": "2.0",
     "id": 1,
     "result": {
       "content": [
         {
           "type": "text",
           "text": "{\n  \"mount_point\": \"/\",\n  \"total_gb\": 500.0,\n  \"used_gb\": 350.0,\n  \"free_gb\": 150.0,\n  \"used_percent\": 70.0,\n  \"status\": \"WARNING\"\n}"
         }
       ]
     }
   }
   ```

3. **AI System** parses response and uses data for analysis

## Available Tools

### Core Tools

### 1. `get_disk_capacity`

Get disk capacity and usage metrics.

**Input:**
- `mount_point` (string, optional): Mount point path (default: "/")

**Output:**
```json
{
  "mount_point": "/",
  "total_gb": 500.0,
  "used_gb": 350.0,
  "free_gb": 150.0,
  "used_percent": 70.0,
  "status": "WARNING",
  "message": "Disk usage at /: 70.00% (350.00 GB used of 500.00 GB total)"
}
```

**Status Levels:**
- `OK`: Usage < 70%
- `WARNING`: Usage >= 70% and < 85%
- `CRITICAL`: Usage >= 85%

### 2. `get_disk_iops`

Measure disk IOPS over a time interval.

**Input:**
- `interval_sec` (number, optional): Measurement interval in seconds (default: 1)

**Output:**
```json
{
  "read_iops": 150.5,
  "write_iops": 75.2,
  "total_iops": 225.7,
  "read_count": 150,
  "write_count": 75,
  "interval_sec": 1.0,
  "status": "OK",
  "message": "IOPS: 225.70 total (150.50 read, 75.20 write) over 1.0s"
}
```

**Status Levels:**
- `OK`: total_iops >= 100
- `DEGRADED`: total_iops < 100

### 3. `get_disk_latency`

Measure disk read and write latency.

**Input:** None

**Output:**
```json
{
  "avg_read_latency_ms": 15.5,
  "avg_write_latency_ms": 12.3,
  "read_time_ms": 15500,
  "write_time_ms": 12300,
  "read_count": 1000,
  "write_count": 1000,
  "status": "OK",
  "message": "Latency: Read 15.50ms, Write 12.30ms"
}
```

**Status Levels:**
- `OK`: Latency <= 10ms
- `WARNING`: Latency > 10ms and <= 20ms
- `CRITICAL`: Latency > 20ms

### 4. `generate_storage_rca`

Generate Root Cause Analysis from capacity, IOPS, and latency data.

**Input:**
- `capacity_data` (object): Output from `get_disk_capacity`
- `iops_data` (object): Output from `get_disk_iops`
- `latency_data` (object): Output from `get_disk_latency`

**Output:**
```json
{
  "summary": "Storage system shows 1 warning(s). Monitor closely and take preventive action.",
  "severity": "WARNING",
  "issues": [
    "WARNING: Disk usage at 70.00% - Monitor closely"
  ],
  "recommendations": [
    "Plan for disk cleanup or expansion in near future"
  ],
  "metrics_summary": {
    "capacity": {
      "status": "WARNING",
      "used_percent": 70.0
    },
    "iops": {
      "status": "OK",
      "total_iops": 225.7
    },
    "latency": {
      "status": "OK",
      "max_latency_ms": 15.5
    }
  }
}
```

## Usage Examples

### Example 1: Check Disk Capacity

```python
from tools.capacity import get_disk_capacity
import json

result = get_disk_capacity("/")
data = json.loads(result)
print(f"Status: {data['status']}")
print(f"Used: {data['used_percent']}%")
```

### Example 2: Measure IOPS

```python
from tools.iops import get_disk_iops
import json

result = get_disk_iops(interval_sec=2.0)
data = json.loads(result)
print(f"Total IOPS: {data['total_iops']}")
```

### Example 3: Generate RCA

```python
from tools.capacity import get_disk_capacity
from tools.iops import get_disk_iops
from tools.latency import get_disk_latency
from tools.rca import generate_storage_rca
import json

# Collect metrics
capacity = json.loads(get_disk_capacity())
iops = json.loads(get_disk_iops())
latency = json.loads(get_disk_latency())

# Generate RCA
rca = generate_storage_rca(capacity, iops, latency)
rca_data = json.loads(rca)

print(f"Severity: {rca_data['severity']}")
for issue in rca_data['issues']:
    print(f"  - {issue}")
```

### Example 4: Get All Partitions

```python
from tools.partitions import get_disk_partitions
import json

result = get_disk_partitions()
data = json.loads(result)
print(f"Total partitions: {data['total_partitions']}")
for part in data['partitions']:
    print(f"  {part['device']} -> {part['mountpoint']}")
```

### Example 5: Monitor Swap Space

```python
from tools.swap import get_swap_usage
import json

result = get_swap_usage()
data = json.loads(result)
print(f"Swap usage: {data['used_percent']}%")
print(f"Status: {data['status']}")
```

### Example 6: Get Top I/O Processes

```python
from tools.process_io import get_top_io_processes
import json

result = get_top_io_processes(5)
data = json.loads(result)
print("Top 5 I/O processes:")
for proc in data['processes']:
    print(f"  {proc['name']} (PID {proc['pid']}): {proc['read_bytes_gb']} GB read")
```

### Example 7: Check Disk Health

```python
from tools.disk_health import get_disk_health
import json

result = get_disk_health("/", 1.0)
data = json.loads(result)
print(f"Health Score: {data['health_score']}/100")
print(f"Status: {data['status']}")
```

### Example 8: Analyze Storage Trends

```python
from tools.storage_trends import get_storage_trends
import json

result = get_storage_trends("/", samples=5, interval_sec=1.0)
data = json.loads(result)
print(f"Trend: {data['trend']}")
print(f"Average usage: {data['avg_usage_percent']}%")
```

### Example 9: Get Cleanup Recommendations

```python
from tools.cleanup_recommendations import get_cleanup_recommendations
import json

result = get_cleanup_recommendations("/", analyze_depth=2)
data = json.loads(result)
print(f"Priority: {data['priority']}")
print(f"Estimated savings: {data['estimated_savings_gb']} GB")
for rec in data['recommendations']:
    print(f"  - {rec['action']}")
```

## Error Handling

All tools include comprehensive error handling:

- **Permission Errors**: Handled gracefully with informative messages
- **Missing Data**: Returns error objects with details
- **Invalid Inputs**: Validated and reported clearly

## Best Practices

1. **Read-Only Operations**: All tools are read-only and safe to run
2. **Structured Outputs**: All outputs are JSON for easy AI parsing
3. **Status Indicators**: Clear status levels (OK, WARNING, CRITICAL, DEGRADED)
4. **Modular Design**: Each tool is independent and testable
5. **Documentation**: Comprehensive docstrings and type hints

## Troubleshooting

### Permission Denied Errors

If you see permission errors, ensure the user running the MCP server has:
- Read access to mount points
- Access to `/proc` filesystem (Linux)
- Appropriate system permissions

### No I/O Counters Available

Some systems may not provide disk I/O counters. The tools handle this gracefully and return error messages.

### High Latency Measurements

Latency is calculated from cumulative counters. On systems with very few I/O operations, latency may appear high initially.

## Development

### Running Tests

```bash
# Test individual tools
python -c "from tools.capacity import get_disk_capacity; print(get_disk_capacity())"
python -c "from tools.iops import get_disk_iops; print(get_disk_iops())"
python -c "from tools.latency import get_disk_latency; print(get_disk_latency())"
```

### Adding New Tools

1. Create a new file in `tools/` directory
2. Implement the tool function
3. Register the tool in `app.py`:
   - Add to `list_tools()` function
   - Add handler in `call_tool()` function
4. Update `tools/__init__.py` to export the new tool

## License

This project is part of the RCA analysis agent system.

## Support

For issues or questions, please refer to the main project documentation.
