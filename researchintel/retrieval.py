from langchain_community.vectorstores import FAISS

class KnowledgeBase:
    def __init__(self, memory, embeddings, settings):
        self.memory, self.embeddings, self.settings = memory, embeddings, settings

    def add(self, pid, chunks):
        self.memory.indexes[pid] = FAISS.from_documents(chunks, self.embeddings)

    def retrieve(self, query, paper_id=None):
        ids = [paper_id] if paper_id else list(self.memory.indexes)
        docs = []
        for pid in ids:
            if pid not in self.memory.indexes:
                raise ValueError(f"Paper not indexed: {pid}")
            retriever = self.memory.indexes[pid].as_retriever(search_kwargs={"k": self.settings.top_k})
            docs.extend(retriever.invoke(query))
        for doc in docs:
            self.memory.evidence[doc.metadata["source_id"]] = doc
        return docs

def format_evidence(docs):
    return "\n\n".join(f"[{d.metadata['source_id']}] {d.metadata['title']}\n{d.page_content}" for d in docs)
