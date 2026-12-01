from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, RiskAssessment, SwotAnalysis, FeasibilityAssessment

from app.services.recommendation_service import generate_recommendations, generate_improvement_roadmap


router  = APIRouter(
    tags=["Milestone 3"]
)

def require_project(db: Session, project_id: int):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

def get_latest_assessments(db: Session, project_id: int):
    risk = db.query(RiskAssessment).filter(RiskAssessment.project_id == project_id).order_by(RiskAssessment.created_at.desc()).first()
    swot = db.query(SwotAnalysis).filter(SwotAnalysis.project_id == project_id).order_by(SwotAnalysis.created_at.desc()).first()
    feasibility = db.query(FeasibilityAssessment).filter(FeasibilityAssessment.project_id == project_id).order_by(FeasibilityAssessment.created_at.desc()).first()
    return risk, swot, feasibility

@router.get("/projects/{project_id}/recommendations")
def create_recommendations(project_id: int, db: Session = Depends(get_db)):
    
    project = require_project(db, project_id)
    risk, swot, feasibility = get_latest_assessments(db, project_id)

    if not risk or not swot or not feasibility:
        raise HTTPException(status_code=400, detail="Missing assessments for the project")

    recommendations = generate_recommendations(project, risk, swot, feasibility)

    return {
        "project_id": project_id,
        "status": "success",
        "message": " Strategic Recommendations generated successfully",
        "data": recommendations
    }


@router.post("/projects/{project_id}/roadmap")
def create_roadmap(project_id: int, db: Session = Depends(get_db)):
    
    project = require_project(db, project_id)
    risk, swot, feasibility = get_latest_assessments(db, project_id)

    if not risk or not swot or not feasibility:
        raise HTTPException(status_code=400, detail="Missing assessments for the project")

    recommendations = generate_recommendations(project, risk, swot, feasibility)

    mitigation = {
        "recommendations": recommendations
    }



    roadmap = generate_improvement_roadmap(project, risk, swot, feasibility, recommendations, mitigation)

    return {
        "project_id": project_id,
        "status": "success",
        "message": "Improvement Roadmap generated successfully",
        "data": roadmap
    }