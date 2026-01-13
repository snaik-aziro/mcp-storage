"""
Storage & Kubernetes MCP Server - Main Application
Production-ready MCP server for AI-driven storage observability, RCA, and Kubernetes cluster management.
"""

import asyncio
import sys
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Import storage tools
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

# Import Kubernetes tools
from tools.kubernetes_pods import list_pods, get_pod_status
from tools.kubernetes_nodes import list_nodes, get_node_status
from tools.kubernetes_namespaces import list_namespaces
from tools.kubernetes_resources import get_resource_usage
from tools.kubernetes_logs import get_pod_logs
from tools.kubernetes_events import get_events
from tools.kubernetes_health import get_cluster_health

# Initialize MCP server
server = Server("storage-mcp")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """
    List all available storage monitoring and Kubernetes tools.
    """
    return [
        Tool(
            name="get_disk_capacity",
            description=(
                "Get disk capacity and usage metrics for a mount point. "
                "Returns total, used, free space in GB, usage percentage, and status. "
                "Status is CRITICAL if usage > 85%."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "mount_point": {
                        "type": "string",
                        "description": "Mount point path (default: '/')",
                        "default": "/"
                    }
                }
            }
        ),
        Tool(
            name="get_disk_iops",
            description=(
                "Get disk IOPS (Input/Output Operations Per Second) metrics. "
                "Measures read_iops, write_iops, and total_iops over a specified interval. "
                "Status is DEGRADED if total_iops < 100."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "interval_sec": {
                        "type": "number",
                        "description": "Measurement interval in seconds (default: 1)",
                        "default": 1
                    }
                }
            }
        ),
        Tool(
            name="get_disk_latency",
            description=(
                "Get disk latency metrics (read and write latency in milliseconds). "
                "Status is CRITICAL if latency > 20ms."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="generate_storage_rca",
            description=(
                "Generate Root Cause Analysis (RCA) for storage issues. "
                "Analyzes capacity, IOPS, and latency data to identify problems and recommend actions. "
                "Takes outputs from capacity, iops, and latency tools as input."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "capacity_data": {
                        "type": "object",
                        "description": "Output from get_disk_capacity tool"
                    },
                    "iops_data": {
                        "type": "object",
                        "description": "Output from get_disk_iops tool"
                    },
                    "latency_data": {
                        "type": "object",
                        "description": "Output from get_disk_latency tool"
                    }
                },
                "required": ["capacity_data", "iops_data", "latency_data"]
            }
        ),
        Tool(
            name="get_disk_partitions",
            description=(
                "Get information about all disk partitions and mount points. "
                "Returns partition details, mount points, file system types, and usage for each partition."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_swap_usage",
            description=(
                "Get swap space usage and statistics. "
                "Returns total, used, and free swap space, swap in/out statistics, and status. "
                "Status is CRITICAL if swap usage > 80%."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_inode_usage",
            description=(
                "Get inode usage statistics for a file system. "
                "Returns total, used, and free inodes, usage percentage, and status. "
                "Status is CRITICAL if inode usage > 90%. Note: Not available on Windows."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "mount_point": {
                        "type": "string",
                        "description": "Mount point path (default: '/')",
                        "default": "/"
                    }
                }
            }
        ),
        Tool(
            name="get_top_io_processes",
            description=(
                "Get top processes by I/O usage. "
                "Returns processes with highest disk I/O activity including read/write bytes and counts."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "Number of top processes to return (default: 10)",
                        "default": 10
                    }
                }
            }
        ),
        Tool(
            name="get_disk_health",
            description=(
                "Get comprehensive disk health metrics including I/O wait times, disk utilization, "
                "read/write speeds, and overall health score (0-100). "
                "Status: HEALTHY (>=80), WARNING (60-79), CRITICAL (<60)."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "mount_point": {
                        "type": "string",
                        "description": "Mount point path (default: '/')",
                        "default": "/"
                    },
                    "test_duration": {
                        "type": "number",
                        "description": "Duration for performance test in seconds (default: 1.0)",
                        "default": 1.0
                    }
                }
            }
        ),
        Tool(
            name="get_storage_trends",
            description=(
                "Monitor storage trends over time by taking multiple samples. "
                "Returns trend analysis (INCREASING, DECREASING, STABLE), average/max/min usage, and sample data."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "mount_point": {
                        "type": "string",
                        "description": "Mount point to monitor (default: '/')",
                        "default": "/"
                    },
                    "samples": {
                        "type": "integer",
                        "description": "Number of samples to take (default: 5)",
                        "default": 5
                    },
                    "interval_sec": {
                        "type": "number",
                        "description": "Time between samples in seconds (default: 1.0)",
                        "default": 1.0
                    }
                }
            }
        ),
        Tool(
            name="get_cleanup_recommendations",
            description=(
                "Analyze storage and provide cleanup recommendations. "
                "Identifies large directories, estimates potential savings, and provides prioritized cleanup actions."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "mount_point": {
                        "type": "string",
                        "description": "Mount point to analyze (default: '/')",
                        "default": "/"
                    },
                    "analyze_depth": {
                        "type": "integer",
                        "description": "Directory depth to analyze (default: 2, max 3)",
                        "default": 2
                    }
                }
            }
        ),
        # Kubernetes Tools
        Tool(
            name="list_pods",
            description=(
                "List all pods in the cluster or a specific namespace. "
                "Returns pod information including name, namespace, status, node, age, and readiness."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "namespace": {
                        "type": "string",
                        "description": "Optional namespace to filter pods. If not provided, lists all namespaces."
                    }
                }
            }
        ),
        Tool(
            name="get_pod_status",
            description=(
                "Get detailed status of a specific pod. "
                "Returns pod phase, container statuses, conditions, and node information."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "pod_name": {
                        "type": "string",
                        "description": "Name of the pod"
                    },
                    "namespace": {
                        "type": "string",
                        "description": "Namespace of the pod (default: 'default')",
                        "default": "default"
                    }
                },
                "required": ["pod_name"]
            }
        ),
        Tool(
            name="list_nodes",
            description=(
                "List all nodes in the cluster. "
                "Returns node information including name, status, roles, version, and resource capacity."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_node_status",
            description=(
                "Get detailed status of a specific node. "
                "Returns node status, conditions, resources, and pods running on the node."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "node_name": {
                        "type": "string",
                        "description": "Name of the node"
                    }
                },
                "required": ["node_name"]
            }
        ),
        Tool(
            name="list_namespaces",
            description=(
                "List all namespaces in the cluster. "
                "Returns namespace information including name, status, age, and pod count."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_resource_usage",
            description=(
                "Get CPU and memory usage for pods or nodes. "
                "Requires metrics-server to be installed. Returns resource usage metrics."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "resource_type": {
                        "type": "string",
                        "description": "Type of resource ('pods' or 'nodes')",
                        "default": "pods",
                        "enum": ["pods", "nodes"]
                    },
                    "namespace": {
                        "type": "string",
                        "description": "Optional namespace to filter pods. If not provided, gets all namespaces."
                    }
                }
            }
        ),
        Tool(
            name="get_pod_logs",
            description=(
                "Get logs from a pod. "
                "Returns recent log lines from a specific pod container."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "pod_name": {
                        "type": "string",
                        "description": "Name of the pod"
                    },
                    "namespace": {
                        "type": "string",
                        "description": "Namespace of the pod (default: 'default')",
                        "default": "default"
                    },
                    "container": {
                        "type": "string",
                        "description": "Optional container name (if pod has multiple containers)"
                    },
                    "tail_lines": {
                        "type": "integer",
                        "description": "Number of lines to retrieve from the end (default: 100)",
                        "default": 100
                    }
                },
                "required": ["pod_name"]
            }
        ),
        Tool(
            name="get_events",
            description=(
                "Get Kubernetes events. "
                "Returns recent events including type, reason, message, and involved objects."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "namespace": {
                        "type": "string",
                        "description": "Optional namespace to filter events. If not provided, gets all namespaces."
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of events to return (default: 50)",
                        "default": 50
                    }
                }
            }
        ),
        Tool(
            name="get_cluster_health",
            description=(
                "Get overall cluster health status. "
                "Returns cluster status (HEALTHY, WARNING, CRITICAL), node and pod summaries, and identified issues."
            ),
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Route tool calls to the appropriate tool handler.
    """
    try:
        if name == "get_disk_capacity":
            mount_point = arguments.get("mount_point", "/")
            result = get_disk_capacity(mount_point)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_disk_iops":
            interval_sec = arguments.get("interval_sec", 1)
            result = get_disk_iops(interval_sec)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_disk_latency":
            result = get_disk_latency()
            return [TextContent(type="text", text=result)]
        
        elif name == "generate_storage_rca":
            capacity_data = arguments.get("capacity_data", {})
            iops_data = arguments.get("iops_data", {})
            latency_data = arguments.get("latency_data", {})
            result = generate_storage_rca(capacity_data, iops_data, latency_data)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_disk_partitions":
            result = get_disk_partitions()
            return [TextContent(type="text", text=result)]
        
        elif name == "get_swap_usage":
            result = get_swap_usage()
            return [TextContent(type="text", text=result)]
        
        elif name == "get_inode_usage":
            mount_point = arguments.get("mount_point", "/")
            result = get_inode_usage(mount_point)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_top_io_processes":
            limit = arguments.get("limit", 10)
            result = get_top_io_processes(limit)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_disk_health":
            mount_point = arguments.get("mount_point", "/")
            test_duration = arguments.get("test_duration", 1.0)
            result = get_disk_health(mount_point, test_duration)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_storage_trends":
            mount_point = arguments.get("mount_point", "/")
            samples = arguments.get("samples", 5)
            interval_sec = arguments.get("interval_sec", 1.0)
            result = get_storage_trends(mount_point, samples, interval_sec)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_cleanup_recommendations":
            mount_point = arguments.get("mount_point", "/")
            analyze_depth = arguments.get("analyze_depth", 2)
            result = get_cleanup_recommendations(mount_point, analyze_depth)
            return [TextContent(type="text", text=result)]
        
        # Kubernetes Tools
        elif name == "list_pods":
            namespace = arguments.get("namespace")
            result = list_pods(namespace)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_pod_status":
            pod_name = arguments.get("pod_name")
            namespace = arguments.get("namespace", "default")
            result = get_pod_status(pod_name, namespace)
            return [TextContent(type="text", text=result)]
        
        elif name == "list_nodes":
            result = list_nodes()
            return [TextContent(type="text", text=result)]
        
        elif name == "get_node_status":
            node_name = arguments.get("node_name")
            result = get_node_status(node_name)
            return [TextContent(type="text", text=result)]
        
        elif name == "list_namespaces":
            result = list_namespaces()
            return [TextContent(type="text", text=result)]
        
        elif name == "get_resource_usage":
            resource_type = arguments.get("resource_type", "pods")
            namespace = arguments.get("namespace")
            result = get_resource_usage(resource_type, namespace)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_pod_logs":
            pod_name = arguments.get("pod_name")
            namespace = arguments.get("namespace", "default")
            container = arguments.get("container")
            tail_lines = arguments.get("tail_lines", 100)
            result = get_pod_logs(pod_name, namespace, container, tail_lines)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_events":
            namespace = arguments.get("namespace")
            limit = arguments.get("limit", 50)
            result = get_events(namespace, limit)
            return [TextContent(type="text", text=result)]
        
        elif name == "get_cluster_health":
            result = get_cluster_health()
            return [TextContent(type="text", text=result)]
        
        else:
            return [TextContent(
                type="text",
                text=f"Error: Unknown tool '{name}'"
            )]
    
    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error executing tool '{name}': {str(e)}"
        )]


async def main():
    """
    Main entry point for the MCP server.
    Runs the server using stdio transport for JSON-RPC communication.
    """
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
