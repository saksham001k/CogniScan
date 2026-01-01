import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.probability import FreqDist
import string

# Download required NLTK data
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

def summarize_text(text, num_sentences=2):
    # Tokenize sentences
    sentences = sent_tokenize(text)
    if len(sentences) <= num_sentences:
        return text
    
    # Clean and get word frequencies
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english') + list(string.punctuation))
    words = [word for word in words if word not in stop_words]
    
    freq = FreqDist(words)
    
    # Score sentences based on word frequencies
    sentence_scores = {}
    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in freq:
                if sentence not in sentence_scores:
                    sentence_scores[sentence] = freq[word]
                else:
                    sentence_scores[sentence] += freq[word]
    
    # Get top N sentences
    ranked_sentences = sorted(sentence_scores.items(), key=lambda x: x[1], reverse=True)
    top_sentences = [ranked_sentences[i][0] for i in range(min(num_sentences, len(ranked_sentences)))]
    
    # Maintain original order
    summary = []
    for sentence in sentences:
        if sentence in top_sentences:
            summary.append(sentence)
    
    return ' '.join(summary)

# Test
if __name__ == "__main__":
    sample_text = """
    Machine learning is a subset of artificial intelligence. 
    It involves computers learning from data without being explicitly programmed. 
    There are two main types: supervised and unsupervised learning. 
    Supervised learning uses labeled data. Unsupervised learning finds hidden patterns.
    """
    print("Original text:\n", sample_text)
    print("\nSummary:\n", summarize_text(sample_text))