from llm_helper import extract_tags_from_text
from dotenv import load_dotenv
import sys

load_dotenv()

text = "I am building an AI agent using Python and MCP."
print(f"Testing with: {text}")

tags = extract_tags_from_text(text)
print(f"Result tags: {tags}")
