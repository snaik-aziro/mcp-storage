# Configuring Storage MCP Server in Cursor

This guide explains how to configure the Storage MCP server in Cursor IDE settings so you can use it with Cursor's AI features.

## Prerequisites

1. ✅ Storage MCP server is set up and working
2. ✅ Virtual environment is created and dependencies installed
3. ✅ Cursor IDE is installed

## Configuration Steps

### Step 1: Locate Cursor Settings

1. Open **Cursor IDE**
2. Go to **Settings**:
   - **macOS**: `Cursor` → `Settings` (or `Cmd + ,`)
   - **Windows/Linux**: `File` → `Preferences` → `Settings` (or `Ctrl + ,`)

### Step 2: Find MCP Settings

1. In Settings, search for **"MCP"** or **"Model Context Protocol"**
2. Look for **"MCP Servers"** or **"MCP Configuration"** section
3. Or navigate to: **Features** → **MCP** → **Servers**

### Step 3: Add Storage MCP Server

Add the following configuration to your Cursor MCP settings:

#### Option A: JSON Configuration (Recommended)

If Cursor uses a JSON config file (usually `settings.json` or `mcp.json`):

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "python",
      "args": [
        "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/app.py"
      ],
      "env": {
        "PYTHONPATH": "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage"
      }
    }
  }
}
```

#### Option B: Using Virtual Environment

If you want to use the virtual environment (recommended):

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/venv/bin/python",
      "args": [
        "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/app.py"
      ]
    }
  }
}
```

#### Option C: Shell Script Wrapper (Most Reliable)

Create a wrapper script for better reliability:

1. **Create wrapper script** (`run_storage_mcp.sh`):

```bash
#!/bin/bash
cd /Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage
source venv/bin/activate
python app.py
```

2. **Make it executable**:
```bash
chmod +x run_storage_mcp.sh
```

3. **Configure in Cursor**:
```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/run_storage_mcp.sh"
    }
  }
}
```

### Step 4: Verify Configuration

1. **Restart Cursor** to load the new MCP server configuration
2. **Check MCP Status**:
   - Look for MCP server status indicator in Cursor
   - Check if "storage-mcp" appears in the MCP servers list
   - Verify it shows as "Connected" or "Running"

### Step 5: Test in Cursor

Once configured, you can use the Storage MCP tools in Cursor's AI chat:

**Example prompts:**
- "Check disk capacity using the storage MCP"
- "What's the disk health score?"
- "Show me the top I/O processes"
- "Generate a storage RCA report"
- "What are the storage cleanup recommendations?"

## Alternative: Cursor Settings File Location

### macOS
```
~/Library/Application Support/Cursor/User/settings.json
```

### Windows
```
%APPDATA%\Cursor\User\settings.json
```

### Linux
```
~/.config/Cursor/User/settings.json
```

## Troubleshooting

### MCP Server Not Appearing

1. **Check Python path**: Ensure Python path is correct
2. **Check virtual environment**: Verify venv is activated or use full path
3. **Check file permissions**: Ensure `app.py` is executable
4. **Check logs**: Look for MCP server errors in Cursor's developer console

### Permission Errors

1. **Make script executable**:
   ```bash
   chmod +x app.py
   chmod +x run_storage_mcp.sh
   ```

2. **Check file ownership**:
   ```bash
   ls -la app.py
   ```

### Import Errors

1. **Verify dependencies**:
   ```bash
   cd mcp_storage
   source venv/bin/activate
   pip list | grep -E "mcp|psutil"
   ```

2. **Reinstall if needed**:
   ```bash
   pip install -r requirements.txt
   ```

### Server Not Responding

1. **Test server manually**:
   ```bash
   cd mcp_storage
   source venv/bin/activate
   python app.py
   ```
   (Should wait for input - this is normal)

2. **Check JSON-RPC format**: Ensure Cursor is sending proper JSON-RPC requests

## Advanced Configuration

### Multiple MCP Servers

You can configure multiple MCP servers:

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "python",
      "args": ["/path/to/mcp_storage/app.py"]
    },
    "other-mcp": {
      "command": "python",
      "args": ["/path/to/other/app.py"]
    }
  }
}
```

### Environment Variables

Add environment variables if needed:

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "python",
      "args": ["/path/to/app.py"],
      "env": {
        "PYTHONPATH": "/path/to/mcp_storage",
        "LOG_LEVEL": "INFO"
      }
    }
  }
}
```

## Using MCP Tools in Cursor

Once configured, Cursor's AI can:

1. **Automatically use tools** when relevant to your questions
2. **Access storage metrics** when you ask about disk space, performance, etc.
3. **Generate RCA reports** when investigating storage issues
4. **Provide recommendations** based on real-time storage data

### Example Interactions

**You**: "Check my disk usage"
**Cursor AI**: Uses `get_disk_capacity` tool and shows results

**You**: "What's causing slow disk performance?"
**Cursor AI**: Uses multiple tools (capacity, IOPS, latency, health) and generates RCA

**You**: "Which processes are using the most disk I/O?"
**Cursor AI**: Uses `get_top_io_processes` tool

## Verification Checklist

- [ ] MCP server configuration added to Cursor settings
- [ ] Python path is correct
- [ ] Virtual environment path is correct (if using)
- [ ] Script is executable
- [ ] Cursor restarted after configuration
- [ ] MCP server shows as connected in Cursor
- [ ] Can use tools in Cursor AI chat

## Support

If you encounter issues:

1. Check Cursor's developer console for errors
2. Verify the MCP server runs manually: `python app.py`
3. Check Cursor's MCP documentation
4. Review the Storage MCP server logs

## Next Steps

After configuration:

1. **Test basic queries**: Ask Cursor about disk space
2. **Try advanced queries**: Request storage health analysis
3. **Use in workflows**: Integrate into your development workflow
4. **Monitor performance**: Check if MCP server is responsive

Your Storage MCP server is now ready to use with Cursor's AI features! 🚀
