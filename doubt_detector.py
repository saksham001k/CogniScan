import re

# A small simulated knowledge base (key: term, value: explanation)
KNOWLEDGE_BASE = {
    "machine learning": "A type of AI where computers learn from data without explicit programming.",
    "supervised learning": "Machine learning using labeled data to train models.",
    "unsupervised learning": "Machine learning that finds patterns in data without labels.",
    "neural network": "A computing system inspired by the human brain, used in deep learning.",
    "algorithm": "A step-by-step procedure for solving a problem.",
    "artificial intelligence": "The simulation of human intelligence in machines.",
}

def detect_doubts(text):
    """Find potentially confusing terms in text."""
    text_lower = text.lower()
    doubtful_terms = []
    
    # Check each term in knowledge base
    for term in KNOWLEDGE_BASE:
        if term in text_lower:
            doubtful_terms.append(term)
    
    # Also find long words not in knowledge base
    words = re.findall(r'\b\w+\b', text_lower)
    for word in set(words):
        if len(word) > 10 and word not in KNOWLEDGE_BASE and word not in doubtful_terms:
            doubtful_terms.append(word)
    
    return doubtful_terms

def explain_term(term):
    """Get explanation for a term."""
    return KNOWLEDGE_BASE.get(term.lower(), "Explanation not available in local database.")

if __name__ == "__main__":
    sample = "Machine learning and neural networks are parts of artificial intelligence."
    doubts = detect_doubts(sample)
    print("Sample text:", sample)
    print("Detected doubtful terms:", doubts)
    for term in doubts:
        print(f"{term}: {explain_term(term)}")
