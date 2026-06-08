from lsh import MinHasher, LSH

doc1 = "artificial intelligence machine learning"
doc2 = "artificial intelligence deep learning"
doc3 = "football cricket tennis"

docs = {
    "doc1": set(doc1.split()),
    "doc2": set(doc2.split()),
    "doc3": set(doc3.split())
}

mh = MinHasher(n=100)
lsh = LSH(bands=20, rows=5)

for doc_id, tokens in docs.items():
    sig = mh.signature(tokens)
    lsh.add(doc_id, sig)

query_sig = mh.signature(docs["doc1"])

candidates = lsh.query(query_sig)

print("Candidates for doc1:")
print(candidates)