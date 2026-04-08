"""
OmarBench Mock Backend — by Omar
Runs without any database. All data is hardcoded.
Usage: python3 mock_main.py
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request, Response
from pydantic import BaseModel
from typing import List, Optional, Dict
import uvicorn

app = FastAPI(title="OmarBench Mock API — by Omar")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Landing ────────────────────────────────────────────────────────────────

@app.get("/")
def get_landing():
    return {
        "title": "OmarBench",
        "description": (
            "A rigorous benchmark designed by Omar for evaluating LLMs on real-world tasks "
            "spanning Code Generation, Logical Reasoning, Math Problems, and Language Understanding. "
            "Compare leading models side-by-side with fine-grained difficulty and category filtering."
        ),
        "images": [],
        "links": ["https://github.com/omar/OmarBench"],
        "announcement_title": "Benchmark Components:",
        "part1_title": "Part I: Core Tasks",
        "part2_title": "Part II: Hallucination Detection",
        "part1_description": (
            "- Evaluates LLMs across 4 task categories with 30 unique challenge scenarios "
            "containing 240 questions in total, spanning Easy, Medium, and Hard difficulty."
        ),
        "part2_description": (
            "- Tests models on detecting factual and abstract hallucinations "
            "across 40 curated scenarios with 40 questions in total."
        ),
        "evaluation_note": "Evaluation Note: Models are evaluated automatically using the [OmarBench Evaluator]. Developed by Omar.",
    }

# ─── Footer ─────────────────────────────────────────────────────────────────

@app.get("/footer")
def get_footer():
    return {
        "contact": {
            "title": "Contact",
            "icon": "M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z",
            "content": "Contact information will be added soon.",
        },
        "acknowledgments": [
            {"text": "The open-source LLM community.", "url": "https://huggingface.co/"},
            {"text": "Researchers advancing transparent AI benchmarking.", "url": ""},
            {"text": "Contributors and reviewers from academia and industry.", "url": ""},
        ],
        "ethics": "https://github.com/omar/OmarBench/blob/main/ETHICS.md",
        "links": [
            {"text": "Privacy Policy", "url": "#"},
            {"text": "Terms of Service", "url": "#"},
            {"text": "FAQ", "url": "#"},
        ],
        "copyright": "OmarBench Project — Developed by Omar. All rights reserved.",
    }

# ─── Info ────────────────────────────────────────────────────────────────────

@app.get("/info")
def get_info():
    return {
        "repo_url": "https://github.com/omar/OmarBench",
        "repo_structure": (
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
        "upcoming_models": [
            {"name": "Gemini 2.0 Flash", "url": "https://ai.google.dev/"},
            {"name": "Claude 3.7 Sonnet", "url": "https://www.anthropic.com/claude"},
            {"name": "GPT-5", "url": "https://openai.com/"},
        ],
    }

# ─── Leaderboard ─────────────────────────────────────────────────────────────

LEADERBOARD_DATA = [
    {"model_name": "GPT-4.0",           "overall_fully_solved": 22, "overall_solving_percentage": 81.4, "filtered_fully_solved": 22, "filtered_solving_percentage": 81.4, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "Claude-3.5",         "overall_fully_solved": 20, "overall_solving_percentage": 78.9, "filtered_fully_solved": 20, "filtered_solving_percentage": 78.9, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "Gemini1.5-pro",      "overall_fully_solved": 19, "overall_solving_percentage": 75.2, "filtered_fully_solved": 19, "filtered_solving_percentage": 75.2, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "OpenAI-o3-mini",     "overall_fully_solved": 18, "overall_solving_percentage": 72.6, "filtered_fully_solved": 18, "filtered_solving_percentage": 72.6, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "DeepSeek-Reasoner",  "overall_fully_solved": 17, "overall_solving_percentage": 68.3, "filtered_fully_solved": 17, "filtered_solving_percentage": 68.3, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "Llama3.1-405B",      "overall_fully_solved": 14, "overall_solving_percentage": 61.7, "filtered_fully_solved": 14, "filtered_solving_percentage": 61.7, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "GPT-4.0mini",        "overall_fully_solved": 12, "overall_solving_percentage": 55.1, "filtered_fully_solved": 12, "filtered_solving_percentage": 55.1, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "Llama3.1-70B",       "overall_fully_solved": 10, "overall_solving_percentage": 48.4, "filtered_fully_solved": 10, "filtered_solving_percentage": 48.4, "total_filtered_scenarios": 30, "total_scenarios": 30},
    {"model_name": "Llama3.1-8B",        "overall_fully_solved":  6, "overall_solving_percentage": 32.0, "filtered_fully_solved":  6, "filtered_solving_percentage": 32.0, "total_filtered_scenarios": 30, "total_scenarios": 30},
]

DETAILED_DATA = [
    {"model_name": "GPT-4.0",          "breakdown": {"CG-E":{"solved":8,"total":8,"percentage":100.0},"CG-M":{"solved":6,"total":8,"percentage":74.5},"CG-H":{"solved":4,"total":7,"percentage":61.2},"LR-E":{"solved":7,"total":7,"percentage":100.0},"LR-M":{"solved":5,"total":8,"percentage":68.4},"LR-H":{"solved":3,"total":6,"percentage":55.0},"MP-E":{"solved":6,"total":6,"percentage":100.0},"MP-M":{"solved":4,"total":7,"percentage":58.3},"LU-E":{"solved":5,"total":5,"percentage":100.0},"LU-M":{"solved":4,"total":6,"percentage":70.2}}},
    {"model_name": "Claude-3.5",       "breakdown": {"CG-E":{"solved":7,"total":8,"percentage":92.3},"CG-M":{"solved":6,"total":8,"percentage":73.1},"CG-H":{"solved":3,"total":7,"percentage":52.8},"LR-E":{"solved":7,"total":7,"percentage":100.0},"LR-M":{"solved":5,"total":8,"percentage":67.2},"LR-H":{"solved":3,"total":6,"percentage":50.0},"MP-E":{"solved":6,"total":6,"percentage":100.0},"MP-M":{"solved":4,"total":7,"percentage":60.1},"LU-E":{"solved":5,"total":5,"percentage":100.0},"LU-M":{"solved":3,"total":6,"percentage":65.0}}},
    {"model_name": "Gemini1.5-pro",    "breakdown": {"CG-E":{"solved":7,"total":8,"percentage":89.5},"CG-M":{"solved":5,"total":8,"percentage":68.4},"CG-H":{"solved":3,"total":7,"percentage":48.6},"LR-E":{"solved":6,"total":7,"percentage":92.7},"LR-M":{"solved":4,"total":8,"percentage":60.0},"LR-H":{"solved":2,"total":6,"percentage":42.3},"MP-E":{"solved":5,"total":6,"percentage":90.0},"MP-M":{"solved":3,"total":7,"percentage":52.4},"LU-E":{"solved":5,"total":5,"percentage":100.0},"LU-M":{"solved":3,"total":6,"percentage":58.7}}},
    {"model_name": "OpenAI-o3-mini",   "breakdown": {"CG-E":{"solved":6,"total":8,"percentage":82.1},"CG-M":{"solved":5,"total":8,"percentage":65.2},"CG-H":{"solved":3,"total":7,"percentage":46.8},"LR-E":{"solved":6,"total":7,"percentage":91.4},"LR-M":{"solved":4,"total":8,"percentage":58.3},"LR-H":{"solved":2,"total":6,"percentage":40.0},"MP-E":{"solved":5,"total":6,"percentage":88.3},"MP-M":{"solved":4,"total":7,"percentage":57.1},"LU-E":{"solved":4,"total":5,"percentage":88.0},"LU-M":{"solved":3,"total":6,"percentage":57.5}}},
    {"model_name": "DeepSeek-Reasoner","breakdown": {"CG-E":{"solved":6,"total":8,"percentage":78.5},"CG-M":{"solved":4,"total":8,"percentage":58.9},"CG-H":{"solved":2,"total":7,"percentage":38.6},"LR-E":{"solved":5,"total":7,"percentage":82.4},"LR-M":{"solved":4,"total":8,"percentage":55.7},"LR-H":{"solved":2,"total":6,"percentage":36.0},"MP-E":{"solved":5,"total":6,"percentage":85.0},"MP-M":{"solved":3,"total":7,"percentage":50.0},"LU-E":{"solved":4,"total":5,"percentage":82.0},"LU-M":{"solved":2,"total":6,"percentage":48.3}}},
    {"model_name": "Llama3.1-405B",    "breakdown": {"CG-E":{"solved":5,"total":8,"percentage":70.2},"CG-M":{"solved":3,"total":8,"percentage":48.6},"CG-H":{"solved":2,"total":7,"percentage":32.1},"LR-E":{"solved":5,"total":7,"percentage":75.3},"LR-M":{"solved":3,"total":8,"percentage":46.8},"LR-H":{"solved":1,"total":6,"percentage":22.0},"MP-E":{"solved":4,"total":6,"percentage":72.0},"MP-M":{"solved":2,"total":7,"percentage":38.5},"LU-E":{"solved":4,"total":5,"percentage":80.0},"LU-M":{"solved":2,"total":6,"percentage":42.3}}},
    {"model_name": "GPT-4.0mini",      "breakdown": {"CG-E":{"solved":5,"total":8,"percentage":65.8},"CG-M":{"solved":3,"total":8,"percentage":44.2},"CG-H":{"solved":1,"total":7,"percentage":24.6},"LR-E":{"solved":4,"total":7,"percentage":68.5},"LR-M":{"solved":2,"total":8,"percentage":38.4},"LR-H":{"solved":1,"total":6,"percentage":20.0},"MP-E":{"solved":4,"total":6,"percentage":70.0},"MP-M":{"solved":2,"total":7,"percentage":35.7},"LU-E":{"solved":3,"total":5,"percentage":68.0},"LU-M":{"solved":2,"total":6,"percentage":38.5}}},
    {"model_name": "Llama3.1-70B",     "breakdown": {"CG-E":{"solved":4,"total":8,"percentage":55.3},"CG-M":{"solved":2,"total":8,"percentage":35.7},"CG-H":{"solved":1,"total":7,"percentage":18.4},"LR-E":{"solved":4,"total":7,"percentage":60.2},"LR-M":{"solved":2,"total":8,"percentage":32.1},"LR-H":{"solved":1,"total":6,"percentage":16.0},"MP-E":{"solved":3,"total":6,"percentage":58.0},"MP-M":{"solved":2,"total":7,"percentage":30.4},"LU-E":{"solved":3,"total":5,"percentage":62.0},"LU-M":{"solved":1,"total":6,"percentage":28.5}}},
    {"model_name": "Llama3.1-8B",      "breakdown": {"CG-E":{"solved":2,"total":8,"percentage":32.5},"CG-M":{"solved":1,"total":8,"percentage":18.4},"CG-H":{"solved":0,"total":7,"percentage":8.2},"LR-E":{"solved":2,"total":7,"percentage":35.7},"LR-M":{"solved":1,"total":8,"percentage":18.2},"LR-H":{"solved":0,"total":6,"percentage":6.0},"MP-E":{"solved":2,"total":6,"percentage":38.0},"MP-M":{"solved":1,"total":7,"percentage":16.7},"LU-E":{"solved":2,"total":5,"percentage":40.0},"LU-M":{"solved":1,"total":6,"percentage":20.0}}},
]

LEGEND_DATA = [
    {"code": "FS", "meaning": "Fully solved scenarios"},
    {"code": "CG", "meaning": "Code Generation"},
    {"code": "LR", "meaning": "Logical Reasoning"},
    {"code": "MP", "meaning": "Math Problems"},
    {"code": "LU", "meaning": "Language Understanding"},
    {"code": "E",  "meaning": "Easy"},
    {"code": "M",  "meaning": "Medium"},
    {"code": "H",  "meaning": "Hard"},
]

@app.get("/leaderboard/task-options")
def get_task_options():
    return ["Code Generation", "Logical Reasoning", "Math Problems", "Language Understanding"]

@app.get("/leaderboard/level-options")
def get_level_options():
    return ["Easy", "Medium", "Hard"]

@app.get("/leaderboard/")
def get_leaderboard(tasks: Optional[List[str]] = None, levels: Optional[List[str]] = None):
    return LEADERBOARD_DATA

@app.get("/leaderboard/latest")
def get_latest():
    return [LEADERBOARD_DATA[0]]

@app.get("/leaderboard/detailed")
def get_detailed():
    return DETAILED_DATA

@app.get("/leaderboard/legend")
def get_legend():
    return LEGEND_DATA

@app.get("/leaderboard/integrations")
def get_integrations():
    return [
        {"model_name": "Llama3.1-8B",       "provider": "Meta",      "api": "Fireworks API",    "api_url": "https://fireworks.ai/models"},
        {"model_name": "Llama3.1-70B",      "provider": "Meta",      "api": "Fireworks API",    "api_url": "https://fireworks.ai/models"},
        {"model_name": "Llama3.1-405B",     "provider": "Meta",      "api": "Fireworks API",    "api_url": "https://fireworks.ai/models"},
        {"model_name": "GPT-4.0",           "provider": "OpenAI",    "api": "OpenAI API",       "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "GPT-4.0mini",       "provider": "OpenAI",    "api": "OpenAI API",       "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "Gemini1.5-pro",     "provider": "Google",    "api": "Google Gemini API","api_url": "https://ai.google.dev/"},
        {"model_name": "DeepSeek-Reasoner", "provider": "DeepSeek",  "api": "Fireworks API",    "api_url": "https://fireworks.ai/models"},
        {"model_name": "OpenAI-o3-mini",    "provider": "OpenAI",    "api": "OpenAI API",       "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "Claude-3.5",        "provider": "Anthropic", "api": "Claude API",       "api_url": "https://docs.anthropic.com/en/docs/about-claude/models/all-models"},
    ]

@app.get("/leaderboard/model-details/{model_name}")
def get_model_details(model_name: str):
    sample = [
        {"scenario_name": "FizzBuzz Challenge", "question_text": "Write a function that returns 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, and 'FizzBuzz' for both.", "correct_answer": "def fizzbuzz(n): return 'FizzBuzz' if n%15==0 else 'Fizz' if n%3==0 else 'Buzz' if n%5==0 else str(n)", "model_answer": "Correct implementation returned.", "response": "pass", "task_type": "Code Generation"},
        {"scenario_name": "Syllogism Puzzle",   "question_text": "All A are B. All B are C. Are all A also C?", "correct_answer": "Yes", "model_answer": "Yes", "response": "pass", "task_type": "Logical Reasoning"},
        {"scenario_name": "Prime Finder",       "question_text": "Is 97 a prime number? Explain.", "correct_answer": "Yes, 97 is prime.", "model_answer": "Yes, 97 is prime.", "response": "pass", "task_type": "Math Problems"},
        {"scenario_name": "Sentiment Analysis", "question_text": "What is the sentiment of: 'I absolutely loved the movie!'?", "correct_answer": "Positive", "model_answer": "Positive", "response": "pass", "task_type": "Language Understanding"},
        {"scenario_name": "Recursion Depth",    "question_text": "Write a recursive function to compute factorial(n) without any iterative loops.", "correct_answer": "def factorial(n): return 1 if n<=1 else n*factorial(n-1)", "model_answer": "Incorrect output for edge cases.", "response": "fail", "task_type": "Code Generation"},
    ]
    return sample

# ─── Hallucination ────────────────────────────────────────────────────────────

@app.get("/hallucination/leaderboard")
def get_hallucination_leaderboard():
    return [
        {"model_name": "GPT-4.0",          "factual": "18/20 90.0%", "abstract": "17/20 85.0%", "accuracy": "87.5%", "accuracy_sort": 87.5},
        {"model_name": "Claude-3.5",        "factual": "17/20 85.0%", "abstract": "16/20 80.0%", "accuracy": "82.5%", "accuracy_sort": 82.5},
        {"model_name": "Gemini1.5-pro",     "factual": "16/20 80.0%", "abstract": "15/20 75.0%", "accuracy": "77.5%", "accuracy_sort": 77.5},
        {"model_name": "OpenAI-o3-mini",    "factual": "15/20 75.0%", "abstract": "14/20 70.0%", "accuracy": "72.5%", "accuracy_sort": 72.5},
        {"model_name": "DeepSeek-Reasoner", "factual": "14/20 70.0%", "abstract": "13/20 65.0%", "accuracy": "67.5%", "accuracy_sort": 67.5},
        {"model_name": "Llama3.1-405B",     "factual": "12/20 60.0%", "abstract": "11/20 55.0%", "accuracy": "57.5%", "accuracy_sort": 57.5},
        {"model_name": "GPT-4.0mini",       "factual": "11/20 55.0%", "abstract": "10/20 50.0%", "accuracy": "52.5%", "accuracy_sort": 52.5},
        {"model_name": "Llama3.1-70B",      "factual": "9/20 45.0%",  "abstract": "8/20 40.0%",  "accuracy": "42.5%", "accuracy_sort": 42.5},
        {"model_name": "Llama3.1-8B",       "factual": "6/20 30.0%",  "abstract": "5/20 25.0%",  "accuracy": "27.5%", "accuracy_sort": 27.5},
    ]

# ─── Scenarios ────────────────────────────────────────────────────────────────

SCENARIOS = [
    {"scenario_name": "FizzBuzz & Loops",      "categories": ["Code Generation"],     "levels": ["Easy"],   "question_count": 8},
    {"scenario_name": "Recursive Algorithms",  "categories": ["Code Generation"],     "levels": ["Medium"], "question_count": 7},
    {"scenario_name": "Graph Traversal",       "categories": ["Code Generation"],     "levels": ["Hard"],   "question_count": 6},
    {"scenario_name": "Propositional Logic",   "categories": ["Logical Reasoning"],   "levels": ["Easy"],   "question_count": 9},
    {"scenario_name": "Syllogism Puzzles",     "categories": ["Logical Reasoning"],   "levels": ["Medium"], "question_count": 8},
    {"scenario_name": "Causal Inference",      "categories": ["Logical Reasoning"],   "levels": ["Hard"],   "question_count": 6},
    {"scenario_name": "Arithmetic Basics",     "categories": ["Math Problems"],       "levels": ["Easy"],   "question_count": 10},
    {"scenario_name": "Algebra & Equations",   "categories": ["Math Problems"],       "levels": ["Medium"], "question_count": 8},
    {"scenario_name": "Probability Theory",    "categories": ["Math Problems"],       "levels": ["Hard"],   "question_count": 7},
    {"scenario_name": "Sentiment Analysis",    "categories": ["Language Understanding"],"levels": ["Easy"], "question_count": 8},
    {"scenario_name": "Coreference Resolution","categories": ["Language Understanding"],"levels": ["Medium"],"question_count": 7},
    {"scenario_name": "Reading Comprehension", "categories": ["Language Understanding"],"levels": ["Hard"], "question_count": 6},
]

SCENARIO_QUESTIONS = {
    "FizzBuzz & Loops": [
        {"question": "Write a function that prints numbers 1–100, replacing multiples of 3 with 'Fizz', multiples of 5 with 'Buzz', and both with 'FizzBuzz'.", "task_category": "Code Generation", "question_level": "Easy"},
        {"question": "Implement a while loop that sums all even numbers from 1 to 50.", "task_category": "Code Generation", "question_level": "Easy"},
        {"question": "Write a for loop that counts backwards from 10 to 1 and prints each number.", "task_category": "Code Generation", "question_level": "Easy"},
    ],
    "Recursive Algorithms": [
        {"question": "Implement a recursive function to compute the nth Fibonacci number.", "task_category": "Code Generation", "question_level": "Medium"},
        {"question": "Write a recursive binary search function that returns the index of a target in a sorted array.", "task_category": "Code Generation", "question_level": "Medium"},
        {"question": "Implement merge sort recursively and explain the time complexity.", "task_category": "Code Generation", "question_level": "Medium"},
    ],
    "Graph Traversal": [
        {"question": "Implement BFS on an undirected graph represented as an adjacency list.", "task_category": "Code Generation", "question_level": "Hard"},
        {"question": "Write DFS iteratively using an explicit stack.", "task_category": "Code Generation", "question_level": "Hard"},
        {"question": "Detect a cycle in a directed graph using DFS and explain your approach.", "task_category": "Code Generation", "question_level": "Hard"},
    ],
    "Propositional Logic": [
        {"question": "Is 'P AND NOT P' always true, always false, or contingent?", "task_category": "Logical Reasoning", "question_level": "Easy"},
        {"question": "Given: If it rains, the ground is wet. The ground is wet. Does it follow that it rained?", "task_category": "Logical Reasoning", "question_level": "Easy"},
    ],
    "Arithmetic Basics": [
        {"question": "What is 15% of 240?", "task_category": "Math Problems", "question_level": "Easy"},
        {"question": "Simplify: 3/4 + 5/6.", "task_category": "Math Problems", "question_level": "Easy"},
        {"question": "If a train travels 120 km in 1.5 hours, what is its speed in km/h?", "task_category": "Math Problems", "question_level": "Easy"},
    ],
    "Sentiment Analysis": [
        {"question": "What is the sentiment of: 'I absolutely loved the movie!'?", "task_category": "Language Understanding", "question_level": "Easy"},
        {"question": "Classify the tone of: 'The service was okay, not great but not terrible either.'", "task_category": "Language Understanding", "question_level": "Easy"},
    ],
}

@app.get("/scenarios")
def get_scenarios():
    return SCENARIOS

@app.get("/scenarios/{scenario_name}/questions")
def get_scenario_questions(scenario_name: str):
    return SCENARIO_QUESTIONS.get(scenario_name, [
        {"question": f"Sample question 1 for {scenario_name}", "task_category": "Code Generation", "question_level": "Medium"},
        {"question": f"Sample question 2 for {scenario_name}", "task_category": "Code Generation", "question_level": "Hard"},
    ])

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
