from fastapi import FastAPI, Path , HTTPException, Query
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
 

@app.get("/sort/")
def sort_patient(sort_by : str = Query(
        ...,
        description="Sort based on height, weight, or bmi"
    ),
    order: str = Query(
        "asc",
        description="Sort order: asc or desc"
    )
):
    print("Hello")
    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort field. Choose from height, weight, bmi"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order. Choose asc or desc"
        )

    data = load_data()

    reverse_order = True if order == "desc" else False

    sorted_data = sorted(
        data.values(),
        key=lambda x: x.get(sort_by, 0),
        reverse=reverse_order
    )

    return sorted_data
    
