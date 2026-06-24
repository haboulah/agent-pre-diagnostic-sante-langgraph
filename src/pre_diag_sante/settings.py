from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "agent-pre-diagnostic-sante-langgraph")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    groq_api_key: str | None = os.getenv("GROQ_API_KEY")
    groq_model: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    temperature: float = float(os.getenv("LLM_TEMPERATURE", "0.1"))
    use_mock_llm: bool = os.getenv("USE_MOCK_LLM", "false").lower() in {"true", "1", "yes", "on"}


def get_settings() -> Settings:
    return Settings()


def is_kill_switch_enabled() -> bool:
    return os.getenv("AGENT_KILL_SWITCH", "false").strip().lower() in {"true", "1", "yes", "on"}
