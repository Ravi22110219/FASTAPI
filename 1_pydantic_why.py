from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(..., description="The name of the patient", example=["Ravi k"])]   
    age: int
    weight: float = Field(..., gt=0, le=120, description="Weight must be a positive number")
    email: EmailStr
    height: Optional[float] = Field(None, gt=0, le=2.5, description="Height must be a positive number")
    linkedin_url: AnyUrl
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_info: Dict[str, str]

class Address(BaseModel):
    street: str
    city: str
    state: str
    pin_code: str

class Patient(BaseModel):
    name: str
    gender:str
    age:int
    address:Address
address_dict = {'street': '123 Main St', 'city': 'Anytown', 'state': 'CA', 'pin_code': '12345'}

address1 = Address(**address_dict)



patient_info = {'name': 'Ravi k','gender':'Male', 'age': 30, 'address': address1}

patient1 = Patient(**patient_info)

temp = patient1.model_dump_json(exclude={'address': {'pin_code'}})

print(patient1.name)
print(patient1.gender)
print(patient1.age)
print(patient1.address.pin_code)
print(temp)
print(type(temp))

#     @field_validator('email')

#     @classmethod
#     def validate_email(cls, value):

#         valid_domains = ["hdfc.com", "icici.com"]
#         domain = value.split('@')[-1]
#         if domain not in valid_domains:
#             raise ValueError(f"Email domain must be one of the following: {', '.join(valid_domains)}")
#         return value
    
#     @field_validator('name')
#     @classmethod
#     def validate_name(cls, value):
#         if not value.strip():
#             raise ValueError("Name cannot be empty")
#         return value.upper()

#     @model_validator(mode="after")

#     def validate_patient(cls, model):
#         if model.age > 60 and 'emergency_contact' not in model.contact_info:
#             raise ValueError("Age cannot be greater than 60")
#         return model
#     @computed_field
#     @property
#     def bmi(self) -> Optional[float]:
#         if self.height and self.weight:
#             bmi = round(self.weight / (self.height ** 2), 2)
#             return bmi
#         return None

# def insert_patient_data(patient: Patient):
#     print(patient.name)
#     print(patient.age)
#     print(patient.weight)
#     print(patient.married)
#     print(patient.allergies)
#     print(patient.contact_info)
#     print(patient.email)
#     print(patient.linkedin_url)
#     print(f"Patient BMI: {patient.bmi}")

#     print("Patient data inserted successfully")

# patient_info = {'name': 'Ravi k', 'age': 30,'height': 1.75, 'weight': 70.5, 'email': 'ravi@hdfc.com', 'linkedin_url': 'https://www.linkedin.com/in/ravi-k', 'contact_info': {'phone': '123-456-7890'}, 'emergency_contact': '987-654-3210'}
# patient1 = Patient(**patient_info)
# insert_patient_data(patient1)


# def insert_patient_data(name, age):

#     print(name)
#     print(age)
#     print("Patient data inserted successfully")

# insert_patient_data("Ravi k","thirty")


# def insert_patient_data(name: str, age: int):
#     if age < 0:
#         raise ValueError("Invalid input: Age cannot be negative")
    
#     if type(name)==str and type(age)==int:

#       print(name)
#       print(age)
#       print("Patient data inserted successfully")
#     else:
#         raise ValueError("Invalid input: Name must be a string and age must be an integer")

# insert_patient_data("Ravi k",30)