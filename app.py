from email_sender import send_email
from report_generator import generate_report
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import numpy as np
import pickle

app = FastAPI()

# Templates
templates = Jinja2Templates(directory="templates")

# Static Folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load Model
model = pickle.load(open("model.pkl", "rb"))

# Temporary Storage
data_store = {}

####################################################
# HOME
####################################################

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="page1.html",
    context={}
)

####################################################
# PAGE 1 -> PAGE 2
####################################################

####################################################
# PAGE 1 -> PAGE 2
####################################################

@app.post("/page2", response_class=HTMLResponse)
def page2(
    request: Request,
    patient_name: str = Form(...),
    patient_email: str = Form(...),
    age: float = Form(...),
    gender: int = Form(...),
    ethnicity: int = Form(...),
    education: int = Form(...),
    bmi: float = Form(...),
    smoking: int = Form(...),
    alcohol: float = Form(...)
):

    # Store patient information
    data_store["patient"] = {
        "name": patient_name,
        "email": patient_email
    }

    # Store Page 1 data
    data_store["page1"] = [
        age,
        gender,
        ethnicity,
        education,
        bmi,
        smoking,
        alcohol
    ]

    return templates.TemplateResponse(
        request=request,
        name="page2.html",
        context={}
    )
####################################################
# PAGE 2 -> PAGE 3
####################################################

@app.post("/page3", response_class=HTMLResponse)
def page3(
    request: Request,

    physical: float = Form(...),
    diet: float = Form(...),
    sleep: float = Form(...),

    family: int = Form(...),
    cardio: int = Form(...),
    diabetes: int = Form(...),
    depression: int = Form(...),
    headinjury: int = Form(...),
    hypertension: int = Form(...)
):

    data_store["page2"] = [

        physical,
        diet,
        sleep,

        family,
        cardio,
        diabetes,
        depression,
        headinjury,
        hypertension

    ]

    return templates.TemplateResponse(
    request=request,
    name="page3.html",
    context={}
)
####################################################
# PAGE 3 -> PAGE 4
####################################################

@app.post("/page4", response_class=HTMLResponse)
def page4(

    request: Request,

    systolic: float = Form(...),
    diastolic: float = Form(...),

    total: float = Form(...),
    ldl: float = Form(...),
    hdl: float = Form(...),
    trig: float = Form(...)

):

    data_store["page3"] = [

        systolic,
        diastolic,

        total,
        ldl,
        hdl,
        trig

    ]

    return templates.TemplateResponse(
    request=request,
    name="page4.html",
    context={}
)
####################################################
# PAGE 4 -> RESULT
####################################################

@app.post("/predict", response_class=HTMLResponse)
def predict(
    request: Request,

    mmse: float = Form(...),
    functional: float = Form(...),

    memory: int = Form(...),
    behaviour: int = Form(...),

    adl: float = Form(...),

    confusion: int = Form(...),
    disorientation: int = Form(...),
    personality: int = Form(...),
    difficulty: int = Form(...),
    forgetfulness: int = Form(...)
):

    # Collect all 32 features
    features = (
        data_store["page1"] +
        data_store["page2"] +
        data_store["page3"] +
        [
            mmse,
            functional,
            memory,
            behaviour,
            adl,
            confusion,
            disorientation,
            personality,
            difficulty,
            forgetfulness
        ]
    )

    # Convert to NumPy array
    arr = np.array([features])

    # Predict probability
        
    prob = model.predict_proba(arr)[0][1]

    # Prediction threshold
    threshold = 0.45

    if prob >= threshold:
        result = "Alzheimer Detected"
    else:
        result = "No Alzheimer Detected"

    # Generate PDF
    patient = data_store["patient"]

    pdf_path = generate_report(
        patient=patient,
        prediction=result,
        probability=round(prob * 100, 2)
    )
    # Send email
    print("Calling send_email()...")

    send_email(
    patient["email"],
    patient["name"],
    pdf_path
             )


    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "result": result,
            "probability": round(prob * 100, 2)
        }
    )