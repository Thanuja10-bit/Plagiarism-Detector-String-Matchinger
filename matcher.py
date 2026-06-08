def fingerprint_set(fps):
    return set(h for _, h in fps)

def jaccard_similarity(fp1, fp2):
    s1 = fingerprint_set(fp1)
    s2 = fingerprint_set(fp2)

    if not s1 and not s2:
        return 0.0

    return len(s1 & s2) / len(s1 | s2)

def shared_fingerprints(fp1, fp2):
    s1 = fingerprint_set(fp1)
    s2 = fingerprint_set(fp2)

    return s1 & s2