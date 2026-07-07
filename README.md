# 🧠 Alzheimer's Disease Detection with Automatic PDF Report & Email

An AI-powered web application that predicts the likelihood of Alzheimer's disease using patient clinical data. The system generates a professional PDF medical report and automatically emails it to the patient using Gmail SMTP.

---

## 📌 Project Overview

This project uses a Machine Learning model to predict Alzheimer's disease based on patient information. After prediction, the application automatically:

- Predicts Alzheimer's status
- Displays the prediction result
- Generates a detailed PDF report
- Sends the report to the patient's email automatically

The project is built using FastAPI for the backend and provides a simple web interface for users.

---

## 🚀 Features

- ✅ Alzheimer's disease prediction using XGBoost
- ✅ FastAPI-based web application
- ✅ User-friendly HTML interface
- ✅ Automatic PDF report generation
- ✅ Automatic email delivery using Gmail SMTP
- ✅ Input validation
- ✅ Real-time prediction
- ✅ Professional medical report

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| FastAPI | Backend Framework |
| HTML/CSS | Frontend |
| XGBoost | Machine Learning Model |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Joblib | Model Loading |
| FPDF | PDF Report Generation |
| SMTP (Gmail) | Automatic Email Sending |
| Uvicorn | FastAPI Server |

---

## 📂 Project Structure

```
alzheimers-detection/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── label_encoder.pkl
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   └── images/
│
├── reports/
│
├── email_sender.py
├── pdf_generator.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/alzheimers-detection.git

cd alzheimers-detection
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
uvicorn app:app --reload
```

Open your browser

```
http://127.0.0.1:8000
```

---

## 📋 Workflow

1. User enters patient information.
2. FastAPI receives the data.
3. Data is preprocessed.
4. XGBoost predicts Alzheimer's status.
5. Result is displayed.
6. PDF medical report is generated.
7. Gmail SMTP automatically sends the report to the patient's email.

---

## 📧 Automatic Email System

The project integrates Gmail SMTP for sending reports automatically.

### Process

```
User
   │
   ▼
Prediction
   │
   ▼
Generate PDF
   │
   ▼
SMTP Server
   │
   ▼
Patient Email
```

---

## 📄 PDF Report Contains

- Patient Name
- Age
- Gender
- Prediction Result
- Confidence Score
- Date & Time
- Health Recommendation

---

## 🧠 Machine Learning Model

Algorithm Used:

- XGBoost Classifier

Why XGBoost?

- High Accuracy
- Handles Missing Values
- Faster Training
- Excellent Performance
- Reduces Overfitting

---

## 📊 Input Features

Example features used for prediction:

- Age
- Gender
- Education Level
- MMSE Score
- Functional Assessment
- Behavioral Problems
- Memory Complaints
- ADL Score
- Other Clinical Parameters

---

## 📈 Output

The application predicts one of the following:

- Normal
- Mild Cognitive Impairment
- Alzheimer's Disease

*(Output depends on the trained dataset.)*

---

## 🔒 Security

- Gmail App Password Authentication
- Secure SMTP Connection (TLS)
- No patient passwords are stored

---

## 📦 Requirements

```
fastapi
uvicorn
pandas
numpy
xgboost
joblib
fpdf
python-multipart
jinja2
```

Install using

```bash
pip install -r requirements.txt
```

---

## 📸 Screenshots

Add screenshots here.

Example:

```
Home Page

Prediction Result

Generated PDF

Email Received
```

---

## 🎯 Future Enhancements

- MRI Image Prediction
- Doctor Dashboard
- Patient History Database
- Cloud Deployment
- Multi-language Support
- SMS Notifications
- Explainable AI (SHAP)

---

## 👨‍💻 Author

**Mallesh K**

Machine Learning | Python | FastAPI

---

## 📜 License

This project is developed for educational and academic purposes.

---

## ⭐ If you found this project useful, please give it a Star on GitHub!
