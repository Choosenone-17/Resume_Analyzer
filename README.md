# 🚀 AI-Based Resume Analyzer (God Mode)

## 📌 Project Title

**Design and Development of AI-Based Resume Analyzer using Python and Natural Language Processing**

---

## 👥 Team Details

**Team ID:** 5NCO16FW

**Team Members:**

* Mohit Singh Rajput (0901CS231159)

**Mentor:**

* Dr. Mahesh Parmar

---

## 🧠 Project Overview

The **AI Resume Analyzer** is an intelligent web application that evaluates resumes against job descriptions using **Natural Language Processing (NLP)** and **Transformer-based AI models**.

It helps candidates understand their resume strength, identify missing skills, and improve their chances of selection by Applicant Tracking Systems (ATS).

---

## 🔥 Key Features

* 🤖 **AI-Powered Semantic Matching (BERT)**
* 📊 **ATS Score Calculation**
* 🧠 **Skill Extraction using NLP**
* 📉 **Skill Gap Analysis**
* 🎯 **Job Role Prediction**
* 📧 **Email & Phone Extraction**
* 📊 **Interactive Dashboard (Charts)**
* 🎨 **Modern Glassmorphism UI with Animations**

---

## 🛠️ Technologies Used

### 🔹 Backend

* Python
* Flask

### 🔹 AI / ML

* spaCy (NLP)
* Sentence-Transformers (BERT)
* Scikit-learn

### 🔹 Frontend

* HTML5, CSS3
* Bootstrap 5
* Chart.js

### 🔹 Others

* PyPDF2 (Resume Parsing)

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/resume-analyzer.git
cd resume-analyzer
```

### 2. Install Dependencies

```bash
pip install flask spacy nltk scikit-learn PyPDF2 sentence-transformers
python -m spacy download en_core_web_sm
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 📁 Project Structure

```
resume-analyzer/
│
├── app.py
├── utils.py
├── uploads/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
```

---

## 🧪 How It Works

1. User uploads resume (PDF)
2. System extracts text using PyPDF2
3. NLP processing using spaCy
4. Semantic similarity calculated using BERT
5. Skills extracted and compared with job description
6. Outputs:

   * Match Score
   * ATS Score
   * Skills & Missing Skills
   * Predicted Job Role

---

## 📊 Output Example

* Match Score: 82%
* ATS Score: 76%
* Skills: Python, Machine Learning, NLP
* Missing Skills: Docker, AWS

---

## 🎯 Future Enhancements

* 🌐 Deploy on cloud (Render / AWS)
* 📄 Downloadable PDF report
* 📊 Multi-resume ranking system
* 🤖 GPT-based resume suggestions
* 📱 Mobile responsive UI

---

## 🏆 Conclusion

This project demonstrates the integration of **AI, NLP, and Web Development** to build a real-world application that enhances recruitment processes and candidate profiling.

---

## 📜 License

This project is for academic purposes.

---

## 🙌 Acknowledgement

We would like to thank our mentor **Dr. Mahesh Parmar** for guidance and support throughout this project.
