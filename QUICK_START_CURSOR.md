# Quick Start: Storage MCP in Cursor

## Fast Setup (3 Steps)

### Step 1: Open Cursor Settings

- **macOS**: `Cmd + ,` or `Cursor` → `Settings`
- **Windows/Linux**: `Ctrl + ,` or `File` → `Preferences` → `Settings`

### Step 2: Add MCP Configuration

Search for **"MCP"** in settings, then add this configuration:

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

**Or use the wrapper script** (more reliable):

```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/bin/bash",
      "args": [
        "/Users/sagar.naik/Desktop/projects/sample-kubernetes-app-for-rca/gsheet_auto/mcp_storage/run_storage_mcp.sh"
      ]
    }
  }
}
```

### Step 3: Restart Cursor

Restart Cursor to load the MCP server.

## Verify It Works

In Cursor's AI chat, try:
- "Check my disk capacity"
- "What's the storage health score?"
- "Show me top I/O processes"

If Cursor uses the tools automatically, it's working! ✅

## Troubleshooting

**Server not connecting?**
1. Test manually: `cd mcp_storage && source venv/bin/activate && python app.py`
2. Check Python path is correct
3. Verify venv exists and has dependencies installed

**Need more help?** See [CURSOR_SETUP.md](CURSOR_SETUP.md) for detailed instructions.
