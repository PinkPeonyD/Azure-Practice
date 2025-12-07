from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    firstName: str = Field(..., max_length=100)
    lastName: str = Field(..., max_length=100)
    email: EmailStr


class UserRead(BaseModel):
    userId: int
    firstName: str
    lastName: str
    email: EmailStr
    applicationsCount: int

    class Config:
        from_attributes = True


class EmployerCreate(BaseModel):
    companyName: str
    email: EmailStr


class EmployerRead(BaseModel):
    employerId: int
    companyName: str
    email: EmailStr
    rating: float
    strikeCount: int
    employerStatus: str

    class Config:
        from_attributes = True


class JobPostingCreate(BaseModel):
    title: str
    description: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[float] = None
    employerId: int


class JobPostingRead(BaseModel):
    jobPostingId: int
    title: str
    description: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[float] = None
    jobPostingStatus: str
    employerId: int

    class Config:
        from_attributes = True


class ApplicationCreate(BaseModel):
    userId: int
    employerId: int
    jobPostingId: int


class ApplicationRead(BaseModel):
    applicationId: int
    applicationStatus: str
    userId: int
    employerId: int
    jobPostingId: int
    rating: Optional[float] = None

    class Config:
        from_attributes = True


class FeedbackCreate(BaseModel):
    applicationId: int
    rating: float
    comment: Optional[str] = None


class FeedbackRead(BaseModel):
    feedbackId: int
    applicationId: int
    rating: float
    comment: Optional[str] = None

    class Config:
        from_attributes = True


class EmployerFeedbackIn(BaseModel):
    employerId: int
    rating: float
    totalApplications: int


class EmployerStatusUpdate(BaseModel):
    employerId: int
    action: str  # "activate" or "deactivate"
