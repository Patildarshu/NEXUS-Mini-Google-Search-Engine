"""
Core Search Engine: Inverted Index, TF-IDF, BM25, PageRank
"""

import math
import re
import json
import time
from collections import defaultdict, Counter
import networkx as nx
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from data.seed_data import DOCUMENTS

# ── Stop words ─────────────────────────────────────────────────────────────
STOP_WORDS = {
    "a","an","the","is","it","in","on","at","to","for","of","and","or","but",
    "are","was","were","be","been","being","have","has","had","do","does","did",
    "will","would","could","should","may","might","shall","can","that","this",
    "these","those","with","from","by","as","its","their","they","we","you",
    "he","she","i","me","my","our","your","his","her","them","us","which","who",
    "what","when","where","how","if","than","then","so","also","such","any",
    "all","both","each","more","most","other","some","into","through","during",
    "including","used","known","called","often","many","much","very","well",
    "make","use","using","made","based","often","typically","generally","widely"
}


def tokenize(text: str) -> list[str]:
    """Lowercase, remove punctuation, split, filter stop words."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = [t for t in text.split() if t and t not in STOP_WORDS and len(t) > 2]
    return tokens


def stem(word: str) -> str:
    """Lightweight suffix-stripping stemmer (no external deps)."""
    suffixes = ["ing", "tion", "tions", "ed", "ly", "er", "ers",
                "ness", "ment", "ments", "ize", "ized", "izes",
                "ise", "ised", "ises", "ful", "less", "ary", "ory"]
    for suf in suffixes:
        if word.endswith(suf) and len(word) - len(suf) > 3:
            return word[: -len(suf)]
    return word


class SearchEngine:
    def __init__(self):
        self.documents = {}          # id → doc dict
        self.inverted_index = defaultdict(dict)   # term → {doc_id: tf}
        self.doc_lengths = {}        # doc_id → token count
        self.idf = {}                # term → idf score
        self.pagerank = {}           # doc_id → pagerank score
        self.avg_dl = 0.0
        self.N = 0                   # total docs

        self._build(DOCUMENTS)

    # ── Build ───────────────────────────────────────────────────────────────
    def _build(self, docs):
        t0 = time.time()
        for doc in docs:
            self.documents[doc["id"]] = doc
            tokens = tokenize(doc["content"] + " " + doc["title"])
            stemmed = [stem(t) for t in tokens]
            self.doc_lengths[doc["id"]] = len(stemmed)
            counts = Counter(stemmed)
            for term, count in counts.items():
                self.inverted_index[term][doc["id"]] = count

        self.N = len(self.documents)
        self.avg_dl = sum(self.doc_lengths.values()) / self.N if self.N else 1

        # IDF
        for term, postings in self.inverted_index.items():
            df = len(postings)
            self.idf[term] = math.log((self.N - df + 0.5) / (df + 0.5) + 1)

        # PageRank via NetworkX
        G = nx.DiGraph()
        for doc in docs:
            G.add_node(doc["id"])
            for linked_id in doc.get("links", []):
                G.add_edge(doc["id"], linked_id)
        pr = nx.pagerank(G, alpha=0.85, max_iter=100)
        # normalise 0-1
        max_pr = max(pr.values()) if pr else 1
        self.pagerank = {k: v / max_pr for k, v in pr.items()}

        self.build_time = round(time.time() - t0, 4)
        print(f"[Engine] Indexed {self.N} docs, {len(self.inverted_index)} terms in {self.build_time}s")

    # ── BM25 ────────────────────────────────────────────────────────────────
    def _bm25_score(self, term: str, doc_id: str, k1=1.5, b=0.75) -> float:
        tf = self.inverted_index.get(term, {}).get(doc_id, 0)
        if tf == 0:
            return 0.0
        dl = self.doc_lengths.get(doc_id, 0)
        idf = self.idf.get(term, 0)
        tf_norm = (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / self.avg_dl))
        return idf * tf_norm

    # ── Snippet ─────────────────────────────────────────────────────────────
    def _snippet(self, content: str, query_terms: list[str], length=200) -> str:
        lower = content.lower()
        best_pos = 0
        best_count = 0
        window = 150
        for i in range(0, len(lower) - window, 30):
            chunk = lower[i:i + window]
            count = sum(1 for t in query_terms if t in chunk)
            if count > best_count:
                best_count = count
                best_pos = i
        snippet = content[best_pos: best_pos + length].strip()
        # highlight
        for term in query_terms:
            pattern = re.compile(re.escape(term), re.IGNORECASE)
            snippet = pattern.sub(f"<mark>{term}</mark>", snippet)
        if best_pos > 0:
            snippet = "…" + snippet
        if best_pos + length < len(content):
            snippet += "…"
        return snippet

    # ── Search ──────────────────────────────────────────────────────────────
    def search(self, query: str, top_k=10, mode="hybrid"):
        t0 = time.time()
        tokens = tokenize(query)
        stemmed_q = [stem(t) for t in tokens]
        if not stemmed_q:
            return {"results": [], "query": query, "total": 0, "time_ms": 0}

        # Candidate docs
        candidate_ids = set()
        for term in stemmed_q:
            candidate_ids.update(self.inverted_index.get(term, {}).keys())

        if not candidate_ids:
            return {"results": [], "query": query, "total": 0,
                    "time_ms": round((time.time() - t0) * 1000, 2)}

        scores = {}
        for doc_id in candidate_ids:
            bm25 = sum(self._bm25_score(t, doc_id) for t in stemmed_q)
            pr = self.pagerank.get(doc_id, 0)
            # hybrid: 80% BM25 + 20% PageRank
            scores[doc_id] = 0.8 * bm25 + 0.2 * pr * 10

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]

        results = []
        for doc_id, score in ranked:
            doc = self.documents[doc_id]
            snippet = self._snippet(doc["content"], tokens)
            results.append({
                "id": doc_id,
                "title": doc["title"],
                "url": doc["url"],
                "snippet": snippet,
                "score": round(score, 4),
                "bm25": round(sum(self._bm25_score(t, doc_id) for t in stemmed_q), 4),
                "pagerank": round(self.pagerank.get(doc_id, 0), 4),
                "domain": doc.get("domain", ""),
            })

        elapsed = round((time.time() - t0) * 1000, 2)
        return {
            "results": results,
            "query": query,
            "total": len(candidate_ids),
            "shown": len(results),
            "time_ms": elapsed,
            "terms": stemmed_q,
        }

    # ── Autocomplete ────────────────────────────────────────────────────────
    def autocomplete(self, prefix: str, limit=6) -> list[str]:
        prefix = prefix.lower().strip()
        if not prefix or len(prefix) < 2:
            return []
        matches = [t for t in self.inverted_index if t.startswith(prefix)]
        # sort by doc frequency descending
        matches.sort(key=lambda t: -len(self.inverted_index[t]))
        return matches[:limit]

    # ── Stats ────────────────────────────────────────────────────────────────
    def stats(self):
        return {
            "total_documents": self.N,
            "total_terms": len(self.inverted_index),
            "avg_doc_length": round(self.avg_dl, 1),
            "build_time_s": self.build_time,
            "top_pagerank": sorted(
                [(doc_id, round(score, 4)) for doc_id, score in self.pagerank.items()],
                key=lambda x: -x[1]
            )[:5]
        }
