from fastapi import APIRouter
from app.schemas import LandingInfo

router = APIRouter()


@router.get("/", response_model=LandingInfo, summary="Landing page info")
def get_landing():
    return LandingInfo(
        title="OmarBench",
        description=(
            "A rigorous benchmark designed by Omar for evaluating LLMs on real-world tasks "
            "spanning Code Generation, Logical Reasoning, Math Problems, and Language Understanding. "
            "Compare leading models side-by-side with fine-grained difficulty and category filtering."
        ),
        images=[],
        links=[
            "https://github.com/omar/OmarBench",
        ],
        announcement_title="Benchmark Components:",
        part1_title="Part I: Core Tasks",
        part2_title="Part II: Hallucination Detection",
        part1_description=(
            "- Evaluates LLMs across 4 task categories with 30 unique challenge scenarios "
            "containing 240 questions in total, spanning Easy, Medium, and Hard difficulty."
        ),
        part2_description=(
            "- Tests models on detecting factual and abstract hallucinations "
            "across 40 curated scenarios with 40 questions in total."
        ),
        evaluation_note=(
            "Evaluation Note: Models are evaluated automatically using the [OmarBench Evaluator]. "
            "Developed by Omar."
        ),
    )
