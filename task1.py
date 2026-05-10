import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Setup
nltk.download('punkt')
nltk.download('stopwords')

def summarize_text(text):
    stop_words = set(stopwords.words("english"))
    words = word_tokenize(text.lower())
    
    # Calculate word frequency
    freq_table = {}
    for word in words:
        if word not in stop_words and word.isalnum():
            freq_table[word] = freq_table.get(word, 0) + 1
            
    sentences = sent_tokenize(text)
    sentence_scores = {}
    for sent in sentences:
        for word, freq in freq_table.items():
            if word in sent.lower():
                sentence_scores[sent] = sentence_scores.get(sent, 0) + freq
                
    # Get top 3 sentences
    summary = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:3]
    return " ".join(summary)

article = input("Paste article text: ")
print("\n--- SUMMARY ---\n", summarize_text(article))
