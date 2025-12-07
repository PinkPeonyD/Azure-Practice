from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String

from .database import Base


class User(Base):
    __tablename__ = "User"
    __table_args__ = {"schema": "Portal"}

    userId = Column(Integer, primary_key=True, index=True)
    firstName = Column(String(100), nullable=False)
    lastName = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    applicationsCount = Column(Integer, nullable=False, default=0)


class Employer(Base):
    __tablename__ = "Employer"
    __table_args__ = {"schema": "Portal"}

    employerId = Column(Integer, primary_key=True, index=True)
    companyName = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    rating = Column(Numeric(3, 1), nullable=False, default=Decimal("0"))
    strikeCount = Column(Integer, nullable=False, default=0)
    employerStatus = Column(String(50), nullable=False, default="active")


class JobPosting(Base):
    __tablename__ = "JobPosting"
    __table_args__ = {"schema": "Portal"}

    jobPostingId = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1000))
    location = Column(String(255))
    salary = Column(Numeric(12, 2))
    jobPostingStatus = Column(String(50), nullable=False, default="open")
    employerId = Column(Integer, ForeignKey("Portal.Employer.employerId"), nullable=False)


class Application(Base):
    __tablename__ = "Application"
    __table_args__ = {"schema": "Portal"}

    applicationId = Column(Integer, primary_key=True, index=True)
    applicationDateTime = Column(DateTime, default=datetime.utcnow, nullable=False)
    applicationStatus = Column(String(50), nullable=False, default="submitted")
    userId = Column(Integer, ForeignKey("Portal.User.userId"), nullable=False)
    employerId = Column(Integer, ForeignKey("Portal.Employer.employerId"), nullable=False)
    jobPostingId = Column(Integer, ForeignKey("Portal.JobPosting.jobPostingId"), nullable=False)
    rating = Column(Numeric(3, 1))


class Feedback(Base):
    __tablename__ = "Feedback"
    __table_args__ = {"schema": "Portal"}

    feedbackId = Column(Integer, primary_key=True, index=True)
    applicationId = Column(Integer, ForeignKey("Portal.Application.applicationId"), nullable=False)
    rating = Column(Numeric(3, 1), nullable=False)
    comment = Column(String(1000))
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
