from typing import List, Optional
from database import DatabaseManager
from llm_helper import extract_tags_from_text

class ContextService:
    def __init__(self, db_path: str = None):
        self.db = DatabaseManager(db_path) if db_path else DatabaseManager()
        self.db.initialize()

    def store(self, raw_value: str, tags: List[str], origin: Optional[str] = None) -> str:
        """
        Store a new context with associated tags, automatically enriching with LLM extracted tags.
        """
        # Extract tags using LLM
        extracted_tags = extract_tags_from_text(raw_value)
        
        # Merge and deduplicate tags
        all_tags = list(set(tags + extracted_tags))
        
        return self.db.store_context(raw_value, all_tags, origin)

    def retrieve(self, search_tags: List[str]) -> List[str]:
        """
        Retrieve contexts that match any of the provided tags.
        """
        return self.db.retrieve_context(search_tags)

    def delete(self, context_id: int) -> str:
        """
        Soft delete a context by ID.
        """
        return self.db.delete_context(context_id)
