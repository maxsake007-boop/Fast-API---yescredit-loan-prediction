from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import joblib
import pandas as pd
from fastapi.staticfiles import StaticFiles


# Main FastAPI application
app = FastAPI()

# Mount static files (styles, images, animations)
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML templates directory
templates = Jinja2Templates(directory="templates")

# Load model and encoders once at startup
model = joblib.load('model.pkl')
le_education = joblib.load('le_education.pkl')
le_self_employed = joblib.load('le_self_employed.pkl')

# Main page with form
@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "education_options": list(le_education.classes_),
        "self_employed_options": list(le_self_employed.classes_)
    })


# Form processing and prediction
@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request,
                  no_of_dependents: int = Form(...),
                  income_annum: int = Form(...),
                  loan_amount: int = Form(...),
                  loan_term: int = Form(...),
                  cibil_score: int = Form(...),
                  residential_assets_value: int = Form(...),
                  bank_asset_value: int = Form(...),
                  education: str = Form(...),
                  self_employed: str = Form(...)
                  ):
    try:
        # Encode categorical features
        education_encoded = le_education.transform([education])[0]
        self_employed_encoded = le_self_employed.transform([self_employed])[0]

        # Prepare features for the model
        final_features = pd.DataFrame({
            "no_of_dependents": [no_of_dependents],
            "education": [education_encoded],
            "self_employed": [self_employed_encoded],
            "income_annum": [income_annum],
            "loan_amount": [loan_amount],
            "loan_term": [loan_term],
            "cibil_score": [cibil_score],
            "residential_assets_value": [residential_assets_value],
            "bank_asset_value": [bank_asset_value]
        })

        # Make prediction
        prediction = model.predict(final_features)[0]
        probability = model.predict_proba(final_features)[0][1] * 100

        # Construct English result message
        status = "Approved" if prediction == 1 else "Rejected"
        result_text = f"Status: {status} | Approval Probability: {probability:.2f}%"

        return templates.TemplateResponse('predict.html', {
            'request': request,
            'result': result_text,
            'prediction': prediction
        })
    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "education_options": list(le_education.classes_),
            "self_employed_options": list(le_self_employed.classes_),
            "error": f"An error occurred: {e}"
        })

