# 🔍 NEXUS — Mini Google Search Engine

A production-quality search engine built from scratch in Python. Features BM25 + PageRank hybrid ranking, an inverted index, autocomplete, and a stunning dark-mode UI.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the server
```bash
python app.py
```

### 3. Open your browser
```
http://localhost:5000
```

---

## 🏗️ Architecture

```
User Query
    ↓
Flask REST API  (app.py)
    ↓
Query Processor  → tokenize → stop-word remove → stem
    ↓
Inverted Index  → retrieve candidate documents
    ↓
BM25 Scorer     → term frequency weighted by IDF
    ↓
PageRank Scorer → graph-based authority via NetworkX
    ↓
Hybrid Ranker   → 80% BM25 + 20% PageRank
    ↓
Snippet Engine  → find best window, highlight terms
    ↓
JSON Response   → rendered in UI
```

---

## 🧠 Algorithms Implemented

### BM25 (Okapi BM25)
Industry-standard ranking function used by Elasticsearch.
- `k1 = 1.5` — term frequency saturation
- `b = 0.75`  — document length normalization
- Formula: `IDF × (tf × (k1+1)) / (tf + k1×(1 - b + b×dl/avgdl))`

### PageRank
Graph-based authority scoring via NetworkX.
- Damping factor α = 0.85
- Iterates until convergence
- Pages with more inbound links from authoritative sources score higher

### Hybrid Scoring
```
Final Score = 0.8 × BM25 + 0.2 × PageRank × 10
```

### Text Processing Pipeline
1. **Tokenization** — regex split on non-alphanumeric
2. **Lowercasing** — uniform case
3. **Stop word removal** — 60+ common words filtered
4. **Stemming** — suffix-stripping (no external deps)

---

## 📁 Project Structure

```
mini-google/
├── app.py                   # Flask server + API routes
├── requirements.txt
├── README.md
├── backend/
│   └── engine.py            # Core: index, BM25, PageRank, search
├── data/
│   └── seed_data.py         # 20 pre-crawled documents
└── frontend/
    └── templates/
        └── index.html       # Full UI (CSS + JS inline)
```

---

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Search UI |
| `/api/search?q=query&k=10` | GET | Search documents |
| `/api/autocomplete?q=prefix` | GET | Term suggestions |
| `/api/stats` | GET | Index statistics |
| `/api/trending` | GET | Trending queries |

---

## 📊 Corpus

20 pre-indexed documents covering:
- Artificial Intelligence & Machine Learning
- Deep Learning & Neural Networks
- NLP & Transformers
- Search Engines & Information Retrieval
- Python, Data Science, Cloud Computing
- Cybersecurity, Blockchain, Databases

---

ddings = model.encode([doc["content"] for doc in docs])
```

