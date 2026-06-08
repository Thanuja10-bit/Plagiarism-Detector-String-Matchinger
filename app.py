from fastapi import FastAPI
from pydantic import BaseModel

from preprocess import normalize
from similarity import ngram_set, jaccard, tfidf_cosine

app = FastAPI()

# -------------------------
# ROOT ROUTE (ADD THIS HERE)
# -------------------------
@app.get("/")
def home():
    return {"message": "Plagiarism Detector API is running"}

# -------------------------
# In-memory storage
# -------------------------
DB = {}   # doc_id -> normalized text

# -------------------------
# Request models
# -------------------------
class Doc(BaseModel):
    doc_id: str
    text: str


class AnalyzeReq(BaseModel):
    text: str
    top_k: int = 5


# -------------------------
# INDEX DOCUMENTS
# -------------------------
@app.post("/index")
def index_doc(d: Doc):

    norm, _ = normalize(d.text)
    DB[d.doc_id] = norm

    return {
        "message": "Document stored successfully",
        "doc_id": d.doc_id
    }


# -------------------------
# ANALYZE PLAGIARISM
# -------------------------
@app.post("/analyze")
def analyze(req: AnalyzeReq):

    query_norm, _ = normalize(req.text)

    results = []

    query_set = ngram_set(query_norm, 4)

    for doc_id, ref_text in DB.items():

        ref_set = ngram_set(ref_text, 4)

        j = jaccard(query_set, ref_set)
        tf = tfidf_cosine(query_norm, ref_text)

        score = (0.5 * tf + 0.5 * j) * 100

        results.append({
            "doc_id": doc_id,
            "score": round(score, 2),
            "jaccard": round(j, 3),
            "tfidf": round(tf, 3)
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    overall = sum(r["score"] for r in results[:req.top_k]) / max(1, len(results))

    return {
        "overall": round(overall, 2),
        "candidates": results[:req.top_k]
    }