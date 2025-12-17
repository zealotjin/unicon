# Universal Context MCP

Universal Context is a lightweight, local-first Model Context Protocol (MCP) server that acts as a shared "hippocampus" (long-term memory) for AI agents. It allows different AI tools and sessions to read and write to a single source of truth, solving the problem of context fragmentation.

## Strategic Context

### The Problem (Pain Points)

Amnesia Across Sessions: AI models reset their state every chat. Users must constantly re-explain "I use Tailwind," "My project is in Python," or "I am in GMT+9."

Siloed Intelligence: A "Coding Agent" doesn't know what the "Research Agent" found. Context is trapped in specific chat windows.

Context Window Fatigue: Users waste expensive tokens and time pasting large "State of the Union" text blocks into every prompt.

### Target Users

The Power User: Individuals using local LLMs (Ollama) or Claude Desktop who want their preferences to follow them.

The Agent Builder: Developers orchestrating multi-agent flows where state needs to be passed asynchronously (e.g., Researcher → Context Store → Writer).

### Competitive Differentiation (vs. Google/Enterprise)
The Angle: Google’s "Memory" is for their cloud infrastructure. This is the ".env for Intelligence"—a personal, portable configuration file.

Platform Agnostic: Works with Claude, Cursor, OpenAI, and Gemini.

Local-First: Zero latency, 100% privacy, no cloud setup or billing.

## Configuration

To use the auto-tagging feature, you must set the appropriate API key for `litellm`. You can set these in your shell or create a `.env` file in the project root.

By default, the server uses `gemini/gemini-1.5-flash`, so you need `GEMINI_API_KEY`.

```bash
# Example .env file content
GEMINI_API_KEY=your_key_here
# Optional: Change model
# LLM_MODEL=gpt-4o-mini
# OPENAI_API_KEY=sk-...
```

```bash
export GEMINI_API_KEY=your_key_here
# OR for other providers
export OPENAI_API_KEY=...
export LLM_MODEL=gpt-4o-mini
```

## Setup

### Prerequisites
- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

#### Managing Python Version (Optional)
If you use [pyenv](https://github.com/pyenv/pyenv), you can install and set the correct Python version automatically:

```bash
# Install Python 3.12
pyenv install 3.12

# Set local version (will read from .python-version)
pyenv local 3.12
```

### Installation

1.  Clone the repository.
2.  Set up the environment:

```bash
# Create and activate virtual environment
python3.12 -m venv .venv
source .venv/bin/activate

# Install uv (if not installed)
pip install uv

# Install dependencies
uv pip install -r requirements.txt
```

### Running the Server

#### Option 1: MCP Mode (Stdio)
Used by Claude Desktop, Cursor, and other MCP clients.
```bash
# Ensure venv is activated
source .venv/bin/activate
uv run src/server.py
```

#### Option 2: HTTP API Mode
Run as a FastAPI server.
```bash
source .venv/bin/activate
uv run src/server.py api
# API will be available at http://0.0.0.0:8000
# OpenAPI Docs at http://0.0.0.0:8000/docs
```

## Functional Requirements

### Core Capabilities
The system must act as a persistent memory layer that allows multiple AI agents to read and write context asynchronously.

Create/Update: Agents can save text-based information (snippets, rules, preferences) and associate them with multiple descriptive tags.

Search/Read: Agents can retrieve information by querying for specific tags.

Soft Delete: Information is not immediately erased; it is marked as deleted to allow for recovery or audit trails.

Concurrency: The system must handle simultaneous read/write requests from different agents without data corruption.

### Tool Interfaces (API)
The MCP server will expose three primary tools to the connected LLM. For a detailed schema definition, see the [OpenAPI Specification](docs/openapi.yaml).

#### A. store_context
Goal: Save a new piece of context or update an existing one.

Logic:

Accepts a raw_value (text) and a list of tags.

Creates a new entry in the Context table.

Checks if tags exist; if not, creates them.

Links the Context and Tags in the relationship table.

Parameters: raw_value (string), tags (list of strings).

#### B. retrieve_context
Goal: Fetch relevant context based on the current task.

Logic:

Accepts a list of search_tags.

Queries the database for any Context associated with at least one of those tags.

Filters out any records where deleted_at is not null.

Returns a list of matching context strings.

Parameters: search_tags (list of strings).

#### C. delete_context
Goal: Mark information as obsolete.

Logic:

Accepts a context_id.

Updates the deleted_at timestamp for that record to the current time.

Parameters: context_id (integer).