# Enterprise Agentic RAG Platform

An enterprise-grade Agentic Retrieval-Augmented Generation (RAG) platform built with FastAPI, LangGraph, PostgreSQL, and Mistral AI. The system enables intelligent document understanding, multi-document question answering, citation generation, conversation memory, and hybrid retrieval strategies.

## Features

### Authentication

* JWT-based user authentication
* User registration and login
* Protected API endpoints

### Document Processing

* PDF document upload
* Automatic document chunking
* Metadata management
* Document statistics dashboard

### Agentic RAG

* LangGraph-based agent workflow
* Hybrid retrieval architecture
* BM25 lexical search
* HyDE query expansion
* Reranking pipeline
* Context-aware answer generation

### Knowledge Retrieval

* Multi-document question answering
* Citation generation
* Source grounding
* Context retrieval optimization

### Conversation Management

* Persistent chat history
* User-specific memory
* PostgreSQL storage
* Session tracking

## Tech Stack

### Backend

* FastAPI
* LangGraph
* SQLAlchemy
* PostgreSQL
* JWT Authentication
* Mistral AI

### Retrieval Pipeline

* BM25 Search
* HyDE Retrieval
* Reranking
* Citation Engine

### Frontend (In Progress)

* Next.js
* React
* Tailwind CSS

### DevOps (Planned)

* Docker
* Docker Compose
* Cloud Deployment

## Project Structure

```text
Enterprise-RAG/
│
├── backend/
│   ├── Api/
│   ├── Graph/
│   ├── Models/
│   ├── Services/
│   ├── main.py
│
├── frontend/
│
├── README.md
└── .gitignore
```

## API Modules

* Authentication
* Chat
* Upload
* Multi-Document QA
* Summarization
* Document Management
* History Management
* Image Understanding

## Current Status

Version: 1.0

Completed:

* Backend Architecture
* Authentication System
* Agentic RAG Workflow
* Hybrid Retrieval
* PostgreSQL Integration
* Citation Generation
* Document Management
* Chat History

In Progress:

* Next.js Frontend
* Dockerization
* Production Deployment

## Future Enhancements

* Streaming Responses
* Vector Database Integration
* Evaluation Framework
* Monitoring Dashboard
* User Analytics
* Multi-User Workspaces

## Author

Raushan Sinha

B.Tech Graduate | AI & Backend Engineering Enthusiast

Focused on building production-ready AI systems using FastAPI, LangGraph, Retrieval-Augmented Generation (RAG), and modern cloud-native technologies.
