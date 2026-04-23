# Hybrid Full-Text + Semantic Search with PostgreSQL

## 🚀 Overview

This project combines **PostgreSQL full-text search (tsvector)** with **pgvector semantic search** to build a powerful hybrid retrieval system. It uses **Reciprocal Rank Fusion (RRF)** to merge results from both methods.

---

## 🧠 Features

* Full-text search using PostgreSQL
* Semantic search using embeddings (pgvector)
* Hybrid ranking with Reciprocal Rank Fusion (RRF)
* Configurable weighting (alpha blending)
* High-performance indexing (GIN + IVFFlat)

---

## 🏗️ Tech Stack

* Python
* PostgreSQL
* pgvector
* OpenAI Embeddings

---

## 📂 Project Structure

hybrid-search-postgres/
│── main.py
│── db.sql
│── requirements.txt
│── README.md

---

## ⚙️ Setup Instructions

### 1. Clone Repository

git clone https://github.com/summykumari567/hybrid-search-postgres.git
cd hybrid-search-postgres

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Setup PostgreSQL

* Install PostgreSQL
* Install pgvector extension

Run:
psql -U postgres -d testdb -f db.sql

### 4. Set OpenAI API Key

export OPENAI_API_KEY=your_api_key   (Linux/Mac)
setx OPENAI_API_KEY "your_api_key"   (Windows)

### 5. Run Application

python main.py

---

## 💬 Example

**Query**
AI applications

**Output**
Top ranked documents based on hybrid search

---

## 🔥 How It Works

1. Convert query into embedding
2. Perform semantic search (vector similarity)
3. Perform lexical search (keyword matching)
4. Combine results using RRF
5. Return top-ranked results

---

## 💡 Real Use Case

**RAG Systems (Retrieval-Augmented Generation)**

* Improves search accuracy
* Handles both keyword + meaning
* Used in chatbots, search engines, AI assistants

---

## 📌 Future Improvements

* Add FastAPI API
* Add UI for search
* Optimize indexing
* Deploy on cloud

---

## 👨‍💻 Author

Summy Kumari
