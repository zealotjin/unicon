import asyncio
import sys
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Load environment variables
load_dotenv()

async def run_client():
    server_params = StdioServerParameters(
        command=sys.executable, # Use the same python interpreter (venv)
        args=["server.py"],
        env=None # Inherit env
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # List tools
            tools = await session.list_tools()
            print(f"Connected to server. Available tools: {[t.name for t in tools.tools]}")
            
            # 1. Store Context with implicit tags
            print("\n1. Storing context with auto-tagging...")
            # We provide a text that should generate tags like 'python', 'ai'
            text = "I am building an AI agent using Python and MCP."
            
            try:
                result = await session.call_tool(
                    "store_context",
                    arguments={
                        "raw_value": text,
                        "tags": ["manual-tag"],
                        "origin": "client-test"
                    }
                )
                print(f"Store Result: {result.content}")
            except Exception as e:
                print(f"Store Failed: {e}")
                return

            # 2. Retrieve to verify tags were generated
            print("\n2. Retrieving by inferred tag 'python'...")
            try:
                result = await session.call_tool(
                    "retrieve_context",
                    arguments={
                        "search_tags": ["python"]
                    }
                )
                content = result.content
                print(f"Retrieve Result: {content}")
                
                found = False
                for item in content:
                    if hasattr(item, 'text') and text in item.text:
                        found = True
                    elif isinstance(item, str) and text in item:
                         found = True
                        
                if found:
                    print("SUCCESS: Context found via inferred tag!")
                else:
                    print("WARNING: Context not found via inferred tag. LLM tag extraction might have failed or tag mismatch.")
                    
            except Exception as e:
                print(f"Retrieve Failed: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(run_client())
    except KeyboardInterrupt:
        pass
