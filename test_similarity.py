from src.similarity import ngram_set, jaccard, tfidf_cosine

doc1 = "machine learning is a powerful tool for prediction"
doc2 = "machine learning is very powerful for predictive tasks"

# n-gram Jaccard
a = ngram_set(doc1, n=3)
b = ngram_set(doc2, n=3)
jac_score = jaccard(a, b)

# TF-IDF cosine
cos_score = tfidf_cosine(doc1, doc2)

print("Jaccard Similarity:", round(jac_score, 3))
print("TF-IDF Cosine Similarity:", round(cos_score, 3))