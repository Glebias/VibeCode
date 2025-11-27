from sqlalchemy.orm import Session

from . import models


# CRUD operations for companies
def get_company(db: Session, company_id: int):
    return db.query(models.Company).filter(models.Company.id == company_id).first()


def get_companies(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Company).offset(skip).limit(limit).all()


def create_company(db: Session, company: models.Company):
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


# CRUD operations for users
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: models.User):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# CRUD operations for vacancies
def get_vacancy(db: Session, vacancy_id: int):
    return db.query(models.Vacancy).filter(models.Vacancy.id == vacancy_id).first()


def get_vacancies(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Vacancy).offset(skip).limit(limit).all()


def create_vacancy(db: Session, vacancy: models.Vacancy):
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)
    return vacancy


# CRUD operations for tasks
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()


def get_tasks(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Task).offset(skip).limit(limit).all()


def create_task(db: Session, task: models.Task):
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


# CRUD operations for applications
def get_application(db: Session, application_id: int):
    return (
        db.query(models.Application)
        .filter(models.Application.id == application_id)
        .first()
    )


def get_applications(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Application).offset(skip).limit(limit).all()


def create_application(db: Session, application: models.Application):
    db.add(application)
    db.commit()
    db.refresh(application)
    return application


# CRUD operations for reports
def get_report(db: Session, report_id: int):
    return db.query(models.Report).filter(models.Report.id == report_id).first()


def get_reports(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Report).offset(skip).limit(limit).all()


def create_report(db: Session, report: models.Report):
    db.add(report)
    db.commit()
    db.refresh(report)
    return report
