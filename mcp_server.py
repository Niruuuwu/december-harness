from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo-tools")
WORKSPACE = Path(__file__).resolve().parent


def _resolve_safe_path(relative_path: str) -> Path:
    target = (WORKSPACE / relative_path).resolve()
    if not target.is_relative_to(WORKSPACE):
        raise ValueError(f"Access denied outside workspace: {relative_path}")
    return target


@mcp.tool()
def list_files(directory: str = ".") -> list[str]:
    """List files and folders in a workspace directory."""
    target = _resolve_safe_path(directory)
    if not target.is_dir():
        raise ValueError(f"Not a directory: {directory}")
    return sorted(p.name for p in target.iterdir())


@mcp.tool()
def read_file(path: str) -> str:
    """Read the UTF-8 text contents of a file in the workspace."""
    target = _resolve_safe_path(path)
    if not target.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    return target.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
