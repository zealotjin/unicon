
### 1\. Table: `contexts`

This table stores the core units of information (memories).

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| **`id`** | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique identifier for the context item. |
| **`raw_value`** | `TEXT` | `NOT NULL` | The actual content/memory string. |
| **`source`** | `TEXT` | `DEFAULT 'user'` | The origin of the data (e.g., `'manual'`, `'claude_desktop'`, `'agent_x'`). |
| **`media_type`** | `TEXT` | `DEFAULT 'text/plain'` | Format hint for parsing (e.g., `'application/json'`, `'text/markdown'`). |
| **`created_at`** | `DATETIME` | `DEFAULT CURRENT_TIMESTAMP` | Timestamp of creation. |
| **`updated_at`** | `DATETIME` | `DEFAULT CURRENT_TIMESTAMP` | Timestamp of last modification. |
| **`deleted_at`** | `DATETIME` | `NULLABLE` | If set, the item is considered "soft deleted" (trash bin). |

```sql
CREATE TABLE IF NOT EXISTS contexts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    raw_value TEXT NOT NULL,
    source TEXT DEFAULT 'user',
    media_type TEXT DEFAULT 'text/plain',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    deleted_at DATETIME
);
```

### 2\. Table: `tags`

This table acts as the controlled vocabulary for categorization.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| **`id`** | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique identifier for the tag. |
| **`name`** | `TEXT` | `UNIQUE NOT NULL` | The tag string (e.g., "python"). |

```sql
CREATE TABLE IF NOT EXISTS tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
);

-- Index for faster search performance
CREATE INDEX IF NOT EXISTS idx_tag_name ON tags(name);
```

### 3\. Table: `context_tags`

This junction table manages the **Many-to-Many (N:M)** relationship between contexts and tags.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| **`context_id`** | `INTEGER` | `FOREIGN KEY` | Reference to `contexts.id`. |
| **`tag_id`** | `INTEGER` | `FOREIGN KEY` | Reference to `tags.id`. |

*Note: The Primary Key is a composite of both columns.*

```sql
CREATE TABLE IF NOT EXISTS context_tags (
    context_id INTEGER,
    tag_id INTEGER,
    PRIMARY KEY (context_id, tag_id),
    FOREIGN KEY (context_id) REFERENCES contexts(id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
);
```
