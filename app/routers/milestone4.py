from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, RiskAssessment, EarlyWarningAssessment
from app.schemas import EarlyWarningOut
from app.services.early_warning_service import generate_early_warning

router  = APIRouter(
    tags=["Milestone 4 Early Warning System"]
)

@router.post(
    "/projects/{project_id}/early-warning",
    response_model=EarlyWarningOut,
    status_code=201,
)
def create_early_warning(project_id: int, db: Session = Depends(get_db)):

    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    risk = (
        db.query(RiskAssessment)
        .filter(RiskAssessment.project_id == project_id)
        .order_by(RiskAssessment.created_at.desc(), RiskAssessment.id.desc())
        .first()
    )

    if not risk:
        raise HTTPException(status_code=400, detail="No risk assessment found for the project")

    result = generate_early_warning(risk)

    assessment = EarlyWarningAssessment(
        project_id=project_id,
        risk_assessment_id=risk.id,
        **result,
    )

    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    return assessment



@router.get(
    "/projects/{project_id}/early-warning",
    response_model=EarlyWarningOut,
)
def get_latest_early_warning(project_id: int, db: Session = Depends(get_db)):

    project = db.query(Project).filter(Project.id == project_id).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    assessment = (
        db.query(EarlyWarningAssessment)
        .filter(EarlyWarningAssessment.project_id == project_id)
        .order_by(EarlyWarningAssessment.created_at.desc(), EarlyWarningAssessment.id.desc())
        .first()
    )

    if not assessment:
        raise HTTPException(status_code=404, detail="No early warning assessment found for the project")

    return assessment

