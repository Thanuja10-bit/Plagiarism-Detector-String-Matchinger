# similarity.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def ngram_set(text, n=4):
    words = text.split()
    return {" ".join(words[i:i+n]) for i in range(len(words)-n+1)}


def jaccard(a, b):
    return len(a & b) / max(1, len(a | b))


def tfidf_cosine(a, b):
    vec = TfidfVectorizer(ngram_range=(1,2))
    matrix = vec.fit_transform([a, b])
    return float(cosine_similarity(matrix[0], matrix[1])[0][0])