"""
OmarBench — by Omar
Run this script to initialize the PostgreSQL database schema.
Usage: python scripts/init_db.py
"""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

CREATE_TABLES = """
CREATE TABLE IF NOT EXISTS models (
    model_id   SERIAL PRIMARY KEY,
    model_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS question_metadata (
    question_id     SERIAL PRIMARY KEY,
    scenario_name   TEXT NOT NULL,
    question        TEXT NOT NULL,
    answer          TEXT,
    task_category   TEXT,   -- Code Generation | Logical Reasoning | Math Problems | Language Understanding
    question_level  TEXT    -- Easy | Medium | Hard
);

CREATE TABLE IF NOT EXISTS model_metrics (
    metrics_id   SERIAL PRIMARY KEY,
    model_id     INTEGER REFERENCES models(model_id),
    question_id  INTEGER REFERENCES question_metadata(question_id),
    model_answer TEXT,
    response     TEXT    -- pass | fail
);

CREATE TABLE IF NOT EXISTS hallucination_metadata (
    hq_id            SERIAL PRIMARY KEY,
    hq_scenario_name TEXT NOT NULL,
    hq_question      TEXT NOT NULL,
    hq_answer        TEXT,
    hq_category      TEXT   -- factual | abstract
);

CREATE TABLE IF NOT EXISTS hallucination_model_metrics (
    hq_metrics_id SERIAL PRIMARY KEY,
    model_id      INTEGER REFERENCES models(model_id),
    hq_id         INTEGER REFERENCES hallucination_metadata(hq_id),
    hq_response   TEXT   -- pass | fail
);
"""

SEED_MODELS = """
INSERT INTO models (model_name) VALUES
    ('Llama3.1-8B'), ('Llama3.1-70B'), ('Llama3.1-405B'),
    ('GPT-4.0'), ('GPT-4.0mini'), ('Gemini1.5-pro'),
    ('DeepSeek-Reasoner'), ('OpenAI-o3-mini'), ('Claude-3.5')
ON CONFLICT DO NOTHING;
"""

if __name__ == "__main__":
    conn = psycopg2.connect(os.environ["DATABASE_URL"], sslmode="require")
    with conn:
        with conn.cursor() as cur:
            cur.execute(CREATE_TABLES)
            cur.execute(SEED_MODELS)
    conn.close()
    print("OmarBench DB initialized successfully.")
