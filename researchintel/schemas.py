from pydantic import BaseModel, Field

class Paper(BaseModel):
    paper_id: str
    title: str
    abstract: str
    url: str
    year: int

class Finding(BaseModel):
    field: str = Field(description="architecture, dataset, metric, or limitation")
    value: str = Field(description="Reported finding including units and conditions")
    source_id: str
    evidence_quote: str = Field(description="Exact supporting text copied from the evidence")
    requires_verification: bool = Field(default=False, description="True if the finding is ambiguous or uncertain")

class Extraction(BaseModel):
    findings: list[Finding] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
