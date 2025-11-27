from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from . import crud, models
from .database import SessionLocal, engine

# Database setup
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic models for request/response
class CompanyCreate(BaseModel):
    name: str

class CompanyResponse(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    name: str

class UserResponse(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class VacancyCreate(BaseModel):
    title: str
    company_id: int
    requirements: str = None
    description: str = None

class VacancyResponse(BaseModel):
    id: int
    title: str
    company_id: int
    requirements: str = None
    description: str = None
    class Config:
        orm_mode = True

class TaskCreate(BaseModel):
    title: str
    description: str
    vacancy_id: int
    company_id: int

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    vacancy_id: int
    company_id: int
    class Config:
        orm_mode = True

class ApplicationCreate(BaseModel):
    user_id: int
    vacancy_id: int
    report_id: int

class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    vacancy_id: int
    report_id: int
    applied_at: str
    class Config:
        orm_mode = True

class ReportCreate(BaseModel):
    google_doc_url: str

class ReportResponse(BaseModel):
    id: int
    google_doc_url: str
    report_generated_at: str
    class Config:
        orm_mode = True

# Companies endpoints
@app.post("/companies/", response_model=CompanyResponse)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    db_company = models.Company(name=company.name)
    return crud.create_company(db=db, company=db_company)

@app.get("/companies/", response_model=List[CompanyResponse])
def read_companies(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    companies = crud.get_companies(db, skip=skip, limit=limit)
    return companies

@app.get("/companies/{company_id}", response_model=CompanyResponse)
def read_company(company_id: int, db: Session = Depends(get_db)):
    db_company = crud.get_company(db, company_id=company_id)
    if db_company is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return db_company

# Users endpoints
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(name=user.name)
    return crud.create_user(db=db, user=db_user)

@app.get("/users/", response_model=List[UserResponse])
def read_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@app.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# Vacancies endpoints
@app.post("/vacancies/", response_model=VacancyResponse)
def create_vacancy(vacancy: VacancyCreate, db: Session = Depends(get_db)):
    db_vacancy = models.Vacancy(
        title=vacancy.title,
        company_id=vacancy.company_id,
        requirements=vacancy.requirements,
        description=vacancy.description
    )
    return crud.create_vacancy(db=db, vacancy=db_vacancy)

@app.get("/vacancies/", response_model=List[VacancyResponse])
def read_vacancies(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    vacancies = crud.get_vacancies(db, skip=skip, limit=limit)
    return vacancies

@app.get("/vacancies/{vacancy_id}", response_model=VacancyResponse)
def read_vacancy(vacancy_id: int, db: Session = Depends(get_db)):
    db_vacancy = crud.get_vacancy(db, vacancy_id=vacancy_id)
    if db_vacancy is None:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return db_vacancy

# Tasks endpoints
@app.post("/tasks/", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = models.Task(
        title=task.title,
        description=task.description,
        vacancy_id=task.vacancy_id,
        company_id=task.company_id
    )
    return crud.create_task(db=db, task=db_task)

@app.get("/tasks/", response_model=List[TaskResponse])
def read_tasks(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    tasks = crud.get_tasks(db, skip=skip, limit=limit)
    return tasks

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def read_task(task_id: int, db: Session = Depends(get_db)):
    db_task = crud.get_task(db, task_id=task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

# Applications endpoints
@app.post("/applications/", response_model=ApplicationResponse)
def create_application(application: ApplicationCreate, db: Session = Depends(get_db)):
    db_application = models.Application(
        user_id=application.user_id,
        vacancy_id=application.vacancy_id,
        report_id=application.report_id
    )
    return crud.create_application(db=db, application=db_application)

@app.get("/applications/", response_model=List[ApplicationResponse])
def read_applications(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    applications = crud.get_applications(db, skip=skip, limit=limit)
    return applications

@app.get("/applications/{application_id}", response_model=ApplicationResponse)
def read_application(application_id: int, db: Session = Depends(get_db)):
    db_application = crud.get_application(db, application_id=application_id)
    if db_application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_application

# Reports endpoints
@app.post("/reports/", response_model=ReportResponse)
def create_report(report: ReportCreate, db: Session = Depends(get_db)):
    db_report = models.Report(google_doc_url=report.google_doc_url)
    return crud.create_report(db=db, report=db_report)

@app.get("/reports/", response_model=List[ReportResponse])
def read_reports(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    reports = crud.get_reports(db, skip=skip, limit=limit)
    return reports

@app.get("/reports/{report_id}", response_model=ReportResponse)
def read_report(report_id: int, db: Session = Depends(get_db)):
    db_report = crud.get_report(db, report_id=report_id)
    if db_report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    return db_report

# Stub endpoints
@app.post("/send_message/")
def send_message(user_id: int, message: str):
    # Stub implementation
    return {"status": "Message sent", "user_id": user_id, "message": message}

@app.post("/submit_code/")
def submit_code(code: str):
    # Stub implementation
    return {"status": "Code submitted", "code": code}