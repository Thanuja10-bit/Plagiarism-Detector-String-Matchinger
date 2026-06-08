from winnow import winnow_fingerprints

text = """
artificial intelligence is transforming the world
machine learning is a part of ai
"""

fps = winnow_fingerprints(text)

print("Fingerprints:")
for pos, h in fps:
    print(f"Position: {pos}, Hash: {h}")