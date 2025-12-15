from typing import List, Optional
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
from database import DatabaseManager
from llm_helper import extract_tags_from_text

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("Universal Context")

# Initialize Database
db = DatabaseManager()
db.initialize()

@mcp.tool()
def store_context(raw_value: str, tags: List[str], origin: Optional[str] = None) -> str:
    """
    Save a new piece of context or update an existing one.
    
    Args:
        raw_value: The text content to store.
        tags: A list of descriptive tags for the context.
        origin: The source of the context (optional).
    """
    # Extract tags using LLM
    extracted_tags = extract_tags_from_text(raw_value)
    
    # Merge and deduplicate tags
    all_tags = list(set(tags + extracted_tags))
    
    return db.store_context(raw_value, all_tags, origin)

@mcp.tool()
def retrieve_context(search_tags: List[str]) -> List[str]:
    """
    Fetch relevant context based on search tags.
    
    Args:
        search_tags: List of tags to search for.
    """
    return db.retrieve_context(search_tags)

@mcp.tool()
def delete_context(context_id: int) -> str:
    """
    Mark information as obsolete (soft delete).
    
    Args:
        context_id: The ID of the context to delete.
    """
    return db.delete_context(context_id)

if __name__ == "__main__":
    mcp.run()
