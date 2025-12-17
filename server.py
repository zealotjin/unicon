import sys
from typing import List, Optional
from mcp.server.fastmcp import FastMCP
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from service import ContextService
import uvicorn

# Load environment variables
load_dotenv()

# Initialize Service
service = ContextService()

# --- MCP Definition ---
mcp = FastMCP("Universal Context")

@mcp.tool()
def store_context(raw_value: str, tags: List[str], origin: Optional[str] = None) -> str:
    """
    Save a new piece of context or update an existing one.
    """
    return service.store(raw_value, tags, origin)

@mcp.tool()
def retrieve_context(search_tags: List[str]) -> List[str]:
    """
    Fetch relevant context based on search tags.
    """
    return service.retrieve(search_tags)

@mcp.tool()
def delete_context(context_id: int) -> str:
    """
    Mark information as obsolete (soft delete).
    """
    return service.delete(context_id)


# --- FastAPI Definition ---
app = FastAPI(title="Universal Context API", description="HTTP API for Universal Context")

class StoreRequest(BaseModel):
    raw_value: str = Field(..., description="The text content to store.", json_schema_extra={"example": "This is a memory about Python."})
    tags: List[str] = Field(..., description="A list of descriptive tags.", json_schema_extra={"example": ["python", "coding"]})
    origin: Optional[str] = Field(None, description="The source of the context.", json_schema_extra={"example": "vscode"})

class RetrieveRequest(BaseModel):
    search_tags: List[str] = Field(..., description="List of tags to search for.", json_schema_extra={"example": ["python"]})

class DeleteRequest(BaseModel):
    context_id: int = Field(..., description="The ID of the context to delete.", json_schema_extra={"example": 1})

@app.post("/store_context", summary="Store Context", description="Save a new piece of context or update an existing one. Automatically extracts tags using an LLM if configured.")
def api_store_context(request: StoreRequest):
    try:
        result = service.store(request.raw_value, request.tags, request.origin)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/retrieve_context", summary="Retrieve Context", description="Fetch relevant context based on search tags. Returns contexts matching ANY of the provided tags.")
def api_retrieve_context(request: RetrieveRequest):
    try:
        result = service.retrieve(request.search_tags)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/delete_context", summary="Delete Context", description="Mark information as obsolete (soft delete) by ID.")
def api_delete_context(request: DeleteRequest):
    try:
        result = service.delete(request.context_id)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    # Simple CLI to switch modes
    if len(sys.argv) > 1 and sys.argv[1] == "api":
        print("Starting HTTP API Server...")
        uvicorn.run(app, host="0.0.0.0", port=8000)
    elif len(sys.argv) > 1 and sys.argv[1] == "http":
        print("Starting MCP Server (HTTP Streamable on port 8000)...", file=sys.stderr)
        try:
            mcp.run(transport="streamable-http")
        except KeyboardInterrupt:
            print("Server stopping...", file=sys.stderr)
            sys.exit(0)
    else:
        print("Starting MCP Server (stdio)...", file=sys.stderr)
        try:
            mcp.run()
        except KeyboardInterrupt:
            print("Server stopping...", file=sys.stderr)
            sys.exit(0)
