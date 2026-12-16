import os
from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv

@dataclass(frozen=True)
class Settings:
    model: str = "gpt-4.1-mini"
    data_dir: Path = Path("data")
    max_papers: int = 3
    search_limit: int = 5
    top_k: int = 3
    max_iterations: int = 8
    history_messages: int = 10

    @classmethod
    def from_env(cls):
        load_dotenv()
        return cls(model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
