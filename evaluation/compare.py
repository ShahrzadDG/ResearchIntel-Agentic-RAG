"""Small live comparison; manual scoring of factual correctness is required."""
import json
from time import perf_counter
from pathlib import Path
from researchintel.app import build_app
from researchintel.retrieval import format_evidence

def timed(fn):
    start = perf_counter()
    result = fn()
    return {"result": result, "seconds": round(perf_counter()-start, 3)}

def main():
    agent, kb, chains = build_app()
    seed = agent.ask("Find and index two arXiv papers on deep learning for photonic inverse design. Cite their methods.")
    if not agent.memory.indexes:
        raise RuntimeError("No papers indexed; inspect agent setup.")
    question = "Compare the model architectures and limitations of the indexed papers."
    rows = {"seed": seed, "paper_ids": list(agent.memory.indexes), "question": question}
    rows["llm_only"] = timed(lambda: chains.baseline.invoke(question))
    rows["rag"] = timed(lambda: chains.qa.invoke({"question": question, "context": format_evidence(kb.retrieve(question))}))
    rows["agentic_rag"] = timed(lambda: agent.ask(question))
    path = Path("results/comparison.json"); path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(rows, indent=2, ensure_ascii=False))
    print(path)

if __name__ == "__main__": main()
