from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import numpy as np
import pickle

app = FastAPI()

# Templates folder
templates = Jinja2Templates(directory="templates")

# Static folder (for images/css)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Store form data temporarily
data_store = {}


# HOME PAGE
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="page1.html",
        context={}
    )


# PAGE 1 -> PAGE 2
@app.post("/page2", response_class=HTMLResponse)
def page2(
    request: Request,
    age: float = Form(...),
    gender: int = Form(...),
    bmi: float = Form(...),
    smoking: int = Form(...),
    alcohol: float = Form(...)
):
    data_store["page1"] = [age, gender, bmi, smoking, alcohol]

    return templates.TemplateResponse(
        request=request,
        name="page2.html",
        context={}
    )


# PAGE 2 -> PAGE 3
@app.post("/page3", response_class=HTMLResponse)
def page3(
    request: Request,
    family: int = Form(...),
    cardio: int = Form(...),
    diabetes: int = Form(...),
    headinjury: int = Form(...),
    bp: float = Form(...)
):
    data_store["page2"] = [family, cardio, diabetes, headinjury, bp]

    return templates.TemplateResponse(
        request=request,
        name="page3.html",
        context={}
    )


# FINAL PREDICTION
@app.post("/predict", response_class=HTMLResponse)
def predict(
    request: Request,
    total: float = Form(...),
    ldl: float = Form(...),
    hdl: float = Form(...),
    trig: float = Form(...)
):
    page1 = data_store["page1"]
    page2 = data_store["page2"]
    page3 = [total, ldl, hdl, trig]

    features = page1 + page2 + page3

    # Fill remaining features with zeros (model expects 32)
    while len(features) < 32:
        features.append(0)

    arr = np.array([features])
    arr = scaler.transform(arr)

    pred = model.predict(arr)[0]

    if pred == 1:
        result = "Alzheimer Detected"
    else:
        result = "No Alzheimer Detected"

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={"result": result}
    )