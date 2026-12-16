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

