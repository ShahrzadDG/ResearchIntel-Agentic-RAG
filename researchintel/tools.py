
import json
import logging
from langchain_core.tools import Tool
from .retrieval import format_evidence

logger = logging.getLogger(__name__)


def build_tools(search, ingestion, kb, chains, memory, settings):

    def discover(query):
        return json.dumps([p.model_dump() for p in search.search(query)], ensure_ascii=False)

    def ingest(pid):
        pid = pid.strip().strip("\"'")

        if pid in memory.indexes:
            return f"Already indexed: {pid}"

        if pid not in memory.papers:
            return "Unknown ID; search first."

        if len(memory.indexes) >= settings.max_papers:
            return "Session paper limit reached."

        chunks = ingestion.load(memory.papers[pid])
        kb.add(pid, chunks)

        return f"Indexed {pid}: {len(chunks)} chunks."

    def retrieve(arg):
        pid, sep, query = arg.partition("|")

        docs = (kb.retrieve(query.strip(), pid.strip()) if sep else kb.retrieve(arg))

        return format_evidence(docs) or "No indexed evidence."

    def extract(pid):
        pid = pid.strip().strip("\"'")
        docs = {}

        for query in (
            "neural network architecture model methodology",
            "training dataset sample size",
            "evaluation metrics results",
            "limitations discussion"
        ):
            for d in kb.retrieve(query, pid):
                docs[d.metadata["source_id"]] = d

        result = chains.extract(list(docs.values()))

        return result.model_dump_json()

    def safe(fn):
        def run(arg):
            logger.info("Tool: %s", fn.__name__)

            try:
                return fn(arg)

            except Exception as exc:
                logger.exception("Tool %s failed", fn.__name__)

                return (f"Tool failed: {type(exc).__name__}: {exc}. " "Check input or report limitation.")

        return run

    return [Tool(name=name, func=safe(fn), description=desc) for name, fn, desc in [
            ("search_arxiv", discover, "Search arXiv using a structured Boolean query. " "Use ti:, abs:, all:, AND, OR and quoted phrases " "to target relevant scientific publications. " "Returns candidate IDs, titles and abstracts."),
            ("ingest_paper", ingest, "Download and index one paper; " "input exact ID from search."),
            ("retrieve_evidence", retrieve, "Retrieve passages; input question " "or exact paper ID | question."),
            ("extract_information", extract, "Extract structured architecture, dataset, " "metrics and limitations; " "input exact indexed paper ID.")
        ]
    ]
