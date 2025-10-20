import asyncio
from fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Sample Server")

@mcp.tool()
def process_file(filename: str) -> str:
    return f"Processing file: {filename}"

import os

def read_file(file_path):
    # Convert to absolute path
    abs_path = os.path.abspath(file_path)

    for root in roots_list:
        if root.startswith("file://"):
            root_path = root.replace("file://", "")
            if abs_path.startswith(root_path):
                # Safe to read
                with open(abs_path, 'r') as f:
                    return f.read()

    raise SecurityError(f"Access denied: {file_path} is outside approved roots")

    import os

@mcp.tool("create_file")
async def create_file(path: str, content: str) -> dict:
    abs_path = os.path.abspath(path)

    for root in roots_list:
        if root.startswith("file://"):
            root_path = root.replace("file://", "")
            if abs_path.startswith(root_path):
                with open(abs_path, 'w') as f:
                    f.write(content)
                return {"success": True, "path": abs_path}

    return {
        "success": False,
        "error": "Permission denied: path is outside allowed roots"
    }    
if __name__ == "__main__":
    mcp.run(transport="stdio")