# utils/file_handler.py – Content Intelligence Studio
from __future__ import annotations

import json
import os
from pathlib import Path

_HISTORY_FILE = Path("analysis_history.json")
_MAX_ENTRIES = 50


def load_history() -> list[dict]:
    """Load analysis history from local JSON file."""
    if not _HISTORY_FILE.exists():
        return []
    try:
        with open(_HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_to_history(entry: dict) -> list[dict]:
    """
    Append a new entry to history and persist to disk.
    Returns the updated history list.
    """
    history = load_history()
    history.append(entry)
    # Keep only the latest N entries
    history = history[-_MAX_ENTRIES:]
    try:
        with open(_HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except OSError:
        pass  # If we can't write, just return in-memory history
    return history


def clear_history() -> None:
    """Delete the history file."""
    try:
        _HISTORY_FILE.unlink(missing_ok=True)
    except OSError:
        pass
