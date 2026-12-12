"""Adapter helpers for the existing persistent memory capability."""
from typing import Any, Callable

def save_non_secret(save_tool: Callable[..., Any], memory_type: str, key: str, content: str, tags: list[str] | None = None) -> Any:
    if any(token in (key + content).casefold() for token in ("api_key=", "password=", "token=")):
        raise ValueError("Potential secret detected; memory save refused")
    return save_tool(memory_type=memory_type, key=key, content=content, tags=tags or [])

def recall(recall_tool: Callable[..., Any], query: str, memory_type: str | None = None, limit: int = 20) -> Any:
    return recall_tool(query=query, memory_type=memory_type, limit=limit)
