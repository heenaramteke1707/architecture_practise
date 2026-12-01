from fastapi import FastAPI

app = FastAPI(
    title="Employee Leave Tracker API",
    description="A starter API for the Platform Engineer assignment.",
    version="1.0.0",
)

EMPLOYEES = [
    {"id": 101, "name": "Asha Mehta", "department": "Engineering"},
    {"id": 102, "name": "Rohan Kulkarni", "department": "Platform"},
    {"id": 103, "name": "Neha Shah", "department": "HR"},
]


LEAVES = [
    {"id": 1, "employee_id": 101, "type": "Annual Leave", "days": 2, "status": "Approved"},
    {"id": 2, "employee_id": 102, "type": "Sick Leave", "days": 1, "status": "Pending"},
    {"id": 3, "employee_id": 103, "type": "Annual Leave", "days": 4, "status": "Approved"},
]


@app.get("/")
def home():
    return {"message": "Welcome to the Employee Leave Tracker API", "service": "leave-tracker"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/version")
def version():
    return {"version": app.version}


@app.get("/employees")
def get_employees():
    return EMPLOYEES


@app.get("/leaves")
def get_leaves():
    return LEAVES
