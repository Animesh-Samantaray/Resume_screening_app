# AI Resume Screening and Parser Application

An automated machine learning application built with Python. This tool parses uploaded resumes, extracts text data, and categorizes or ranks candidates using Natural Language Processing (NLP) to streamline recruitment.

## Core Features

* Automated parsing to extract text from PDF and DOCX files.
* Text cleaning pipeline to strip URLs, hashtags, mentions, and special characters.
* Resume categorization into specific job sectors using machine learning classifiers.
* Similarity matching to score and rank resumes against custom job descriptions.
* Interactive web dashboard for file uploads and analytical results.

## Tech Stack and Libraries

* **Programming Language:** Python
* **Web Interface:** Streamlit or Flask
* **Natural Language Processing:** NLTK and SpaCy
* **Machine Learning:** Scikit-learn (TF-IDF Vectorizer and Classifiers)
* **Document Extraction:** PyPDF2 and Python-docx

## Installation and Setup

### 1. Clone the Repository
Run the clone command in your terminal and navigate into the folder:
```bash
git clone https://github.com
cd resume-screening-ml
```

### 2. Set Up a Virtual Environment
Create and activate an isolated Python environment:
```bash
python -m venv venv
# On Windows use: venv\Scripts\activate
# On Mac/Linux use: source venv/bin/activate
```

### 3. Install Dependencies
Install all required libraries and the language package:
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 4. Run the Application
Launch the local web development server:
```bash
streamlit run app.py
```
*(Or run `python app.py` if your UI is built using Flask)*

## Machine Learning Workflow

1. **Data Preprocessing:** Cleans raw text by removing punctuation, stop words, and applying lemmatization.
2. **Feature Extraction:** Converts text tokens into numerical vectors using TF-IDF Vectorization.
3. **Classification Model:** Predicts the best-fitting job category using algorithms like K-Nearest Neighbors or Support Vector Machines.
4. **Ranking Engine:** Calculates the Cosine Similarity percentage between the vector of the resume and the vector of the target job description.
