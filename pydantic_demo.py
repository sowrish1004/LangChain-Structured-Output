from pydantic import BaseModel, Field
from typing import Optional

class Student(BaseModel):

    name: str = 'sowrish'
    age: Optional[int] = None
    cgpa: float = Field(gt=0, lt=10, description="Decimal Value representing the cgpa of the student")

new_student = { 
    'name': 'rajiv',
    'age': 356,
    'cgpa': 5
   
}

student = Student(**new_student)

student_dict = dict(student)

print(student_dict)