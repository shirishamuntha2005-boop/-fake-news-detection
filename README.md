# AI-Based Fake News Detection Using NLP

## Project Overview

This project uses Natural Language Processing (NLP) and Machine Learning to classify news articles as Real News or Fake News.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- NLTK
- TF-IDF
- Logistic Regression
- Flask
- HTML, CSS, JavaScript
- Streamlit

## Machine Learning Approach

1. Data Collection - Used real and fake news datasets.
2. Text Preprocessing - Converted text to lowercase, removed URLs, special characters and stopwords.
3. Feature Extraction - Used TF-IDF to convert text into numerical features.
4. Classification - Used Logistic Regression to classify news articles.
5. Evaluation - Evaluated the model using accuracy, precision, recall, F1-score and confusion matrix.

## Model Performance

- Accuracy: Approximately 99%
- Precision: 0.99
- Recall: 0.99
- F1-Score: 0.99

## Features

- Real and Fake News Classification
- Prediction Confidence Score
- Interactive Web Dashboard
- Model Performance Metrics
- Confusion Matrix

## Project Structure

- app.py - Flask backend
- model.pkl - Trained Logistic Regression model
- vectorizer.pkl - TF-IDF vectorizer
- finaldestination_ml.html - Frontend dashboard
- hackathon.ipynb - Model development and evaluation notebook
- requirements.txt - Required Python packages

## Installation and Setup

### 1. Clone the Repository

    git clone https://github.com/munthameenakshi-arch/fake-news-detection.git
    cd fake-news-detection

### 2. Install Dependencies

    pip install -r requirements.txt

### 3. Download NLTK Stopwords

    python -c "import nltk; nltk.download('stopwords')"

### 4. Run the Flask Application

    python app.py

### 5. Open in Browser

Visit http://127.0.0.1:5000/

Enter news content to check whether it is Real or Fake.

## Author

Muntha Meenakshi

GitHub: https://github.com/munthameenakshi-arch
