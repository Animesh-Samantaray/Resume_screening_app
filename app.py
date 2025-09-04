import streamlit as st
import pickle
import re
import nltk

# Optional libraries for PDF and DOCX
from pdfplumber import open as pdf_open
from docx import Document

# NLTK downloads
nltk.download('punkt')
nltk.download('stopwords')

# Load model and LabelEncoder
model = pickle.load(open('model.pkl', 'rb'))
lb = pickle.load(open('lb.pkl', 'rb'))

# Text cleaning function (same as training)
def cleanResume(txt):
    txt = re.sub(r'http\S+', ' ', txt)
    txt = re.sub(r'\bRT\b|\bcc\b', ' ', txt)
    txt = re.sub(r'#\S+', ' ', txt)
    txt = re.sub(r'@\S+', ' ', txt)
    txt = re.sub(r'[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', txt)
    txt = re.sub(r'[^\x00-\x7f]', ' ', txt)
    txt = re.sub(r'\s+', ' ', txt).strip()
    return txt

# Extract text from PDF
def extract_pdf(file):
    text = ''
    with pdf_open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + ' '
    return text

# Extract text from DOCX
def extract_docx(file):
    doc = Document(file)
    text = ''
    for para in doc.paragraphs:
        text += para.text + ' '
    return text

# Streamlit app
def main():
    # ===== Custom CSS =====
    st.markdown("""
        <style>
        /* Body */
        body {
            background: linear-gradient(135deg, #1f2c34, #3a4a57);
            color: #f0f0f0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        /* Main title */
        .stApp h1 {
            color: #ffdd57;
            text-align: center;
            font-size: 3rem;
            font-weight: bold;
        }

        /* File uploader */
        .css-1m8m6ap {
            background-color: #2a3b45;
            border-radius: 10px;
            padding: 10px;
            color: #f0f0f0;
        }

        /* Buttons */
        .stButton>button {
            background: linear-gradient(90deg, #ff7e5f, #feb47b);
            color: white;
            font-weight: bold;
            border-radius: 10px;
            padding: 0.5em 1em;
            transition: 0.3s;
        }
        .stButton>button:hover {
            background: linear-gradient(90deg, #feb47b, #ff7e5f);
            transform: scale(1.05);
        }

        /* Text area */
        .stTextArea>div>div>textarea {
            background-color: #2a3b45;
            color: #f0f0f0;
            border-radius: 10px;
            padding: 10px;
        }

        /* Success message */
        .stAlert {
            background-color: #28a745;
            border-radius: 10px;
            color: white;
            font-weight: bold;
            padding: 10px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.title("📄 Resume Screening App")

    upload_file = st.file_uploader("Upload your resume", type=['txt','pdf','docx'])

    if upload_file is not None:
        file_type = upload_file.name.split('.')[-1].lower()
        resume_text = ''

        if file_type == 'txt':
            try:
                resume_text = upload_file.read().decode('utf-8')
            except UnicodeDecodeError:
                resume_text = upload_file.read().decode('latin-1')
        elif file_type == 'pdf':
            resume_text = extract_pdf(upload_file)
        elif file_type == 'docx':
            resume_text = extract_docx(upload_file)
        else:
            st.error("Unsupported file type!")
            return

        if st.button("Analyze Resume"):
            clean_text = cleanResume(resume_text).replace('\n',' ').replace('\r',' ').strip()
            
            # st.text_area("Cleaned Resume Text", clean_text, height=200)

            pred_encoded = model.predict([clean_text])
            pred_category = lb.inverse_transform(pred_encoded)[0]

            st.success(f"Predicted Category: {pred_category}")

if __name__ == '__main__':
    main()
