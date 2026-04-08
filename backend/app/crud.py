import os
from decimal import Decimal
import psycopg2

DISPLAYED_MODELS = [
    "Llama3.1-8B", "Llama3.1-70B", "Llama3.1-405B",
    "GPT-4.0", "GPT-4.0mini", "Gemini1.5-pro",
    "DeepSeek-Reasoner", "OpenAI-o3-mini", "Claude-3.5"
]

CATEGORY_CODES = {
    "Code Generation": "CG",
    "Logical Reasoning": "LR",
    "Math Problems": "MP",
    "Language Understanding": "LU",
}

LEVEL_CODES = {
    "Easy": "E",
    "Medium": "M",
    "Hard": "H",
}


def to_int(val):
    return int(val) if val is not None else 0


def to_float(val):
    return float(val) if val is not None else 0.0


LEADERBOARD_SQL = """
WITH
  all_qs AS (
    SELECT question_id, scenario_name
    FROM question_metadata
  ),
  filtered_qs AS (
    SELECT question_id, scenario_name
    FROM question_metadata
    WHERE (%s::text[] IS NULL OR task_category = ANY(%s))
      AND (%s::text[] IS NULL OR question_level = ANY(%s))
  ),
  all_per_scenario AS (
    SELECT
      m.model_name,
      aq.scenario_name,
      COUNT(aq.question_id) AS num_questions,
      COUNT(mm.metrics_id) FILTER (WHERE lower(trim(mm.response))='pass') AS num_passed
    FROM all_qs aq
      CROSS JOIN models m
      LEFT JOIN model_metrics mm
        ON mm.question_id = aq.question_id
       AND mm.model_id = m.model_id
    GROUP BY m.model_name, aq.scenario_name
  ),
  all_scenario_stats AS (
    SELECT
      model_name,
      AVG(CASE WHEN num_questions > 0 THEN num_passed::float / num_questions ELSE 0 END) AS overall_solving_percentage,
      SUM(CASE WHEN num_questions > 0 AND num_passed = num_questions THEN 1 ELSE 0 END) AS overall_fully_solved
    FROM all_per_scenario
    GROUP BY model_name
  ),
  filtered_per_scenario AS (
    SELECT
      m.model_name,
      fq.scenario_name,
      COUNT(fq.question_id) AS num_questions,
      COUNT(mm.metrics_id) FILTER (WHERE lower(trim(mm.response))='pass') AS num_passed
    FROM filtered_qs fq
      CROSS JOIN models m
      LEFT JOIN model_metrics mm
        ON mm.question_id = fq.question_id
       AND mm.model_id = m.model_id
    GROUP BY m.model_name, fq.scenario_name
  ),
  filtered_scenario_stats AS (
    SELECT
      model_name,
      AVG(CASE WHEN num_questions > 0 THEN num_passed::float / num_questions ELSE 0 END) AS filtered_solving_percentage,
      SUM(CASE WHEN num_questions > 0 AND num_passed = num_questions THEN 1 ELSE 0 END) AS filtered_fully_solved
    FROM filtered_per_scenario
    GROUP BY model_name
  ),
  filtered_scenarios_ct AS (
    SELECT COUNT(DISTINCT scenario_name) AS total_filtered_scenarios
    FROM filtered_qs
  ),
  all_scenarios_ct AS (
    SELECT COUNT(DISTINCT scenario_name) AS total_scenarios
    FROM all_qs
  )
SELECT
  m.model_name,
  COALESCE(ass.overall_fully_solved, 0) AS overall_fully_solved,
  COALESCE(ROUND(CAST(100.0 * ass.overall_solving_percentage AS numeric), 2), 0) AS overall_solving_percentage,
  COALESCE(fss.filtered_fully_solved, 0) AS filtered_fully_solved,
  COALESCE(ROUND(CAST(100.0 * fss.filtered_solving_percentage AS numeric), 2), 0) AS filtered_solving_percentage,
  fsct.total_filtered_scenarios AS total_filtered_scenarios,
  asct.total_scenarios          AS total_scenarios
FROM models m
LEFT JOIN all_scenario_stats ass ON ass.model_name = m.model_name
LEFT JOIN filtered_scenario_stats fss ON fss.model_name = m.model_name
LEFT JOIN filtered_scenarios_ct fsct ON TRUE
LEFT JOIN all_scenarios_ct asct ON TRUE
ORDER BY overall_solving_percentage DESC;
"""

DETAILED_BREAKDOWN_SQL = """
WITH
  code_qs AS (
    SELECT
      question_id,
      scenario_name,
      CONCAT(
        CASE task_category
          WHEN 'Code Generation'       THEN 'CG'
          WHEN 'Logical Reasoning'     THEN 'LR'
          WHEN 'Math Problems'         THEN 'MP'
          ELSE 'LU'
        END,
        '-',
        CASE question_level
          WHEN 'Easy'   THEN 'E'
          WHEN 'Medium' THEN 'M'
          WHEN 'Hard'   THEN 'H'
          ELSE 'E'
        END
      ) AS code
    FROM question_metadata
  ),
  per_model_code_scenario AS (
    SELECT
      m.model_name,
      cq.code,
      cq.scenario_name,
      COUNT(cq.question_id) AS num_questions,
      COUNT(mm.metrics_id) FILTER (WHERE lower(trim(mm.response))='pass') AS num_passed
    FROM code_qs cq
      CROSS JOIN models m
      LEFT JOIN model_metrics mm
        ON mm.question_id = cq.question_id
       AND mm.model_id = m.model_id
    GROUP BY m.model_name, cq.code, cq.scenario_name
  ),
  code_scenario_stats AS (
    SELECT
      model_name,
      code,
      COUNT(*) AS total_scenarios,
      SUM(CASE WHEN num_questions > 0 AND num_passed = num_questions THEN 1 ELSE 0 END) AS fully_solved,
      AVG(CASE WHEN num_questions > 0 THEN num_passed::float / num_questions ELSE 0 END) AS solving_percentage
    FROM per_model_code_scenario
    GROUP BY model_name, code
  )
SELECT
  model_name,
  code,
  fully_solved,
  total_scenarios,
  ROUND(CAST(100.0 * solving_percentage AS numeric), 2) AS solving_percentage
FROM code_scenario_stats
ORDER BY model_name, code;
"""

HALLUCINATION_SQL = """
WITH
  all_qs AS (
    SELECT hq_id, hq_scenario_name, hq_category
    FROM hallucination_metadata
  ),
  model_metrics AS (
    SELECT m.model_name, mm.hq_id, mm.hq_response
    FROM hallucination_model_metrics mm
    JOIN models m ON mm.model_id = m.model_id
  ),
  scenario_stats AS (
    SELECT
      mm.model_name,
      aq.hq_category,
      aq.hq_scenario_name,
      COUNT(*) AS total_qs,
      COUNT(*) FILTER (WHERE mm.hq_response = 'pass') AS passed_qs
    FROM all_qs aq
    LEFT JOIN model_metrics mm ON mm.hq_id = aq.hq_id
    GROUP BY mm.model_name, aq.hq_category, aq.hq_scenario_name
  ),
  scenario_agg AS (
    SELECT
      model_name,
      hq_category,
      COUNT(*) AS total_scenarios,
      COUNT(*) FILTER (WHERE total_qs = passed_qs) AS fully_solved_scenarios,
      ROUND(CAST(AVG(CASE WHEN total_qs > 0 THEN passed_qs::float / total_qs ELSE 0 END) * 100 AS numeric), 2) AS partial_solving_percentage
    FROM scenario_stats
    GROUP BY model_name, hq_category
  ),
  final_summary AS (
    SELECT
      m.model_name,
      COALESCE(f.fully_solved_scenarios, 0) AS factual_passed,
      COALESCE(f.total_scenarios, 0) AS factual_total,
      COALESCE(f.partial_solving_percentage, 0) AS factual_pct,
      COALESCE(a.fully_solved_scenarios, 0) AS abstract_passed,
      COALESCE(a.total_scenarios, 0) AS abstract_total,
      COALESCE(a.partial_solving_percentage, 0) AS abstract_pct
    FROM (SELECT DISTINCT model_name FROM scenario_agg) m
    LEFT JOIN scenario_agg f ON f.model_name = m.model_name AND f.hq_category = 'factual'
    LEFT JOIN scenario_agg a ON a.model_name = m.model_name AND a.hq_category = 'abstract'
  )
SELECT
  *,
  ROUND(
    ((factual_pct * factual_total + abstract_pct * abstract_total) /
     NULLIF((factual_total + abstract_total), 0))::numeric, 2
  ) AS accuracy
FROM final_summary
ORDER BY accuracy DESC;
"""


def get_conn():
    return psycopg2.connect(os.environ["DATABASE_URL"], sslmode="require")


def fetch_task_options():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT DISTINCT task_category FROM question_metadata")
            return [row[0] for row in cur.fetchall()]


def fetch_level_options():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT DISTINCT question_level FROM question_metadata")
            return [row[0] for row in cur.fetchall()]


def fetch_leaderboard(tasks=None, levels=None):
    t_param = tasks if tasks else None
    l_param = levels if levels else None
    params = (t_param, t_param, l_param, l_param)

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(LEADERBOARD_SQL, params)
            rows = cur.fetchall()

    result = []
    for model_name, overall_solved, overall_pct, filtered_solved, filtered_pct, total_filtered, total_scenarios in rows:
        result.append({
            "model_name": model_name,
            "overall_fully_solved": to_int(overall_solved),
            "overall_solving_percentage": to_float(overall_pct),
            "filtered_fully_solved": to_int(filtered_solved),
            "filtered_solving_percentage": to_float(filtered_pct),
            "total_filtered_scenarios": to_int(total_filtered),
            "total_scenarios": to_int(total_scenarios),
        })
    return result


def fetch_model_details(model_name: str):
    query = """
      SELECT
        q.question_id,
        q.scenario_name,
        q.question   AS question_text,
        q.answer     AS correct_answer,
        m.model_answer,
        m.response,
        q.task_category
      FROM question_metadata q
      JOIN model_metrics m ON m.question_id = q.question_id
      JOIN models mod ON mod.model_id = m.model_id
      WHERE mod.model_name = %s
      ORDER BY q.scenario_name, q.question_id;
    """
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (model_name,))
            rows = cur.fetchall()

    result = []
    for (_qid, scenario_name, question_text, correct_answer, model_answer, response, task_type) in rows:
        result.append({
            "scenario_name": scenario_name,
            "question_text": question_text,
            "correct_answer": correct_answer,
            "model_answer": model_answer,
            "response": response,
            "task_type": task_type or "—",
        })
    return result


def fetch_latest(tasks=None, levels=None, latest_model="GPT-4.0"):
    all_entries = fetch_leaderboard(tasks, levels)
    return [entry for entry in all_entries if entry["model_name"] == latest_model]


def fetch_detailed_breakdown():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(DETAILED_BREAKDOWN_SQL)
            rows = cur.fetchall()

    model_breakdown = {}
    for model_name, code, fully_solved, total_scenarios, solving_pct in rows:
        if model_name not in model_breakdown:
            model_breakdown[model_name] = {}
        model_breakdown[model_name][code] = {
            "solved": to_int(fully_solved),
            "total": to_int(total_scenarios),
            "percentage": to_float(solving_pct),
        }

    result = []
    for m in DISPLAYED_MODELS:
        if m in model_breakdown:
            result.append({"model_name": m, "breakdown": model_breakdown[m]})
    return result


def fetch_legend():
    legend = [{"code": "FS", "meaning": "Fully solved scenarios"}]
    for category, code in CATEGORY_CODES.items():
        legend.append({"code": code, "meaning": category})
    for level, code in LEVEL_CODES.items():
        legend.append({"code": code, "meaning": level})
    return legend


def fetch_hallucination_leaderboard():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(HALLUCINATION_SQL)
            rows = cur.fetchall()

    result = []
    for row in rows:
        (model_name, factual_passed, factual_total, factual_pct,
         abstract_passed, abstract_total, abstract_pct, accuracy) = row
        result.append({
            "model_name": model_name,
            "factual": f"{factual_passed}/{factual_total} {factual_pct}%",
            "abstract": f"{abstract_passed}/{abstract_total} {abstract_pct}%",
            "accuracy": f"{accuracy}%",
            "accuracy_sort": float(accuracy) if accuracy else 0.0,
            "overall_fully_solved": 0,
            "overall_solving_percentage": 0.0,
            "filtered_fully_solved": 0,
            "filtered_solving_percentage": 0.0,
            "total_filtered_scenarios": 0,
            "total_scenarios": 0,
        })
    return result


def fetch_scenarios():
    query = """
      SELECT
        scenario_name,
        array_agg(DISTINCT task_category) AS categories,
        array_agg(DISTINCT question_level) AS levels,
        COUNT(*) AS question_count
      FROM question_metadata
      GROUP BY scenario_name
      ORDER BY scenario_name;
    """
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            rows = cur.fetchall()

    result = []
    for scenario_name, categories, levels, qcount in rows:
        result.append({
            "scenario_name": scenario_name,
            "categories": sorted([c for c in (categories or []) if c]),
            "levels": sorted([l for l in (levels or []) if l]),
            "question_count": int(qcount or 0),
        })
    return result


def fetch_scenario_questions(scenario_name: str):
    query = """
      SELECT question, task_category, question_level
      FROM question_metadata
      WHERE scenario_name = %s
      ORDER BY question_level, task_category, question;
    """
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (scenario_name,))
            rows = cur.fetchall()

    return [
        {"question": q, "task_category": cat, "question_level": lvl}
        for (q, cat, lvl) in rows
    ]


def fetch_model_integrations():
    return [
        {"model_name": "Llama3.1-8B", "provider": "Meta", "api": "Fireworks API", "api_url": "https://fireworks.ai/models"},
        {"model_name": "Llama3.1-70B", "provider": "Meta", "api": "Fireworks API", "api_url": "https://fireworks.ai/models"},
        {"model_name": "Llama3.1-405B", "provider": "Meta", "api": "Fireworks API", "api_url": "https://fireworks.ai/models"},
        {"model_name": "GPT-4.0", "provider": "OpenAI", "api": "OpenAI API", "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "GPT-4.0mini", "provider": "OpenAI", "api": "OpenAI API", "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "Gemini1.5-pro", "provider": "Google", "api": "Google Gemini API", "api_url": "https://ai.google.dev/"},
        {"model_name": "DeepSeek-Reasoner", "provider": "DeepSeek", "api": "Fireworks API", "api_url": "https://fireworks.ai/models"},
        {"model_name": "OpenAI-o3-mini", "provider": "OpenAI", "api": "OpenAI API", "api_url": "https://platform.openai.com/docs/overview"},
        {"model_name": "Claude-3.5", "provider": "Anthropic", "api": "Claude API", "api_url": "https://docs.anthropic.com/en/docs/about-claude/models/all-models"},
    ]
