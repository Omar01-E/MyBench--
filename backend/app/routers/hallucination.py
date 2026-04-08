from fastapi import APIRouter
from app.crud import fetch_hallucination_leaderboard
from app.schemas import HallucinationEntry

router = APIRouter(prefix="/hallucination")


@router.get("/leaderboard", response_model=list[HallucinationEntry])
def get_hallucination_leaderboard():
    return fetch_hallucination_leaderboard()
