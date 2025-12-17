import sqlite3
import datetime
import os
from typing import List, Optional, Tuple

# Use absolute path based on this file's directory
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "context.db")

class DatabaseManager:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def initialize(self):
        """Create tables if they don't exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Table: contexts
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS contexts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    raw_value TEXT NOT NULL,
                    source TEXT DEFAULT 'user',
                    media_type TEXT DEFAULT 'text/plain',
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    deleted_at DATETIME
                )
            """)

            # Table: tags
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL
                )
            """)
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_tag_name ON tags(name)")

            # Table: context_tags
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS context_tags (
                    context_id INTEGER,
                    tag_id INTEGER,
                    PRIMARY KEY (context_id, tag_id),
                    FOREIGN KEY (context_id) REFERENCES contexts(id) ON DELETE CASCADE,
                    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
                )
            """)
            # Check and add origin column to contexts if it doesn't exist
            cursor.execute("PRAGMA table_info(contexts)")
            columns = [info[1] for info in cursor.fetchall()]
            if "origin" not in columns:
                cursor.execute("ALTER TABLE contexts ADD COLUMN origin TEXT")
            
            conn.commit()

    def store_context(self, raw_value: str, tags: List[str], origin: Optional[str] = None) -> str:
        """
        Store a new context with associated tags.
        Returns a success message.
        """
        if not raw_value:
            raise ValueError("raw_value cannot be empty")
            
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Insert context
            cursor.execute(
                "INSERT INTO contexts (raw_value, origin) VALUES (?, ?)",
                (raw_value, origin)
            )
            context_id = cursor.lastrowid
            
            # Handle tags
            for tag in tags:
                tag = tag.strip()
                if not tag:
                    continue
                    
                # Ensure tag exists
                cursor.execute(
                    "INSERT OR IGNORE INTO tags (name) VALUES (?)",
                    (tag,)
                )
                
                # Get tag_id
                cursor.execute("SELECT id FROM tags WHERE name = ?", (tag,))
                tag_id = cursor.fetchone()[0]
                
                # Link context and tag
                cursor.execute(
                    "INSERT OR IGNORE INTO context_tags (context_id, tag_id) VALUES (?, ?)",
                    (context_id, tag_id)
                )
            
            conn.commit()
            return f"Stored context with ID {context_id}"

    def retrieve_context(self, search_tags: List[str]) -> List[str]:
        """
        Retrieve contexts that match ANY of the search tags.
        Excludes soft-deleted items.
        """
        if not search_tags:
            return []
            
        placeholders = ','.join(['?'] * len(search_tags))
        query = f"""
            SELECT DISTINCT c.raw_value
            FROM contexts c
            JOIN context_tags ct ON c.id = ct.context_id
            JOIN tags t ON ct.tag_id = t.id
            WHERE t.name IN ({placeholders})
            AND c.deleted_at IS NULL
        """
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, search_tags)
            results = cursor.fetchall()
            return [row[0] for row in results]

    def delete_context(self, context_id: int) -> str:
        """
        Soft delete a context by ensuring deleted_at is set.
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE contexts SET deleted_at = CURRENT_TIMESTAMP WHERE id = ?",
                (context_id,)
            )
            if cursor.rowcount == 0:
                return f"Context ID {context_id} not found."
            
            conn.commit()
            return f"Context ID {context_id} marked as deleted."
