# AI-Based Fake News Detection Using NLP & Machine Learning

## Project Overview

The **AI-Based Fake News Detection System** is a Machine Learning and Natural Language Processing (NLP) project that identifies whether a given news article is **Real News or Fake News**.

The system uses text preprocessing, TF-IDF vectorization, and a Logistic Regression classification model to analyze news content and generate predictions through an interactive web application.

The main objective of this project is to help users identify potentially misleading news information using Machine Learning techniques.

## Technologies Used

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Natural Language Processing:** NLTK
- **Feature Extraction:** TF-IDF Vectorization
- **Classification Algorithm:** Logistic Regression
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Development Environment:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub

## Machine Learning Workflow

The project follows these steps:

1. **Data Collection:** Used real and fake news datasets for model development.
2. **Text Preprocessing:** Converted text into lowercase, removed URLs, special characters, and unnecessary stopwords.
3. **Feature Extraction:** Applied TF-IDF (Term Frequency-Inverse Document Frequency) to convert text into numerical features.
4. **Model Training:** Trained a Logistic Regression classifier using the extracted text features.
5. **Model Evaluation:** Evaluated model performance using accuracy, precision, recall, F1-score, and a confusion matrix.
6. **Prediction:** Saved the trained model and TF-IDF vectorizer using Pickle files for reuse in the Flask application.

## Model Performance

The model development and evaluation notebook reports the following approximate performance:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | Approximately 99% |
| Precision | 0.99 |
| Recall | 0.99 |
| F1-Score | 0.99 |

*Note: These are the reported notebook results. Actual performance should be verified against the final saved model and an independent test dataset.*

## Key Features

- Real and Fake News Classification
- Prediction Confidence Score
- Interactive Web Dashboard
- News Content Analysis
- Model Performance Metrics
- Confusion Matrix Visualization
- Prediction History

## Project Structure

```text
Fake-News-Detection/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── finaldestination_ml.html
├── hackathon.ipynb
├── requirements.txt
├── README.md
│
└── fake-news-detection-github.zip
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shirishamuntha2005-boop/-fake-news-detection.git
cd -fake-news-detection
```

### 2. Create and Activate Virtual Environment (Optional)

For Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download NLTK Stopwords

```bash
python -c "import nltk; nltk.download('stopwords')"
```

### 5. Run the Flask Application

```bash
python app.py
```

### 6. Open in Browser

Open the following URL in your browser:

http://127.0.0.1:5000/

Enter news content into the application and click the check button to get the prediction.

## Future Enhancements

- Integrate advanced NLP models such as BERT.
- Improve prediction accuracy using larger and more diverse datasets.
- Add real-time news verification.
- Deploy the application on a cloud platform.
- Improve the user interface and prediction visualization.

## Author

**Muntha Shirisha**

BCA Student | AI & Machine Learning Enthusiast

**GitHub:** https://github.com/shirishamuntha2005-boop

**Project Repository:** https://github.com/shirishamuntha2005-boop/-fake-news-detection

---

If you find this project useful, feel free to explore the repository!﻿
