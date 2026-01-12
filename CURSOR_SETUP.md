# Configuring Storage MCP Server in Cursor

This guide explains how to configure the Storage MCP server in Cursor IDE settings so you can use it with Cursor's AI features.

## Table of Contents

1. [Quick Setup](#quick-setup-3-steps)
2. [Detailed Configuration](#detailed-configuration-steps)
3. [Using MCP Tools in Cursor](#using-mcp-tools-in-cursor)
4. [Verification](#verification)
5. [Troubleshooting](#troubleshooting)
6. [Advanced Configuration](#advanced-configuration)

## Prerequisites

1. ✅ Storage MCP server is set up and working
2. ✅ Virtual environment is created and dependencies installed
3. ✅ Cursor IDE is installed
4. ✅ Git repository cloned (or code available locally)

## Quick Setup (3 Steps)

### Step 1: Open Cursor Settings

**Method 1: Keyboard Shortcut**
- **macOS**: Press `Cmd + ,` (Command + Comma)
- **Windows/Linux**: Press `Ctrl + ,` (Control + Comma)

**Method 2: Menu**
- **macOS**: `Cursor` → `Settings` → `Settings...`
- **Windows/Linux**: `File` → `Preferences` → `Settings`

**Method 3: Command Palette**
- Press `Cmd + Shift + P` (macOS) or `Ctrl + Shift + P` (Windows/Linux)
- Type "Preferences: Open Settings"
- Press Enter

### Step 2: Find MCP Settings

In the Settings search bar, type: **`MCP`** or **`Model Context Protocol`**

You should see:
- **"MCP Servers"** section
- Or **"Features"** → **"MCP"** → **"Servers"**

### Step 3: Add Storage MCP Configuration

Click **"Edit in settings.json"** or find the JSON settings file, then add:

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

**Save the settings file** (`Cmd + S` or `Ctrl + S`)

### Step 4: Restart Cursor

**Important**: Restart Cursor completely for MCP server to load:
- **macOS**: `Cursor` → `Quit Cursor` (or `Cmd + Q`), then reopen
- **Windows/Linux**: `File` → `Exit`, then reopen

## Detailed Configuration Steps

### Method 1: Using Settings UI

1. **Open Settings** (see Quick Setup above)
2. **Search for "MCP"** in the settings search bar
3. **Click "Edit in settings.json"** button (usually at the top right)
4. **Add the configuration** (see below)
5. **Save and restart Cursor**

### Method 2: Direct JSON File Edit

1. **Open Command Palette**: `Cmd + Shift + P` (macOS) or `Ctrl + Shift + P` (Windows/Linux)
2. **Type**: "Preferences: Open User Settings (JSON)"
3. **Press Enter**
4. **Add the MCP configuration** to the JSON file
5. **Save and restart Cursor**

### Method 3: Manual File Edit

**Locate settings.json file:**

- **macOS**: `~/Library/Application Support/Cursor/User/settings.json`
- **Windows**: `%APPDATA%\Cursor\User\settings.json`
- **Linux**: `~/.config/Cursor/User/settings.json`

**Open the file** in a text editor and add the MCP configuration.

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

**Symptoms**: MCP server doesn't show up in Cursor, tools not available

**Solutions**:

1. **Verify Python path**:
   ```bash
   which python3
   # Use the exact path in Cursor config
   ```

2. **Check virtual environment exists**:
   ```bash
   ls -la /Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/venv/bin/python
   ```

3. **Test server manually**:
   ```bash
   cd mcp_storage
   source venv/bin/activate
   python app.py
   ```
   (Should wait for input - this is normal for stdio servers)

4. **Check Cursor logs**:
   - Open Developer Tools: `Help` → `Toggle Developer Tools`
   - Check Console for MCP-related errors

5. **Verify JSON syntax**: Ensure no syntax errors in settings.json

### Permission Errors

**Symptoms**: "Permission denied" or "Cannot execute"

**Solutions**:

1. **Make scripts executable**:
   ```bash
   chmod +x app.py
   chmod +x run_storage_mcp.sh
   ```

2. **Check file ownership**:
   ```bash
   ls -la app.py
   ```

3. **Use wrapper script** instead of direct Python call

### Import Errors

**Symptoms**: "ModuleNotFoundError" or import failures

**Solutions**:

1. **Verify dependencies installed**:
   ```bash
   cd mcp_storage
   source venv/bin/activate
   pip list | grep -E "mcp|psutil"
   ```

2. **Reinstall dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Check Python version** (needs 3.8+):
   ```bash
   python --version
   ```

### Server Not Responding

**Symptoms**: Tools timeout or don't return data

**Solutions**:

1. **Test server manually** (see above)
2. **Check for blocking operations**: Some tools wait for intervals
3. **Verify stdio communication**: Server should read from stdin, write to stdout
4. **Check for errors in tool execution**: Review tool code for issues

### Configuration Not Saving

**Symptoms**: Settings don't persist after restart

**Solutions**:

1. **Save settings explicitly**: `Cmd + S` or `Ctrl + S` after editing
2. **Check file permissions** on settings.json
3. **Edit settings.json directly** instead of UI if needed
4. **Verify JSON syntax** is valid

### Tools Not Being Called

**Symptoms**: Cursor AI doesn't use tools automatically

**Solutions**:

1. **Be explicit in requests**: "Use the storage MCP to check disk capacity"
2. **Check MCP server is connected**: Verify status in Cursor
3. **Restart Cursor**: Sometimes needed after configuration
4. **Check tool names**: Ensure they match exactly in app.py

### Path Issues

**Symptoms**: "File not found" or path errors

**Solutions**:

1. **Use absolute paths** in configuration (not relative)
2. **Verify paths exist**:
   ```bash
   ls -la /Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/app.py
   ```

3. **Use wrapper script** for better path handling
4. **Check for spaces in paths**: May need escaping or quotes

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

Once configured and Cursor is restarted, the Storage MCP tools are available to Cursor's AI.

### How It Works

1. **You ask a question** in Cursor's AI chat
2. **Cursor AI analyzes** your question
3. **If relevant**, Cursor automatically calls the appropriate Storage MCP tool
4. **Tool executes** and returns data
5. **Cursor AI uses the data** to answer your question

### Example Interactions

#### Example 1: Basic Disk Check

**You ask:**
```
Check my disk usage
```

**Cursor AI will:**
- Automatically call `get_disk_capacity` tool
- Display results like:
  ```
  Disk Usage: 3.5% (11.35 GB used of 460.43 GB total)
  Status: OK
  Free Space: 309.21 GB
  ```

#### Example 2: Performance Analysis

**You ask:**
```
What's causing slow disk performance? Analyze the storage system.
```

**Cursor AI will:**
- Call `get_disk_capacity` to check usage
- Call `get_disk_iops` to measure I/O operations
- Call `get_disk_latency` to check latency
- Call `get_disk_health` for health score
- Call `generate_storage_rca` to analyze all data
- Provide comprehensive analysis with recommendations

#### Example 3: Process Investigation

**You ask:**
```
Which processes are using the most disk I/O?
```

**Cursor AI will:**
- Call `get_top_io_processes` tool
- Show top processes with I/O statistics
- Identify potential bottlenecks

#### Example 4: Storage Health Check

**You ask:**
```
What's the overall health of my storage system?
```

**Cursor AI will:**
- Call `get_disk_health` tool
- Display health score (0-100)
- Show I/O wait times, speeds, and status
- Provide health assessment

#### Example 5: Cleanup Recommendations

**You ask:**
```
What can I clean up to free disk space?
```

**Cursor AI will:**
- Call `get_cleanup_recommendations` tool
- Identify large directories
- Estimate potential savings
- Provide prioritized cleanup actions

#### Example 6: Trend Analysis

**You ask:**
```
Is my disk usage increasing? Show me storage trends.
```

**Cursor AI will:**
- Call `get_storage_trends` tool
- Analyze usage over time
- Show trend (INCREASING/DECREASING/STABLE)
- Display average, min, max usage

### Advanced Usage Examples

#### Multi-Tool Analysis

**You ask:**
```
Give me a complete storage analysis including capacity, performance, health, and recommendations.
```

**Cursor AI will use multiple tools:**
- Capacity check
- IOPS measurement
- Latency analysis
- Health scoring
- Process I/O analysis
- RCA generation
- Cleanup recommendations

#### Specific Mount Point

**You ask:**
```
Check the disk usage and health of /Volumes/Data
```

**Cursor AI will:**
- Use tools with specific mount point parameter
- Provide analysis for that specific partition

#### Troubleshooting

**You ask:**
```
My system is slow. Is it a storage issue? Investigate and provide RCA.
```

**Cursor AI will:**
- Run comprehensive storage diagnostics
- Generate detailed RCA report
- Identify issues and provide solutions

### Tips for Best Results

1. **Be specific**: "Check disk capacity" works better than "disk"
2. **Ask for analysis**: "Analyze storage performance" triggers multiple tools
3. **Request RCA**: "Generate storage RCA" gets comprehensive analysis
4. **Specify mount points**: "Check /home disk usage" for specific paths
5. **Ask for recommendations**: "What should I clean up?" gets cleanup suggestions

### What Cursor AI Can Do

✅ **Monitor storage metrics** in real-time  
✅ **Identify performance issues** automatically  
✅ **Generate RCA reports** for storage problems  
✅ **Provide cleanup recommendations** with priorities  
✅ **Track storage trends** over time  
✅ **Analyze process I/O** to find bottlenecks  
✅ **Health scoring** for proactive monitoring  
✅ **Multi-partition analysis** for complex systems

## Verification

### Step 1: Check MCP Server Status

After restarting Cursor:

1. **Open Command Palette**: `Cmd + Shift + P` (macOS) or `Ctrl + Shift + P` (Windows/Linux)
2. **Type**: "MCP" or "Model Context Protocol"
3. **Look for**: MCP server status or connection indicators
4. **Check**: If "storage-mcp" appears in the list and shows as "Connected" or "Running"

### Step 2: Test in AI Chat

1. **Open Cursor's AI chat** (usually `Cmd + L` or `Ctrl + L`)
2. **Ask a simple question**: "Check my disk capacity"
3. **Observe**: Cursor should automatically use the Storage MCP tool
4. **Verify**: You should see storage metrics in the response

### Step 3: Verify Tool Execution

If Cursor shows tool usage, you'll see:
- Tool name being called (e.g., "get_disk_capacity")
- Tool execution status
- Results returned from the tool
- AI response based on tool data

### Verification Checklist

- [ ] MCP server configuration added to Cursor settings
- [ ] Python path is correct (verify with `which python` in terminal)
- [ ] Virtual environment path is correct (verify venv exists)
- [ ] Script is executable (`chmod +x app.py` if needed)
- [ ] Cursor restarted completely after configuration
- [ ] MCP server shows as connected in Cursor (if status available)
- [ ] Can use tools in Cursor AI chat (test with simple query)
- [ ] Tools return actual data (not errors)

### Quick Test Commands

Try these in Cursor's AI chat to verify:

1. **Basic test**: "What's my disk usage?"
2. **Health test**: "What's the storage health score?"
3. **Process test**: "Show top I/O processes"
4. **RCA test**: "Generate a storage RCA report"

## Step-by-Step Configuration Example

Here's a complete walkthrough:

### 1. Open Cursor Settings

```
Press: Cmd + , (macOS) or Ctrl + , (Windows/Linux)
```

### 2. Search for MCP

```
Type in search bar: "MCP"
```

### 3. Click "Edit in settings.json"

Look for the button/link to edit JSON directly.

### 4. Add Configuration

Your `settings.json` should look like this:

```json
{
  // ... other Cursor settings ...
  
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

### 5. Save and Restart

- Save: `Cmd + S` (macOS) or `Ctrl + S` (Windows/Linux)
- Quit Cursor completely
- Reopen Cursor

### 6. Test It

Open AI chat (`Cmd + L`) and ask: **"Check my disk capacity"**

## Visual Guide (What to Look For)

### In Cursor Settings

When you search for "MCP", you should see:
- **MCP Servers** section
- **Add Server** or **Edit** button
- **JSON configuration** option

### In AI Chat

When tools work, you might see:
- Tool execution indicators
- "Using storage-mcp tool..." messages
- Actual storage data in responses

### Status Indicators

Cursor may show:
- ✅ Green indicator = MCP server connected
- ⚠️ Yellow indicator = Warning/partial connection
- ❌ Red indicator = Connection failed

## Common Configuration Formats

### Format 1: Direct Python (Simple)

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "python",
      "args": ["/full/path/to/app.py"]
    }
  }
}
```

### Format 2: Virtual Environment (Recommended)

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/full/path/to/venv/bin/python",
      "args": ["/full/path/to/app.py"]
    }
  }
}
```

### Format 3: Wrapper Script (Most Reliable)

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/bin/bash",
      "args": ["/full/path/to/run_storage_mcp.sh"]
    }
  }
}
```

### Format 4: With Environment Variables

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "python",
      "args": ["/full/path/to/app.py"],
      "env": {
        "PYTHONPATH": "/full/path/to/mcp_storage"
      }
    }
  }
}
```

## Support

If you encounter issues:

1. **Check Cursor's developer console** for errors:
   - `Help` → `Toggle Developer Tools` → `Console` tab
   - Look for MCP-related errors

2. **Verify the MCP server runs manually**:
   ```bash
   cd mcp_storage
   source venv/bin/activate
   python app.py
   ```
   (Should wait for input - this is normal)

3. **Check Cursor's MCP documentation**: 
   - Look for MCP settings in Cursor help
   - Check Cursor's GitHub or documentation site

4. **Review the Storage MCP server logs**: 
   - Check for Python errors
   - Verify all dependencies are installed

5. **Test tools directly**:
   ```bash
   python test_tools.py
   ```

## Next Steps

After successful configuration:

1. ✅ **Test basic queries**: "What's my disk usage?"
2. ✅ **Try advanced queries**: "Analyze storage performance"
3. ✅ **Use in workflows**: Integrate into your development workflow
4. ✅ **Monitor performance**: Check if MCP server is responsive
5. ✅ **Explore all tools**: Try different storage-related questions

## Example Workflow

### Daily Storage Monitoring

```
You: "Check storage health"
Cursor: [Uses get_disk_health] → Shows health score and status

You: "Any issues?"
Cursor: [Uses generate_storage_rca] → Provides comprehensive analysis
```

### Troubleshooting Workflow

```
You: "System is slow, is it storage?"
Cursor: [Uses multiple tools] → Full diagnostic report

You: "What should I do?"
Cursor: [Uses cleanup_recommendations] → Actionable steps
```

### Performance Analysis

```
You: "Analyze disk performance"
Cursor: [Uses capacity, IOPS, latency, health] → Complete performance report
```

Your Storage MCP server is now ready to use with Cursor's AI features! 🚀

## Additional Resources

- **Repository**: https://github.com/snaik-aziro/mcp-storage
- **MCP Documentation**: https://modelcontextprotocol.io
- **Cursor Documentation**: Check Cursor's help menu for MCP info
