from fastapi import FastAPI, Path ,HTTPException
import json

app = FastAPI()

def load_data():
    with open("patients.json", "r") as f:
        data = json.load(f)
    return data

@app.get("/")
def home():
    return {"message": "Hello World in home"}

@app.get("/home")
def hello():
    return {"message": "Hello World"}

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(
    patient_id: str = Path(..., description="Id of the patient in the DB",example='P001')
):
    data = load_data()

    if patient_id in data:
        return data[patient_id]

    # return {"error": "Patient data does not exist"}
    raise HTTPException(status_code=404 , detail ='Patient not found')
 

