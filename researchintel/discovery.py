import arxiv
from .schemas import Paper
import logging

logger = logging.getLogger(__name__)


class PaperSearch:
    def __init__(self, memory, limit=5):
        self.memory = memory
        self.limit = limit
        self.client = arxiv.Client(page_size=10, delay_seconds=3, num_retries=2)

    def search(self, query):

        query = " ".join(query.strip().split())
        logger.info("arXiv search query: %s", query)
        results = []
        search_request = arxiv.Search(query=query, max_results=self.limit, sort_by=arxiv.SortCriterion.Relevance)

        for p in self.client.results(search_request):
            pid = p.get_short_id()
            self.memory.papers[pid] = p
            results.append(Paper(paper_id=pid, title=p.title, abstract=p.summary, url=p.entry_id, year=p.published.year))

        logger.info("Retrieved %d candidate papers", len(results))

        return results