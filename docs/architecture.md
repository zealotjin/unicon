# System Architecture

## Component Diagram
```mermaid
graph TD
    subgraph Clients
        MCP_Client["MCP Client (Claude/Cursor)"]
        HTTP_Client["HTTP Client (Web/API)"]
    end

    subgraph Server_Layer["Server Layer (server.py)"]
        FastMCP["FastMCP Interface"]
        FastAPI["FastAPI Interface"]
    end

    subgraph Service_Layer["Service Layer (service.py)"]
        ContextService["ContextService"]
    end

    subgraph Data_Access["Data Access"]
        DB_Manager["database.py: DatabaseManager"]
        LLM_Helper["llm_helper.py: Tag Extractor"]
    end

    subgraph Storage_External
        SQLite[("SQLite DB")]
        LLM_Provider("External LLM API")
    end

    %% Connections
    MCP_Client -->|Stdio| FastMCP
    HTTP_Client -->|HTTP/REST| FastAPI
    
    FastMCP -->|Calls| ContextService
    FastAPI -->|Calls| ContextService
    
    ContextService -->|CRUD| DB_Manager
    ContextService -->|Enrich| LLM_Helper
    
    DB_Manager -->|SQL| SQLite
    LLM_Helper -->|API Call| LLM_Provider
```

## Module Dependencies
- **server.py**: Entry point. Dual-mode (MCP stdio & HTTP). Adapts requests to Service.
- **service.py**: Pure business logic. Orchestrates DB and LLM.
- **database.py**: Low-level SQLite context management.
- **llm_helper.py**: Abstraction for LLM calls (LiteLLM).
