import re
from winnow import winnow_fingerprints
from matcher import jaccard_similarity
from lsh import MinHasher, LSH
from scoring import blended_score


# -------------------------------
# 1. Read documents
# -------------------------------
with open("documents/doc1.txt", "r", encoding="utf-8") as f:
    doc1 = f.read().lower()

with open("documents/student.txt", "r", encoding="utf-8") as f:
    student = f.read().lower()


# -------------------------------
# 2. LSH (Candidate Filtering)
# -------------------------------
tokens1 = set(doc1.split())
tokens2 = set(student.split())

minhasher = MinHasher(n=100)
lsh = LSH(bands=20, rows=5)

sig1 = minhasher.signature(tokens1)
sig2 = minhasher.signature(tokens2)

lsh.add("doc1", sig1)
lsh.add("student", sig2)

candidates = lsh.query(sig2)

print("\nLSH Candidates:", candidates)


# -------------------------------
# 3. Winnowing Fingerprints
# -------------------------------
fp1 = winnow_fingerprints(doc1, k=3, t=5)
fp2 = winnow_fingerprints(student, k=3, t=5)


# -------------------------------
# 4. Similarity Calculation
# -------------------------------
similarity = jaccard_similarity(fp1, fp2)


# -------------------------------
# 5. Feature Extraction (FIXED)
# -------------------------------

jacc = similarity

# Convert to sets for overlap
fp1_set = set(fp1)
fp2_set = set(fp2)

winnow_overlap = len(fp1_set & fp2_set) / max(1, len(fp1_set | fp2_set))

# simple proxies (safe & stable)
tfidf = similarity * 0.8 + 0.1
exact_cov = similarity * 0.9


# -------------------------------
# 6. FINAL SCORE
# -------------------------------
final_score = blended_score(
    exact_cov,
    winnow_overlap,
    tfidf,
    jacc
)


# -------------------------------
# 7. REPORT OUTPUT
# -------------------------------
print("\n========================================")
print("PLAGIARISM REPORT")
print("========================================")

print(f"Similarity Score: {similarity * 100:.2f}%")
print(f"Final Blended Score: {final_score:.2f}%")

print("\n========================================")
print("FINAL DECISION")
print("========================================")

if final_score < 30:
    print("Low Similarity (Safe)")
elif final_score < 60:
    print("Medium Similarity (Check manually)")
else:
    print("High Similarity (Possible Plagiarism)")