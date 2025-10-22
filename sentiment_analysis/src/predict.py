import joblib

# Load the model and vectorizer
model = joblib.load('sentiment_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

# Function to predict sentiment
def predict_sentiment(text):
    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)[0]
    return 'Positive' if prediction == 1 else 'Negative'

# Example usage
if __name__ == "__main__":
    sample_text = "I love this product, it's amazing!"
    print(f"Text: {sample_text}")
    print(f"Sentiment: {predict_sentiment(sample_text)}")
