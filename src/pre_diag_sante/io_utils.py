from __future__ import annotations

from pathlib import Path

from .settings import PROJECT_ROOT


def read_text(relative_path: str) -> str:
    path = PROJECT_ROOT / relative_path
    return path.read_text(encoding="utf-8")


def load_prompt(name: str) -> str:
    return read_text(f"prompts/{name}")


def load_knowledge_base() -> str:
    return read_text("config/knowledge_base.md")
