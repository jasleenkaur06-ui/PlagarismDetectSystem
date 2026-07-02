import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords')
nltk.download('wordnet')

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def preprocess(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z\s]', '', text)

    words = text.split()

    words = [word for word in words if word not in stop_words]

    words = [lemmatizer.lemmatize(word) for word in words]

    return " ".join(words)


def calculate_similarity(text1, text2):

    text1 = preprocess(text1)
    text2 = preprocess(text2)

    vectorizer = TfidfVectorizer()

    tfidf = vectorizer.fit_transform([text1, text2])

    similarity = cosine_similarity(tfidf[0], tfidf[1])[0][0]

    return round(similarity * 100, 2)