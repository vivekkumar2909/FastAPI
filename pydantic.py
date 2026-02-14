from pydantic import BaseModel


class Patient(BaseModel):
    name: str
    age: int


data = {"name": "Vivek", "age": 30}


def patient_insert(patient: Patient):
    print(patient.name)
    print(patient.age)


patient1 = Patient(**data)
patient_insert(patient1)
