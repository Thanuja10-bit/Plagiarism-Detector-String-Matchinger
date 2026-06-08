import random
import mmh3
import numpy as np


class MinHasher:
    def __init__(self, n=100, seed=42):
        random.seed(seed)

        # Generate random seeds for hash functions
        self.seeds = [
            random.randint(1, 2**31 - 1)
            for _ in range(n)
        ]

    def signature(self, tokens):
        sig = []

        for seed in self.seeds:

            if tokens:
                min_hash = min(
                    mmh3.hash(token, seed, signed=False)
                    for token in tokens
                )
            else:
                min_hash = 2**32 - 1

            sig.append(min_hash)

        return np.array(sig, dtype=np.uint32)


class LSH:
    def __init__(self, bands=20, rows=5):
        self.bands = bands
        self.rows = rows

        # One hash table per band
        self.tables = [
            {}
            for _ in range(bands)
        ]

    def add(self, doc_id, signature):

        for band in range(self.bands):

            start = band * self.rows
            end = (band + 1) * self.rows

            band_slice = signature[start:end]

            key = band_slice.tobytes()

            self.tables[band].setdefault(
                key, []
            ).append(doc_id)

    def query(self, signature):

        candidates = set()

        for band in range(self.bands):

            start = band * self.rows
            end = (band + 1) * self.rows

            band_slice = signature[start:end]

            key = band_slice.tobytes()

            candidates.update(
                self.tables[band].get(key, [])
            )

        return list(candidates)