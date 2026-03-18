"""
Flask API for Mini Google Search Engine
Run: python app.py
"""

from flask import Flask, request, jsonify, render_template, send_from_directory
import os, sys, json

sys.path.insert(0, os.path.dirname(__file__))
from backend.engine import SearchEngine

app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static",
)

# Single global engine instance
engine = SearchEngine()


# ── Pages ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


# ── API ──────────────────────────────────────────────────────────────────────
@app.route("/api/search")
def api_search():
    q = request.args.get("q", "").strip()
    top_k = min(int(request.args.get("k", 10)), 20)
    if not q:
        return jsonify({"error": "empty query"}), 400
    result = engine.search(q, top_k=top_k)
    return jsonify(result)


@app.route("/api/autocomplete")
def api_autocomplete():
    prefix = request.args.get("q", "").strip()
    suggestions = engine.autocomplete(prefix)
    return jsonify({"suggestions": suggestions})


@app.route("/api/stats")
def api_stats():
    return jsonify(engine.stats())


@app.route("/api/trending")
def api_trending():
    trending = [
        "machine learning", "deep learning", "neural network",
        "search engine", "artificial intelligence", "transformer",
        "PageRank", "TF-IDF", "NLP", "Python"
    ]
    return jsonify({"trending": trending})


if __name__ == "__main__":
    print("\n🚀 Mini Google Search Engine")
    print("   Open http://localhost:5000 in your browser\n")
    app.run(debug=True, host="0.0.0.0", port=5000)
