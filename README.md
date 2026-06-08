Plagiarism Detector Using String Matching
📖 Overview

This project is a Plagiarism Detection System built using FastAPI (backend) and optional React (frontend dashboard).
It compares documents using string matching techniques like:

TF-IDF Cosine Similarity
Jaccard Similarity
N-gram Overlap
LSH (Locality Sensitive Hashing)

It helps detect similarity between submitted text and existing documents.

🚀 Features
📄 Text preprocessing (cleaning, normalization)
🔍 Similarity detection using multiple algorithms
⚡ FastAPI backend for API-based analysis
📊 Returns plagiarism score (0–100)
🧠 Top-K similar documents detection
🌐 React dashboard (optional UI)
📈 Easy-to-read comparison table
🏗️ Project Structure
Plagiarism-Detector-String-Matchinger/
│
├── app.py                 # FastAPI backend
├── preprocess.py         # Text cleaning & normalization
├── similarity.py         # TF-IDF, Jaccard logic
├── main.py               # CLI testing script
├── requirements.txt      # Dependencies
│
├── frontend/             # React UI (optional)
│   ├── src/
│   │   └── App.jsx
│
└── README.md 
