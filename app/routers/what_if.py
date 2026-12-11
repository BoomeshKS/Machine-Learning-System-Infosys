from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, RiskAssessment
from app.schemas import WhatIfScenarioInput
from app.services.what_if_service import simulate_scenario

router = APIRouter(
    tags=["What-If Scenario Simulation"]
)

@router.post("/projects/{project_id}/what-if-simulation")
def run_what_if_simulation(
    project_id: int,
    scenario_input: WhatIfScenarioInput,
    db: Session = Depends(get_db)
):
    project = db.get(Project, project_id)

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

    changes = scenario_input.model_dump(exclude_unset=True)

    if not any(value is not None for value in changes.values()):
        raise HTTPException(status_code=400, detail="No changes provided for the simulation")

    try:
        result = simulate_scenario(
            original_data=risk.input_data,
            changes=changes
        )
        return {
            "project_id": project_id,
            "project_name": project.name,
            "simulation": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

