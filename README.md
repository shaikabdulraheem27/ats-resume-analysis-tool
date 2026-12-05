# ats-resume-analysis-tool
## RAG Pipeline Architecture

```mermaid
flowchart TD
    A[Resume PDF] --> B[Document Loading]
    B --> C[Text Chunking]
    C --> D[Gemini Embeddings]
    D --> E[In-Memory Vector Store]
    E --> F[Relevant Context Retrieval]
    G[Job Description] --> F
    F --> H[LLM Response Generation]
    H --> I[ATS Resume Analysis]
```