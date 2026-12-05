
# ATS Resume Analyzer Using RAG

## 🚀 Live Demo

[Try the ATS Resume Analyzer](https://ats-resume-analysis-tool-static.onrender.com)

## 📌 Project Overview

The ATS Resume Analyzer is an AI-powered application that analyzes resumes against job descriptions using Retrieval-Augmented Generation (RAG).

The primary objective of this project is to gain hands-on experience in building, integrating, and deploying a RAG pipeline in a real-world application.

I chose resume analysis as a practical use case to understand how document processing, embeddings, vector storage, information retrieval, and LLMs work together to generate context-aware responses.

## 🧠 RAG Pipeline Architecture

The project implements the following stages:

1. **Document Loading** — Extract text from the uploaded PDF resume.
2. **Text Chunking** — Split the resume into smaller, meaningful chunks.
3. **Embeddings** — Convert text chunks into numerical vector representations using Google Gemini Embeddings.
4. **Vector Storage** — Store embeddings in an in-memory vector store.
5. **Retrieval** — Retrieve relevant resume information based on the job description.
6. **Augmented Generation** — Provide retrieved context to the LLM for resume analysis.
7. **Response Generation** — Display the generated analysis through the frontend.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| LangChain | RAG pipeline implementation |
| Google Gemini | Embeddings and AI generation |
| In-Memory Vector Store | Vector storage and retrieval |
| HTML, CSS, JavaScript | Frontend development |
| Render | Cloud deployment |
| Git & GitHub | Version control |

## 🎯 Key Learnings

- Understanding the end-to-end RAG architecture.
- Working with document loaders and text splitters.
- Understanding embeddings and semantic search.
- Implementing vector storage and retrieval.
- Integrating LLMs with retrieved context.
- Connecting frontend and backend using REST APIs.
- Deploying a full-stack AI application.
- Debugging API, CORS, and cloud deployment issues.

## 💡 Project Motivation

Rather than learning RAG only through theoretical concepts, I wanted to implement it in a practical application.

I selected ATS resume analysis because it provides a meaningful use case for document retrieval, semantic matching, and context-aware generation.

This project is a learning-focused implementation of RAG, not a production-grade ATS system.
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