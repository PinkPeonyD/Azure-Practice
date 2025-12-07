from datetime import datetime
from decimal import Decimal
from typing import Optional

import httpx
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import models, schemas
from .database import Base, engine, get_db

app = FastAPI(title="Job Portal API")



@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/users", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    user = models.User(**payload.model_dump(), applicationsCount=0)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    db.refresh(user)
    return user


@app.get("/users/{user_id}", response_model=schemas.UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/applications", response_model=schemas.ApplicationRead, status_code=status.HTTP_201_CREATED)
def create_application(payload: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    app_row = models.Application(
        applicationDateTime=datetime.utcnow(),
        applicationStatus="submitted",
        **payload.model_dump(),
    )
    db.add(app_row)
    db.execute(
        update(models.User)
        .where(models.User.userId == payload.userId)
        .values(applicationsCount=models.User.applicationsCount + 1)
    )
    db.commit()
    db.refresh(app_row)
    return app_row


@app.post("/feedback", response_model=schemas.FeedbackRead, status_code=status.HTTP_201_CREATED)
def add_feedback(payload: schemas.FeedbackCreate, db: Session = Depends(get_db)):
    fb = models.Feedback(
        **payload.model_dump(),
        timestamp=datetime.utcnow(),
    )
    db.add(fb)
    db.execute(
        update(models.Application)
        .where(models.Application.applicationId == payload.applicationId)
        .values(rating=Decimal(str(payload.rating)))
    )
    db.commit()
    db.refresh(fb)
    return fb


@app.post("/employers", response_model=schemas.EmployerRead, status_code=status.HTTP_201_CREATED)
def create_employer(payload: schemas.EmployerCreate, db: Session = Depends(get_db)):
    employer = models.Employer(
        **payload.model_dump(), rating=Decimal("0"), strikeCount=0, employerStatus="active"
    )
    db.add(employer)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Employer email already exists")
    db.refresh(employer)
    return employer


@app.get("/employers/{employer_id}", response_model=schemas.EmployerRead)
def get_employer(employer_id: int, db: Session = Depends(get_db)):
    employer = db.get(models.Employer, employer_id)
    if not employer:
        raise HTTPException(status_code=404, detail="Employer not found")
    return employer


@app.post("/job-postings", response_model=schemas.JobPostingRead, status_code=status.HTTP_201_CREATED)
def create_job_posting(payload: schemas.JobPostingCreate, db: Session = Depends(get_db)):
    job = models.JobPosting(**payload.model_dump(), jobPostingStatus="open")
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


@app.post("/employer-feedback", response_model=schemas.EmployerRead)
def handle_employer_feedback(payload: schemas.EmployerFeedbackIn, db: Session = Depends(get_db)):
    employer = db.get(models.Employer, payload.employerId)
    if not employer:
        raise HTTPException(status_code=404, detail="Employer not found")

    total_apps = max(payload.totalApplications, 1)
    new_rating = (Decimal(str(payload.rating)) + (employer.rating or Decimal("0")) * (total_apps - 1)) / Decimal(
        str(total_apps)
    )
    employer.rating = new_rating

    if payload.rating < 2:
        employer.strikeCount = (employer.strikeCount or 0) + 1
        if employer.strikeCount >= 5:
            employer.employerStatus = "deactivated"

    db.commit()
    db.refresh(employer)
    return employer


@app.post("/employer-status", response_model=schemas.EmployerRead)
def update_employer_status(payload: schemas.EmployerStatusUpdate, db: Session = Depends(get_db)):
    employer = db.get(models.Employer, payload.employerId)
    if not employer:
        raise HTTPException(status_code=404, detail="Employer not found")

    if payload.action == "deactivate":
        if employer.employerStatus == "reactivated":
            employer.employerStatus = "dead"
        elif employer.employerStatus == "active":
            employer.employerStatus = "deactivated"
    elif payload.action == "activate":
        if employer.employerStatus == "deactivated":
            employer.employerStatus = "reactivated"
    else:
        raise HTTPException(status_code=400, detail="action must be 'activate' or 'deactivate'")

    db.commit()
    db.refresh(employer)
    return employer


async def forward_feedback_to_employer_service(
    url: str,
    data: dict,
    timeout: float = 5.0,
) -> Optional[int]:
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.post(url, json=data)
            return resp.status_code
    except httpx.HTTPError:
        return None
