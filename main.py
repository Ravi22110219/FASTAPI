# from fastapi import FastAPI, Path, HTTPException, Query
# from pydantic import BaseModel
# from typing import List
# import json

# app = FastAPI()

# def load_data():
#     with open("patients.json", "r") as f:
#         data = json.load(f)
#         return data
# class Item(BaseModel):
#     id: int
#     name: str
#     description: str = None
#     price: float
#     tax: float = None

# items: List[Item] = []



# @app.get("/")
# def read_root():
#     return {"message": "Patient Management System API is running!"}



# @app.get("/about")
# def about():
#     return {"message": "This is a simple API for managing patient records in a healthcare system."}

# @app.get("/view")
# def view_patients():
#     data = load_data()
#     return data


# @app.get("/patient/{patient_id}")
# def get_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P001")):
#     data = load_data()
#     if patient_id in data:
#         return data[patient_id]
#     raise HTTPException(status_code=404, detail="Patient not found")


# @app.get("/sort")
# def sort_patients(sort_by: str = Query(..., description="Sort on the Basis of height, weight or bmi", example="name"), order: str = Query("asc", description="Sort order: asc or desc", example="asc")):
    
#     valid_fields = ['height', 'weight', 'bmi']

#     data = load_data()
#     if sort_by not in valid_fields:
#         raise HTTPException(status_code=400, detail="Invalid sort field")  
#     sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, ""), reverse=(order == "desc"))
#     return sorted_data




# @app.get("/items/")
# def read_items():
#     return items
# @app.get("/about/")
# def read_about():
#     return {"message": "Hellow This is Ravi K I am Just Testing FastAPI"}

# @app.post("/items/")
# def create_item(item: Item):
#     items.append(item)
#     return item 

# @app.get("/items/{item_id}")
# def read_item(item_id: int):
#     if item_id < len(items):
#         return items[item_id]
#     return {"error": "Item not found"}  

# @app.put("/items/{item_id}")
# def update_item(item_id: int, item: Item):
#     if item_id < len(items):
#         items[item_id] = item
#         return item
#     return {"error": "Item not found"}


# @app.delete("/items/{item_id}")
# def delete_item(item_id: int):
#     if item_id < len(items):
#         deleted_item = items.pop(item_id)
#         return {"message": "Item deleted", "item": deleted_item}
#     return {"error": "Item not found"}




from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Dict, Annotated, Literal, Optional
import json
import os

app = FastAPI()


# -------------------- MODEL -------------------- #
class Patient(BaseModel):
    id: Annotated[
        str,
        Field(
            ...,
            description="The ID of the patient",
            json_schema_extra={"example": "P001"},
        ),
    ]
    name: Annotated[
        str,
        Field(
            ...,
            description="The name of the patient",
            json_schema_extra={"example": "John Doe"},
        ),
    ]
    city: Annotated[
        str,
        Field(
            ...,
            description="The city of the patient",
            json_schema_extra={"example": "New York"},
        ),
    ]
    age: Annotated[
        int,
        Field(
            ...,
            gt=0,
            le=120,
            description="The age of the patient",
            json_schema_extra={"example": 30},
        ),
    ]
    gender: Annotated[
        Literal["Male", "Female", "Other"],
        Field(
            ...,
            description="The gender of the patient",
            json_schema_extra={"example": "Male"},
        ),
    ]
    height: Annotated[
        float,
        Field(
            ...,
            gt=0,
            description="The height of the patient (cm)",
            json_schema_extra={"example": 175.5},
        ),
    ]
    weight: Annotated[
        float,
        Field(
            ...,
            gt=0,
            description="The weight of the patient (kg)",
            json_schema_extra={"example": 70.0},
        ),
    ]
 
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(None, description="The name of the patient", example="John Doe")]
    city: Annotated[Optional[str], Field(None, description="The city of the patient", example="New York")]
    age: Annotated[Optional[int], Field(None, gt=0, le=120, description="The age of the patient", example=30)]
    gender: Annotated[Optional[ Literal["Male", "Female", "Other"]], Field(None, description="The gender of the patient", example="Male")]
    height: Annotated[Optional[float], Field(None, gt=0, description="The height of the patient (cm)", example=175.5)]
    weight: Annotated[Optional[float], Field(None, gt=0, description="The weight of the patient (kg)", example=70.0)]
    
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height / 100) ** 2, 2)

    @computed_field
    @property
    def verdict(self) -> str:
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        return "Obesity"


# -------------------- FILE HANDLING -------------------- #
FILE_PATH = "patients.json"


def load_data():
    if not os.path.exists(FILE_PATH):
        return {}
    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_data(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)


# -------------------- ROUTES -------------------- #
@app.get("/")
def Home():
    return {"message": "Patient Management System API is running!"}


@app.get("/about")
def about():
    return {
        "message": "This is a simple API for managing patient records in a healthcare system."
    }


@app.get("/view")
def view_patients():
    return load_data()


@app.get("/patient/{patient_id}")
def get_patient(
    patient_id: str = Path(
        ...,
        description="The ID of the patient to retrieve",
        examples=["P001"],
    )
):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get("/sort")
def sort_patients(
    sort_by: str = Query(
        ...,
        description="Sort by height, weight or bmi",
        examples=["bmi"],
    ),
    order: str = Query(
        "asc",
        description="Sort order: asc or desc",
        examples=["asc"],
    ),
):
    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail="Invalid sort field")

    data = load_data()

    # convert dict → Patient objects (for bmi calculation)
    patients = [Patient(id=k, **v) for k, v in data.items()]

    sorted_data = sorted(
        patients,
        key=lambda x: getattr(x, sort_by),
        reverse=(order == "desc"),
    )

    return [p.model_dump() for p in sorted_data]


@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(
            status_code=400, detail="Patient with this ID already exists"
        )

    data[patient.id] = patient.model_dump(exclude={"id"})

    save_data(data)

    return JSONResponse(
        status_code=201,
        content={
            "message": "Patient data inserted successfully",
            "patient_id": patient.id,
        },
    )

@app.put('/edit/{patient_id}')
def edit_patient(
    patient_id: str ,
    updated_patient: PatientUpdate
):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Update the patient data
    for field, value in updated_patient.model_dump(exclude_unset=True).items():
        data[patient_id][field] = value

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={
            "message": "Patient data updated successfully",
            "patient_id": patient_id,
        },
    )

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    del data[patient_id]

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={
            "message": "Patient data deleted successfully",
            "patient_id": patient_id,
        },
    )