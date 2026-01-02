import nltk 
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

if __name__ == "__main__":
    nltk.download('punkt_tab')
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')

def _preprocess(text:str) ->str : 
    text = text.lower()

    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))

    tokens = [word for word in tokens if word.isalnum() and word not in stop_words]

    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return " ".join(tokens)

def find_job_match(resume_text: str, job_description_text: str) -> float:
    resume_processed = _preprocess(resume_text)
    job_processed = _preprocess(job_description_text)
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_processed, job_processed])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])
    score = similarity[0][0]
    print(f"Job match score: {score*100}")
    return score

