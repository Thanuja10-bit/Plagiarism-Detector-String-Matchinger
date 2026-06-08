from matcher import *

doc1 = [
    (0, 11),
    (5, 22),
    (10, 33),
    (15, 44),
    (20, 55)
]

doc2 = [
    (0, 22),
    (5, 33),
    (10, 44),
    (15, 66)
]

print("Shared Fingerprints:")
print(shared_fingerprints(doc1, doc2))

print()

print("Similarity:")
print(jaccard_similarity(doc1, doc2))