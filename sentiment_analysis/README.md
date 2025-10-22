# Sentiment Analysis Project

This project implements a basic NLP sentiment analysis model using Python, scikit-learn, and pandas.

## Project Structure

- `data/`: Contains the dataset generation script and the generated training data.
  - `generate_dataset.py`: Script to generate synthetic sentiment data.
  - `train.csv`: Generated dataset with 1000 samples (500 positive, 500 negative).
- `src/`: Contains the model training and prediction scripts.
  - `train_model.py`: Script to train the Logistic Regression model.
  - `predict.py`: Script to make predictions on new text.
  - `sentiment_model.pkl`: Trained model (generated after training).
  - `tfidf_vectorizer.pkl`: TF-IDF vectorizer (generated after training).
- `venv/`: Virtual environment (created with `python3 -m venv venv`).

## Setup

1. Create a virtual environment:
   ```
   python3 -m venv venv
   ```

2. Activate the virtual environment:
   ```
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install pandas scikit-learn joblib
   ```

## Usage

1. Generate the dataset:
   ```
   cd data
   python generate_dataset.py
   ```

2. Train the model:
   ```
   cd src
   python train_model.py
   ```

3. Make predictions:
   ```
   python predict.py
   ```

## Model Details

- **Algorithm**: Logistic Regression
- **Vectorizer**: TF-IDF with max 5000 features
- **Accuracy**: ~100% on the synthetic dataset (expected due to simple templates)

This is a basic implementation for demonstration purposes. For real-world applications, use larger, diverse datasets and consider more advanced models like BERT or LSTM.
