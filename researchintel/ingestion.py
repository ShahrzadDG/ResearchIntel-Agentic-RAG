import re
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

class PaperIngestion:
    def __init__(self, folder):
        self.folder = folder
        self.folder.mkdir(parents=True, exist_ok=True)
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)

    def load(self, paper):
        pid = paper.get_short_id()
        filename = re.sub(r"[^a-zA-Z0-9._-]", "_", pid) + ".pdf"
        path = self.folder / filename
        if not path.exists():
            temporary = self.folder / (filename + ".part")
            paper.download_pdf(dirpath=str(self.folder), filename=temporary.name)
            temporary.replace(path)
        pages = PyPDFLoader(str(path),extraction_mode="layout").load()
        chunks = self.splitter.split_documents([p for p in pages if p.page_content.strip()])
        if not chunks:
            raise ValueError("No extractable PDF text")
        for i, d in enumerate(chunks):
            d.metadata.update(paper_id=pid, title=paper.title, url=paper.entry_id,
                              source_id=f"{pid}:p{d.metadata['page']+1}:c{i}")
        return chunks
