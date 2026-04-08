from fastapi import APIRouter, Path
from app.crud import fetch_scenarios, fetch_scenario_questions
from app.schemas import ScenarioSummary, ScenarioQuestion

router = APIRouter(prefix="/scenarios")


@router.get("/", response_model=list[ScenarioSummary])
def get_scenarios():
    return fetch_scenarios()


@router.get("/{scenario_name}/questions", response_model=list[ScenarioQuestion])
def get_scenario_questions(scenario_name: str = Path(...)):
    return fetch_scenario_questions(scenario_name)
