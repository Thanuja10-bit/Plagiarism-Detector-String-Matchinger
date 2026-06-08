# -------------------------------
# SCORING MODULE (CLEAN & FINAL)
# -------------------------------

def blended_score(exact_cov, winnow_overlap, tfidf, jacc):
    """
    Combines multiple similarity signals into 0–100 score
    """

    w1 = 0.4   # exact match coverage
    w2 = 0.3   # winnowing overlap
    w3 = 0.2   # TF-IDF similarity
    w4 = 0.1   # Jaccard similarity

    score = (
        w1 * exact_cov +
        w2 * winnow_overlap +
        w3 * tfidf +
        w4 * jacc
    )

    return round(score * 100, 2)