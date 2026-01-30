# need to make a HRMS System, where the admin can 
# Functionality 1:  Employee CRUD operations can be performed, such as, add employee by id (emp_id, emp_name, emp_email, emp_dept), delete employee by id, update employee details by id, view employee details by id, view all employees
# Functionality 2: Attendance can be marked for employees by id (emp_id, date, status), view attendance for employee by id, view all attendance records

from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
from models import Employee, Attendance
from database import session

app = FastAPI()

#Functionality 1: Employee CRUD operations
employees: Dict[int, Employee] = {}
attendances: List[Attendance] = []

#Create Employee by ID
@app.post("/employees/", response_model=Employee)
def create_employee(employee: Employee):
    if employee.emp_id in employees:
        raise HTTPException(status_code=400, detail="Employee already exists")
    employees[employee.emp_id] = employee
    return employee

#Read Employee by ID
@app.get("/employees/{emp_id}", response_model=Employee)
def read_employee(emp_id: int):
    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employees[emp_id]

#Read All Employees
@app.get("/employees/", response_model=List[Employee])
def read_all_employees():
    return list(employees.values())

#Update Employee by ID
@app.put("/employees/{emp_id}", response_model=Employee)
def update_employee(emp_id: int, emp_name: str, emp_email: str, emp_dept: str, employee: Employee):
    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    employees[emp_id] = Employee(emp_id=emp_id, emp_name=emp_name, emp_email=emp_email, emp_dept=emp_dept)
    return employees[emp_id]

#Delete Employee by ID
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):
    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    del employees[emp_id]
    return {"detail": "Employee deleted"}


#Functionality 2: Attendance operations
#Mark Attendance for Employee by ID
@app.post("/attendance/", response_model=Attendance)
def mark_attendance(attendance: Attendance):
    attendances.append(attendance)
    return attendance

#View Attendance for Employee by ID
@app.get("/attendance/{emp_id}", response_model=List[Attendance])
def view_attendance(emp_id: int):
    emp_attendance = [att for att in attendances if att.emp_id == emp_id]
    if not emp_attendance:
        raise HTTPException(status_code=404, detail="No attendance records found for this employee")
    return emp_attendance

#View Attendance for Employee by date
@app.get("/attendance/{date}", response_model=Attendance)
def view_attendance_by_date(date: str):
    for att in attendances:
        if str(att.date) == date:
            return att
    raise HTTPException(status_code=404, detail="No attendance record found for this date")

#View All Attendance Records
@app.get("/attendance/", response_model=List[Attendance])
def view_all_attendance():
    return attendances