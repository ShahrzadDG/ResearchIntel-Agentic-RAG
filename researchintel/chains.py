from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from .schemas import Extraction
from .prompts import EXTRACTION, QA
from .retrieval import format_evidence

class ResearchChains:
    def __init__(self, llm):
        parser = JsonOutputParser(pydantic_object=Extraction)
        self.extraction = EXTRACTION.partial(format_instructions=parser.get_format_instructions()) | llm | parser
        self.qa = QA | llm | StrOutputParser()
        self.baseline = llm | StrOutputParser()

    def extract(self, docs):
        result = Extraction.model_validate(self.extraction.invoke({"context": format_evidence(docs)}))
        allowed = {d.metadata["source_id"] for d in docs}
        if any(f.source_id not in allowed for f in result.findings):
            raise ValueError("Extraction contains unknown source IDs")

        source_texts = {d.metadata["source_id"]: d.page_content for d in docs}
        for finding in result.findings:
            source = source_texts[finding.source_id]
            quote = " ".join(finding.evidence_quote.split())
            source = " ".join(source.split())
            if not quote or quote not in source:
                finding.requires_verification = True
        return result
