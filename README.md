# AI Research Paper Assistant: Semantic Search, Vector Search, Literature Discovery, and Research Chatbot

## Overview

This is a small project I built to make academic paper search easier using Python, Streamlit, and the arXiv API.

The main idea of this project is to help users search academic papers, rank them by meaning, retrieve relevant papers using a vector database, and ask follow-up questions about the retrieved papers.

The project now includes keyword-based arXiv search, semantic search using sentence-transformer embeddings, ChromaDB-based vector search, API-free RAG-style answer generation, and a basic research chatbot.

## Why I built this

As a statistics and data science student, I often need to search for research papers while preparing for projects, thesis ideas, or technical discussions. Searching manually can take time, and sometimes the results are not very focused.

I started with a simple arXiv search version first. Then I gradually added semantic search, ChromaDB vector search, API-free RAG answer generation, and a research chatbot.

This project helped me understand how modern AI search systems are built step by step, especially the connection between embeddings, vector databases, retrieval, and question answering.

## Features

- Search research papers from arXiv
- Display paper title, authors, publication date, abstract, and PDF link
- Focus results on AI, machine learning, and statistics-related papers
- Save keyword search results into a CSV file
- Download keyword search results from the app
- Ask natural language research questions
- Semantic search using sentence-transformer embeddings
- Rank papers by similarity score
- Download semantic search results as CSV
- Simple Streamlit interface
- Store paper embeddings in ChromaDB
- Retrieve semantically similar papers using vector database search
- Generate a RAG-style answer from retrieved abstracts.
- Show sources used in the generated answer.
- Ask follow-up questions using a basic research chatbot.
- API-free chatbot and answer generation without paid LLM usage.
- Simple Streamlit interface.

## Version 1: Keyword Search

In Version 1, I built a basic Streamlit app that connects to the arXiv API and retrieves papers based on a research topic.

The app collects paper metadata such as:

- Title
- Authors
- Publication date
- Abstract
- PDF link

## Version 2: Semantic Search

In Version 2, I added semantic search using sentence-transformer embeddings.

Instead of only relying on exact keyword matching, the app converts paper abstracts and the user's semantic question into numerical embeddings. It then calculates cosine similarity between the question embedding and paper abstract embeddings to rank the most relevant papers.

Example semantic question:

```text
Which papers discuss attention mechanisms for long-horizon forecasting?
```
The app returns the most semantically relevant papers along with similarity scores.

## Version 2B: ChromaDB Vector Search

In Version 2B, I added ChromaDB as a local vector database.

In the earlier semantic search version, embeddings were created and compared directly in memory using cosine similarity. With ChromaDB, the paper abstract embeddings are stored in a vector database and retrieved based on similarity to the user's research question.

This makes the project closer to a real RAG-style workflow, where documents are first embedded, stored in a vector database, and then retrieved when the user asks a question.

The app now shows ChromaDB vector search results along with distance scores. In ChromaDB results, a lower distance score means the paper is more relevant to the query.

## Version 3A: API-Free RAG Answer Generation

In Version 3A, I added a RAG-style answer generation section without using a paid API.

The app uses the top papers retrieved from ChromaDB and creates a structured answer from the retrieved abstracts. The answer includes the main papers used, distance scores, authors, and PDF links.

This version follows the basic RAG idea:

```text
Search papers → create embeddings → retrieve relevant papers → generate an answer from retrieved context

## Tech Stack

- Python
- Streamlit
- Pandas
- arXiv API
- Sentence Transformers
- Scikit-learn
- Cosine Similarity
- ChromaDB

## Folder Structure

```text
agentic-ai-research-assistant/
│
├── data/
│   └── arxiv_papers.csv
│
├── src/
│   ├── arxiv_search.py
│   ├── semantic_search.py
│   ├── vector_store.py
│   └── rag_answer.py
|   └── chatbot.py
|
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/teerthg/ai-research-paper-assistant-arxiv-streamlit.git
```

Go to the project folder:

```bash
cd ai-research-paper-assistant-arxiv-streamlit
```

Create a virtual environment:

```bash
python -m venv venv
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

On Windows, this command can also be used:

```bash
.\venv\Scripts\python.exe -m streamlit run app.py
```

## Example Search

Research topic:

```text
transformer time series forecasting
```

Semantic question:

```text
Which papers discuss attention mechanisms for long-horizon forecasting?
```

## Output

For each paper, the app shows:

- Title
- Authors
- Published date
- Abstract
- PDF link
- Similarity score for semantic search results
- ChromaDB distance score for vector search results

The app also generates:

- A RAG-style answer based on retrieved abstracts
- A chatbot response for follow-up questions
- Source information used in the answer

The user can download both keyword search results and semantic search results as CSV files.

## Current Limitations

- The current version mainly focuses on transformer-based time series forecasting.
- The app uses abstracts rather than full paper PDFs.
- The chatbot answers only from the retrieved papers, not from the full internet.
- The current chatbot is API-free, so it is simpler than an LLM-powered chatbot.
- The answer generation is based on retrieved abstracts only.
- Semantic search ranks papers by abstract similarity, but it does not yet generate full answers.
- The app does not yet include citation analysis or paper summarization.
- ChromaDB is currently used as a local vector database and is not yet deployed as a cloud-based persistent service.

## Future Work
- Improve the chatbot with better follow-up handling.
- Add chat history and memory inside the app.
- Add LLM-powered RAG answer generation when API access is available
- Add automatic paper summarization
- Use Semantic Scholar API for citation information
- Add filters for year, author, and paper category
- Build an agentic workflow using LangGraph

## Status

## Status

Version 4A completed.

The app can search arXiv papers, display results, save them as CSV, perform semantic search using sentence-transformer embeddings, retrieve relevant papers using ChromaDB vector search, generate an API-free RAG-style answer from retrieved abstracts, and answer follow-up questions using a basic API-free research chatbot.
