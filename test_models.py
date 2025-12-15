import os
from litellm import completion
from dotenv import load_dotenv
import sys

load_dotenv()

candidates = [
    "gemini/gemini-1.5-flash-001",
    "gemini/gemini-1.5-flash",
    "gemini/gemini-1.5-pro-001",
    "gemini/gemini-pro"
]

text = "test"

for model in candidates:
    print(f"Testing model: {model}")
    try:
        response = completion(
            model=model,
            messages=[{"role": "user", "content": "hello"}]
        )
        print(f"SUCCESS: {model}")
        break
    except Exception as e:
        print(f"FAILED {model}: {e}")
        print("-" * 20)
