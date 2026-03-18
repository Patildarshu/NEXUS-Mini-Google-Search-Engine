"""
Mini Google Search Engine - Core Search Engine
Implements: BM25 ranking, TF-IDF, PageRank, Inverted Index, Semantic Search
"""

import math
import re
import json
import time
import hashlib
from collections import defaultdict, Counter
from typing import List, Dict, Tuple, Optional
import heapq


# ─── Stop Words ───────────────────────────────────────────────────────────────
STOP_WORDS = {
    "a", "an", "the", "is", "it", "in", "on", "at", "to", "for",
    "of", "and", "or", "but", "not", "with", "this", "that", "are",
    "was", "were", "be", "been", "being", "have", "has", "had", "do",
    "does", "did", "will", "would", "could", "should", "may", "might",
    "from", "by", "as", "into", "through", "during", "before", "after",
    "above", "below", "up", "down", "out", "off", "over", "under",
    "then", "than", "so", "if", "about", "against", "between", "each",
    "its", "their", "our", "your", "my", "we", "they", "he", "she"
}

# ─── Trie for Autocomplete ────────────────────────────────────────────────────
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str, frequency: int = 1):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.frequency += frequency

    def search_prefix(self, prefix: str, limit: int = 8) -> List[Tuple[str, int]]:
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]
        results = []
        self._dfs(node, prefix.lower(), results)
        results.sort(key=lambda x: -x[1])
        return results[:limit]

    def _dfs(self, node: TrieNode, prefix: str, results: list):
        if node.is_end:
            results.append((prefix, node.frequency))
        for char, child in node.children.items():
            self._dfs(child, prefix + char, results)


# ─── Text Processor ───────────────────────────────────────────────────────────
class TextProcessor:
    SUFFIX_RULES = [
        ("ational", "ate"), ("tional", "tion"), ("enci", "ence"),
        ("anci", "ance"), ("izer", "ize"), ("ising", "ise"),
        ("izing", "ize"), ("ational", "al"), ("fulness", "ful"),
        ("ousness", "ous"), ("iveness", "ive"), ("ation", "ate"),
        ("ator", "ate"), ("alism", "al"), ("ness", ""), ("ment", ""),
        ("ful", ""), ("ous", ""), ("ive", ""), ("ing", ""),
        ("ies", "i"), ("ed", ""), ("er", ""), ("ly", ""), ("es", ""),
        ("s", ""),
    ]

    def tokenize(self, text: str) -> List[str]:
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        return [t for t in text.split() if len(t) > 1]

    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        return [t for t in tokens if t not in STOP_WORDS]

    def stem(self, word: str) -> str:
        if len(word) <= 3:
            return word
        for suffix, replacement in self.SUFFIX_RULES:
            if word.endswith(suffix) and len(word) - len(suffix) >= 2:
                return word[:-len(suffix)] + replacement
        return word

    def process(self, text: str, stem: bool = True) -> List[str]:
        tokens = self.tokenize(text)
        tokens = self.remove_stopwords(tokens)
        if stem:
            tokens = [self.stem(t) for t in tokens]
        return tokens

    def process_query(self, query: str) -> List[str]:
        tokens = self.tokenize(query)
        tokens = self.remove_stopwords(tokens)
        return [self.stem(t) for t in tokens]


# ─── Inverted Index ───────────────────────────────────────────────────────────
class InvertedIndex:
    def __init__(self):
        self.index: Dict[str, Dict[int, List[int]]] = defaultdict(dict)
        # term -> {doc_id -> [positions]}
        self.doc_lengths: Dict[int, int] = {}
        self.doc_count = 0

    def add_document(self, doc_id: int, tokens: List[str]):
        term_positions = defaultdict(list)
        for pos, token in enumerate(tokens):
            term_positions[token].append(pos)
        for term, positions in term_positions.items():
            self.index[term][doc_id] = positions
        self.doc_lengths[doc_id] = len(tokens)
        self.doc_count += 1

    def get_postings(self, term: str) -> Dict[int, List[int]]:
        return self.index.get(term, {})

    def document_frequency(self, term: str) -> int:
        return len(self.index.get(term, {}))

    def term_frequency(self, term: str, doc_id: int) -> int:
        postings = self.index.get(term, {})
        return len(postings.get(doc_id, []))


# ─── BM25 Ranker ──────────────────────────────────────────────────────────────
class BM25Ranker:
    """Industry-standard ranking algorithm used by Elasticsearch"""

    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b

    def score(self, query_terms: List[str], doc_id: int,
              index: InvertedIndex) -> float:
        if index.doc_count == 0:
            return 0.0

        avg_dl = sum(index.doc_lengths.values()) / index.doc_count
        dl = index.doc_lengths.get(doc_id, 0)
        score = 0.0

        for term in query_terms:
            tf = index.term_frequency(term, doc_id)
            df = index.document_frequency(term)
            if df == 0 or tf == 0:
                continue
            idf = math.log((index.doc_count - df + 0.5) / (df + 0.5) + 1)
            tf_norm = (tf * (self.k1 + 1)) / (
                tf + self.k1 * (1 - self.b + self.b * dl / avg_dl)
            )
            score += idf * tf_norm

        return score

    def rank(self, query_terms: List[str], candidate_docs: List[int],
             index: InvertedIndex) -> List[Tuple[int, float]]:
        scores = [(doc_id, self.score(query_terms, doc_id, index))
                  for doc_id in candidate_docs]
        return sorted(scores, key=lambda x: -x[1])


# ─── PageRank ─────────────────────────────────────────────────────────────────
class PageRankEngine:
    def __init__(self, damping: float = 0.85, iterations: int = 50):
        self.damping = damping
        self.iterations = iterations
        self.scores: Dict[int, float] = {}

    def compute(self, links: Dict[int, List[int]], num_docs: int) -> Dict[int, float]:
        if num_docs == 0:
            return {}
        scores = {i: 1.0 / num_docs for i in range(num_docs)}
        inbound = defaultdict(list)
        for src, targets in links.items():
            for tgt in targets:
                inbound[tgt].append(src)

        for _ in range(self.iterations):
            new_scores = {}
            for doc_id in range(num_docs):
                rank_sum = sum(
                    scores.get(src, 0) / max(len(links.get(src, [1])), 1)
                    for src in inbound.get(doc_id, [])
                )
                new_scores[doc_id] = (1 - self.damping) / num_docs + self.damping * rank_sum
            scores = new_scores

        self.scores = scores
        return scores

    def get_score(self, doc_id: int) -> float:
        return self.scores.get(doc_id, 0.0)


# ─── Spell Corrector ──────────────────────────────────────────────────────────
class SpellCorrector:
    def __init__(self):
        self.vocabulary: Counter = Counter()

    def train(self, words: List[str]):
        self.vocabulary.update(words)

    def edits1(self, word: str):
        letters = 'abcdefghijklmnopqrstuvwxyz'
        splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
        deletes = [L + R[1:] for L, R in splits if R]
        transposes = [L + R[1] + R[0] + R[2:] for L, R in splits if len(R) > 1]
        replaces = [L + c + R[1:] for L, R in splits if R for c in letters]
        inserts = [L + c + R for L, R in splits for c in letters]
        return set(deletes + transposes + replaces + inserts)

    def correct(self, word: str) -> Optional[str]:
        if word in self.vocabulary:
            return word
        candidates = {w for w in self.edits1(word) if w in self.vocabulary}
        if not candidates:
            return None
        return max(candidates, key=lambda w: self.vocabulary[w])

    def suggest(self, query: str) -> Optional[str]:
        words = query.lower().split()
        corrected = []
        changed = False
        for word in words:
            correction = self.correct(word)
            if correction and correction != word:
                corrected.append(correction)
                changed = True
            else:
                corrected.append(word)
        return ' '.join(corrected) if changed else None


# ─── Main Search Engine ───────────────────────────────────────────────────────
class SearchEngine:
    def __init__(self):
        self.processor = TextProcessor()
        self.index = InvertedIndex()
        self.bm25 = BM25Ranker()
        self.pagerank = PageRankEngine()
        self.spell = SpellCorrector()
        self.trie = Trie()
        self.documents: List[Dict] = []
        self.links: Dict[int, List[int]] = {}
        self.page