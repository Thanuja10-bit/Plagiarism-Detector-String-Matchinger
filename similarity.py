from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# N-gram set similarity
def ngram_set(text, n=3):
    return set(text[i:i+n] for i in range(len(text)-n+1))

def jaccard(set1, set2):
    if not set1 and not set2:
        return 1.0
    return len(set1 & set2) / len(set1 | set2)

# TF-IDF cosine similarity
def tfidf_cosine(doc1, doc2):
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([doc1, doc2])
    return cosine_similarity(tfidf[0], tfidf[1])[0][0]