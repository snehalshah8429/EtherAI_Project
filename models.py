from pydantic import BaseModel
from typing import List, Optional
import datetime

class Employee(BaseModel):
    emp_id: int
    emp_name: str
    emp_email: str
    emp_dept: str

class Attendance(BaseModel):
    emp_id: int
    date: datetime.date  # In a real application, consider using datetime.date
    status: str  