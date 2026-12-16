import logging
from .config import Settings
from .models import make_llm, make_embeddings
from .memory import ResearchMemory
from .discovery import PaperSearch
from .ingestion import PaperIngestion
from .retrieval import KnowledgeBase
from .chains import ResearchChains
from .tools import build_tools
from .agent import ResearchAgent
import json
from pathlib import Path
from datetime import datetime

def save_result(question, result):
    output_dir = Path("results")
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    output = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        **result
    }

    path = output_dir / f"research_{timestamp}.json"

    with path.open("w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    return path

def build_app(settings=None):
    settings = settings or Settings.from_env()
    llm = make_llm(settings)
    memory = ResearchMemory(settings.history_messages)
    search = PaperSearch(memory, settings.search_limit)
    ingestion = PaperIngestion(settings.data_dir / "papers")
    kb = KnowledgeBase(memory, make_embeddings(settings), settings)
    chains = ResearchChains(llm)
    tools = build_tools(search, ingestion, kb, chains, memory, settings)
    return ResearchAgent(llm, tools, memory, settings), kb, chains

def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    agent, _, _ = build_app()
    print("ResearchIntel | exit to quit")
    while True:
        try:
            question = input("\nResearch question: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() in {"exit", "quit"}: break
        if not question: continue
        try:
            result = agent.ask(question)
            print(result["answer"])
            print("Tools:", " -> ".join(result["tools"]))
            print("Citation ID check (not factual validation):", result["citations"] or "No recognized citations")
            path = save_result(question, result)
            print(f"\nReport saved to: {path}")
        except Exception as exc:
            print(f"Request failed: {type(exc).__name__}: {exc}")
