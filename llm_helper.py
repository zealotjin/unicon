import os
import json
import sys
from typing import List
from litellm import completion
import litellm

# Disable telemetry to prevent hanging threads
litellm.telemetry = False

def extract_tags_from_text(text: str) -> List[str]:
    """
    Extract relevant tags from the provided text using an LLM.
    
    Args:
        text: The content to analyze.
        
    Returns:
        A list of extracted tags as strings.
    """
    try:
        # Default to gpt-4o-mini
        model = os.getenv("LLM_MODEL", "gpt-4o-mini")
        
        prompt = f"""
        Extract relevant tags from the following text. 
        Return ONLY a JSON list of strings. Do not include markdown formatting or explanation.
        Example: ["python", "web", "fastapi"]
        
        Text:
        {text}
        """
        
        # Log to stderr (so it doesn't break MCP stdout protocol)
        # sys.stderr.write(f"DEBUG: Calling LLM model={model}\n")
        
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt}]
        )
        
        content = response.choices[0].message.content.strip()
        # sys.stderr.write(f"DEBUG: LLM Response: {content}\n")
        
        # Clean up potential markdown code blocks if the model behaves poorly
        if content.startswith("```"):
            content = content.strip("`")
            if content.startswith("json"):
                content = content[4:]
        
        tags = json.loads(content)
        if isinstance(tags, list):
            return [str(tag).lower() for tag in tags]
        return []
        
    except Exception as e:
        sys.stderr.write(f"Error extracting tags: {e}\n")
        return []
