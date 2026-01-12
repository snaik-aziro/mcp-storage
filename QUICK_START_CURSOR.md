# Quick Start: Storage MCP in Cursor

## Fast Setup (4 Steps)

### Step 0: Clone and Setup Repository

```bash
# Clone the repository
git clone https://github.com/snaik-aziro/mcp-storage.git
cd mcp-storage

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Get your repository path:**
```bash
pwd  # Copy this path - you'll need it for Cursor settings
```

### Step 1: Open Cursor Settings

- **macOS**: `Cmd + ,` or `Cursor` → `Settings`
- **Windows/Linux**: `Ctrl + ,` or `File` → `Preferences` → `Settings`

### Step 2: Add MCP Configuration

Search for **"MCP"** in settings, then add this configuration:

**Replace `/path/to/mcp-storage` with your actual repository path:**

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

**Example (macOS):**
```json
{
  "mcpServers": {
    "storage-mcp": {
      "command": "/Users/john/mcp-storage/venv/bin/python",
      "args": [
        "/Users/john/mcp-storage/app.py"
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
        "/path/to/mcp-storage/run_storage_mcp.sh"
      ]
    }
  }
}
```

### Step 3: Restart Cursor

Restart Cursor completely to load the MCP server.

## Verify It Works

In Cursor's AI chat, try:
- "Check my disk capacity"
- "What's the storage health score?"
- "Show me top I/O processes"

If Cursor uses the tools automatically, it's working! ✅

## Troubleshooting

**Server not connecting?**
1. Test manually: `cd ~/mcp-storage && source venv/bin/activate && python app.py`
2. Check Python path is correct (use absolute path from `pwd`)
3. Verify venv exists and has dependencies installed: `pip list | grep mcp`
4. Make sure you're using the path where you cloned the repository

**Need more help?** See [CURSOR_SETUP.md](CURSOR_SETUP.md) for detailed instructions.
