from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

app = FastAPI()

DATABASE_URL = "mysql+pymysql://root:dbPass2026@127.0.0.1:3306/bugtracker_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)
Base = declarative_base()

class BugReportModel(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key = True, index = True)
    project_name = Column(String(100), default = "General Project")
    title = Column(String(255))
    description = Column(String(500))
    severity = Column(String(50))
    status = Column(String(50), default = "Open")

Base.metadata.create_all(bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class BugReport(BaseModel):
    project_name: str = "General Project"
    title: str
    description: str
    severity: str

@app.get("/")
def home():
    return {"status": "BugTracker API is online and running!"}

@app.post("/reports")
def create_report(report: BugReport, db: Session = Depends(get_db)):
    db_report = BugReportModel(
        project_name = report.project_name,
        title = report.title,
        description = report.description,
        severity = report.severity
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return {"message": "Bug report created successfully!", "data": db_report}

@app.get("/reports")
def get_all_reports(db: Session = Depends(get_db)):
    reports = db.query(BugReportModel).all()
    return reports