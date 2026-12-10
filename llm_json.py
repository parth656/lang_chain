"""Small helpers for reading JSON out of a Gemini reply.

Gemini via langchain can return `.content` as a plain string or as a list of
content blocks, and models often wrap JSON in ```json fences even when told
not to. These helpers handle both so the graph does not crash on a valid answer.
"""
import json
import re


def text_of(content):
    """Return the text of a langchain message `.content` (str or list of blocks)."""
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if isinstance(block, str):
            parts.append(block)
        elif isinstance(block, dict) and block.get("type", "text") == "text":
            parts.append(block.get("text", ""))
    return "".join(parts)


def parse_json_reply(content):
    """Parse a JSON object from a model reply, tolerating ``` fences."""
    text = text_of(content).strip()
    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, flags=re.DOTALL)
    if fenced:
        text = fenced.group(1)
    return json.loads(text)
