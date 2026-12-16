ResearchIntel — Agentic RAG for Scientific Literature Analysis

Python | LangChain | ReAct | OpenAI | FAISS | Pydantic | Agentic AI

Project status: Functional prototype — Under active development

--------------------------------------------------------------------------

ResearchIntel is an independent AI engineering project designed to automate scientific literature discovery, evidence extraction, and comparative analysis using Agentic Retrieval-Augmented Generation (Agentic RAG).

The system combines LLM-based reasoning, dynamic tool orchestration, semantic search, structured information extraction, and conversation memory to transform natural-language research questions into structured, source-traceable scientific reports.

Unlike conventional RAG systems that retrieve information from a predefined knowledge base, ResearchIntel enables an LLM agent to dynamically discover relevant publications, ingest documents, build a knowledge base, retrieve evidence, and extract scientific findings based on the user's research question.

The core pipeline is implemented. Current development focuses on improving agent reliability and establishing a systematic evaluation framework.

The system follows a modular Agentic RAG architecture consisting of the following components:

| Component | Implementation |
| --- | --- |
| Agent orchestration | LangChain ReAct Agent and AgentExecutor |
| Large language model | OpenAI GPT-4.1-mini |
| Publication discovery | arXiv API |
| Document ingestion | PyPDFLoader |
| Text processing | RecursiveCharacterTextSplitter |
| Embedding model | OpenAI text-embedding-3-small |
| Vector database | FAISS |
| Semantic retrieval | Paper-specific vector indexes |
| Structured extraction | LCEL, JSON Output Parser |
| Schema validation | Pydantic |
| Session memory | InMemoryChatMessageHistory |
| Evidence traceability | Paper, page, and chunk-level source IDs |
| Output persistence | JSON |


1. Receive a natural-language research question.

2. Dynamically select relevant research tools through the ReAct agent.

3. Discover relevant scientific publications using the arXiv API.

4. Download and process selected PDF documents.

5. Split documents into overlapping text chunks.

6. Generate embeddings and construct FAISS vector indexes.

7. Retrieve relevant evidence through semantic similarity search.

8. Extract structured scientific findings using LLM chains.

9. Validate extracted information and source identifiers.

10. Generate a comparative report with citations and verification flags.

11. Save the report, structured extractions, and tool execution history as JSON.


The system uses a ReAct-based agent to dynamically select and execute tools according to the research question and available information.

The agent has access to four research tools:

| Tool | Functionality |
| --- | --- |
| `search_arxiv` | Discover relevant scientific publications |
| `ingest_paper` | Download, process, and index selected papers |
| `retrieve_evidence` | Retrieve relevant document passages |
| `extract_information` | Extract structured scientific findings |

The agent can perform multi-step research workflows rather than relying exclusively on a fixed retrieval-generation sequence.

The document processing pipeline includes:

- Automated PDF downloading and local caching.

- Recursive text chunking with a chunk size of 900 characters and an overlap of 150 characters.

- Dense vector representation using OpenAI embeddings.

- Independent FAISS indexes for individual publications.

- Semantic retrieval across individual or multiple indexed publications.

- Metadata preservation for source traceability.

Dedicated LLM chains are implemented using LangChain Expression Language (LCEL), prompt templates, JSON output parsing, and Pydantic validation.

The extraction pipeline targets:

- Model architectures and methodologies.

- Training datasets and sample sizes.

- Evaluation metrics and reported results.

- Scientific limitations.

- Missing or insufficiently supported information.

Extracted findings include the reported value, source identifier, supporting evidence quote, and verification status.

To improve transparency, each document chunk is associated with a unique source identifier containing the publication ID, page number, and chunk index.

The system implements:

- Source-ID existence checks.

- Pydantic-based output schema validation.

- Supporting quotation checks against retrieved document text.

- Verification flags for potentially unsupported or ambiguous findings.

- Explicit reporting of missing evidence.

These mechanisms improve traceability but do not yet constitute complete factual or semantic verification.

The system maintains session-level memory containing:

- Recent conversation history.

- Discovered scientific publications.

- Indexed documents.

- Previously retrieved evidence.

This enables follow-up questions and incremental literature analysis without rebuilding the entire knowledge base for every interaction.

Research outputs are saved as JSON files containing:

- Research question and timestamp.

- Generated comparative report.

- Citation-ID validation results.

- Executed research tools.

- Structured scientific findings.

- Evidence verification flags.

These outputs provide a foundation for downstream analysis, debugging, and evaluation.

An initial evaluation pipeline has been implemented to compare three LLM-based architectures:

| Approach | Description |
| --- | --- |
| Standalone LLM | Direct LLM generation without document retrieval |
| Conventional RAG | Semantic retrieval followed by evidence-based generation |
| Agentic RAG | Dynamic tool orchestration, retrieval, and structured extraction |


The primary focus of ongoing development is establishing a systematic, reproducible evaluation framework for LLM and Agentic RAG systems.

The planned evaluation framework will assess the following dimensions:
| Evaluation dimension | Planned metrics |
| --- | --- |
| Retrieval quality | Precision@K, Recall@K, MRR, nDCG |
| Factual correctness | Claim-level accuracy against reference evidence |
| Faithfulness | Proportion of generated claims supported by retrieved context |
| Citation quality | Citation precision, citation completeness, source validity |
| Extraction quality | Field-level precision, recall, and F1-score |
| Task completion | Successful completion of requested research tasks |
| Tool orchestration | Tool selection accuracy, redundant calls, execution failures |
| Output reliability | Schema validation rate and consistency across repeated runs |
| Computational efficiency | End-to-end latency, token consumption, API cost |

Planned evaluation methodology:

- Construct a benchmark dataset of research questions with manually validated reference answers and supporting evidence.

- Compare standalone LLM, conventional RAG, and Agentic RAG under controlled experimental conditions.

- Evaluate both fixed-corpus retrieval and dynamic publication discovery.

- Separate retrieval, generation, extraction, and agent-level evaluation.

- Evaluate performance across different task complexities.

- Conduct repeated experiments to quantify output variability.

- Analyze failure cases and identify sources of errors.

- Investigate automated evaluation using LLM-as-a-judge alongside human-validated references.

- Explore MLflow integration for experiment tracking and evaluation reporting.


Repository Structure
ResearchIntel/
├── researchintel/
│   ├── agent.py
│   ├── app.py
│   ├── chains.py
│   ├── citations.py
│   ├── config.py
│   ├── discovery.py
│   ├── ingestion.py
│   ├── memory.py
│   ├── models.py
│   ├── prompts.py
│   ├── retrieval.py
│   ├── schemas.py
│   └── tools.py
├── evaluation/
│   └── compare.py
├── tests/
│   ├── test_citations.py
│   └── test_memory.py
├── scripts/
│   └── test_api.py
├── data/
├── results/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md


Installation and Usage

Python 3.12 is recommended as a starting environment.

Clone the repository and create a virtual environment:

git clone https://github.com/ShahrzadDG/ResearchIntel-Agentic-RAG.git
cd ResearchIntel-Agentic-RAG
python -m venv .venv

Activate the virtual environment on macOS/Linux:

source .venv/bin/activate

Or on Windows PowerShell:

.venv\Scripts\Activate.ps1

Install dependencies:

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

Create a local .env file based on .env.example and configure:

OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4.1-mini

Test the API connection:

python -m scripts.test_api

Launch the application:

python -m researchintel

Run the preliminary comparison:

python -m evaluation.compare

Run the unit tests:

python -m unittest discover -s tests

An OpenAI API key and API billing are required. 



Example Research Questions

- Find two arXiv papers on deep learning for photonic inverse design and compare their methodologies.

- Extract the model architecture, training dataset size, and evaluation metrics of the first publication.

- Compare the limitations of the indexed publications.

- Discover another relevant publication and compare it with previously indexed papers.

- Identify which scientific findings lack sufficient supporting evidence.

Current Limitations:

- Publication discovery is currently limited to arXiv.

- PDF text extraction may not fully capture tables, equations, figures, or complex layouts.

- Citation-ID validation does not guarantee factual correctness or semantic support.

- Agent execution may produce incomplete comparisons or reach iteration limits.

- Conversation memory and vector indexes are currently session-based.

- The evaluation dataset and controlled benchmarking framework are still under development.

- The application uses cloud-based LLM and embedding services.

- The system is a research prototype, not a production-ready application or systematic literature review tool.

