from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Company(Base):
    __tablename__ = 'companies'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

class Vacancy(Base):
    __tablename__ = 'vacancies'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    company_id = Column(Integer, ForeignKey('companies.id'), nullable=False)
    requirements = Column(Text)
    description = Column(Text)
    company = relationship('Company', back_populates='vacancies')

Company.vacancies = relationship('Vacancy', order_by=Vacancy.id, back_populates='company')

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    vacancy_id = Column(Integer, ForeignKey('vacancies.id'), nullable=False)
    company_id = Column(Integer, ForeignKey('companies.id'), nullable=False)
    vacancy = relationship('Vacancy', back_populates='tasks')
    company = relationship('Company', back_populates='tasks')

Vacancy.tasks = relationship('Task', order_by=Task.id, back_populates='vacancy')
Company.tasks = relationship('Task', order_by=Task.id, back_populates='company')

class Application(Base):
    __tablename__ = 'applications'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    vacancy_id = Column(Integer, ForeignKey('vacancies.id'), nullable=False)
    report_id = Column(Integer, ForeignKey('reports.id'), nullable=False)
    applied_at = Column(TIMESTAMP, default=datetime.utcnow)
    user = relationship('User', back_populates='applications')
    vacancy = relationship('Vacancy', back_populates='applications')
    report = relationship('Report', back_populates='applications')

User.applications = relationship('Application', order_by=Application.id, back_populates='user')
Vacancy.applications = relationship('Application', order_by=Application.id, back_populates='vacancy')

class Report(Base):
    __tablename__ = 'reports'
    id = Column(Integer, primary_key=True, index=True)
    google_doc_url = Column(String(500))
    report_generated_at = Column(TIMESTAMP, default=datetime.utcnow)
    applications = relationship('Application', order_by=Application.id, back_populates='report')