from fastapi import APIRouter
from app.schemas import InfoData, UpcomingModel

router = APIRouter()


@router.get("/info", response_model=InfoData, summary="Information page data")
async def get_info():
    return InfoData(
        repo_url="https://github.com/omar/OmarBench",
        repo_structure=(
            "OmarBench/\n"
            "├── Dataset/               # JSON files with benchmark scenarios\n"
            "│   ├── Dataset.md         # Dataset structure and format documentation\n"
            "│   └── [scenario files...]# JSON files per task category\n"
            "├── Hallucination_Dataset/ # JSON files for hallucination detection\n"
            "│   ├── Dataset.md\n"
            "│   └── [scenario files...]\n"
            "├── ETHICS.md              # Ethics statement and responsible use guidelines\n"
            "└── README.md"
        ),
        upcoming_models=[
            UpcomingModel(name="Gemini 2.0 Flash", url="https://ai.google.dev/"),
            UpcomingModel(name="Claude 3.7 Sonnet", url="https://www.anthropic.com/claude"),
            UpcomingModel(name="GPT-5", url="https://openai.com/"),
        ],
    )
