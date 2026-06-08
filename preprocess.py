# preprocess.py

import re

def normalize(text):
    """
    Clean and normalize text for plagiarism detection
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text, len(text)