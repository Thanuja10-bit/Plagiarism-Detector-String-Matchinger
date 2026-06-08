from collections import defaultdict
import hashlib

def shingle_tokens(text, k=5):
    toks = text.split()
    for i in range(len(toks) - k + 1):
        yield i, " ".join(toks[i:i+k])

def hash_shingle(s):
    return int(hashlib.blake2b(s.encode(), digest_size=8).hexdigest(), 16)

def winnow_fingerprints(text, k=5, t=9):
    w = max(1, t - k + 1)

    hashes = []

    for pos, sh in shingle_tokens(text, k):
        hashes.append((pos, hash_shingle(sh)))

    mins = []
    last_min = None

    for i in range(0, len(hashes) - w + 1):
        window = hashes[i:i+w]

        mpos, mval = min(window, key=lambda x: x[1])

        if (mpos, mval) != last_min:
            mins.append((mpos, mval))
            last_min = (mpos, mval)

    return mins

def fp_index(texts, k=5, t=9):
    inv = defaultdict(list)

    for did, txt in texts.items():
        for pos, h in winnow_fingerprints(txt, k=k, t=t):
            inv[h].append((did, pos))

    return inv