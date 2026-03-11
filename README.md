# YesCredit — ML-Powered Loan Approval App

A full-stack web application that predicts whether a user will be approved 
for a loan based on their personal and financial profile.

## Demo
> Add screenshots or GIF here

## Features
- Instant loan approval prediction powered by Machine Learning
- Clean corporate design with smooth animations
- Simple and intuitive interface for non-technical users
- Two-page layout: Home and Prediction

## Tech Stack
- **Backend:** FastAPI, Python
- **Frontend:** HTML, CSS, JavaScript, Jinja2
- **ML Model:** Scikit-learn (saved as .pkl)
- **Server:** Uvicorn

## Project Structure
```
FastAPI/
├── static/          # CSS, JS, animations
├── templates/       # HTML pages (Jinja2)
├── main.py          # FastAPI app
├── model.pkl        # Trained ML model
├── le_education.pkl     # Label encoder
├── le_self_employed.pkl # Label encoder
└── requirements.txt
```

## Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/yescredit.git
cd yescredit
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the app
```bash
uvicorn main:app --reload
```

5. Open in browser
```
http://localhost:8000
```

## Model
The ML model predicts loan approval based on:
- Age
- Income
- Employment status
- Loan amount
- Loan duration
- Credit history
- Education level

## Author
Max Narbekov — Data Analyst / Data Scientist