import json
from flask import current_app
from openai import OpenAI, OpenAIError

from app.utils.errors import AIServiceError
from app.utils.validators import VALID_PRIORITIES


def _call_llm_json(system_prompt: str, user_prompt: str) -> dict:
    """Send a system + user prompt to an OpenAI-compatible LLM and parse JSON output."""
    api_key = current_app.config.get("OPENAI_API_KEY", "").strip()
    if not api_key or api_key == "your-api-key-here":
        raise AIServiceError(
            "OPENAI_API_KEY is not configured. Add it to backend/.env to use AI features.",
            status_code=503,
        )

    client = OpenAI(
        api_key=api_key,
        base_url=current_app.config.get("OPENAI_BASE_URL") or None,
    )
    model = current_app.config.get("OPENAI_MODEL", "gpt-4o-mini")

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
        )
    except OpenAIError as exc:
        raise AIServiceError(f"LLM API request failed: {exc}", status_code=502)

    raw_content = response.choices[0].message.content if response.choices else None
    if not raw_content:
        raise AIServiceError("LLM returned an empty response.", status_code=502)

    try:
        parsed = json.loads(raw_content)
    except json.JSONDecodeError:
        raise AIServiceError("LLM returned invalid JSON.", status_code=502)

    if not isinstance(parsed, dict):
        raise AIServiceError("LLM response must be a JSON object.", status_code=502)

    return parsed


def suggest_priority(title: str, description: str = "") -> dict:
    """Ask the LLM to suggest a task priority ('low', 'medium', 'high') with a reason."""
    system_prompt = (
        "You are a productivity assistant. Given a task title and description, "
        "return ONLY a JSON object with keys: "
        '"priority" (one of "low", "medium", "high") and "reason" (one concise sentence).'
    )
    user_prompt = f"Task: {title}\nDescription: {description or 'None'}"
    result = _call_llm_json(system_prompt, user_prompt)

    priority = str(result.get("priority", "")).strip().lower()
    reason = str(result.get("reason", "")).strip()
    if priority not in VALID_PRIORITIES or not reason:
        raise AIServiceError("LLM returned an invalid priority suggestion.", status_code=502)

    return {"priority": priority, "reason": reason}


def suggest_category(title: str, description: str = "") -> dict:
    """Ask the LLM to suggest a short category label for a task."""
    system_prompt = (
        "You are a productivity assistant. Given a task, return ONLY a JSON object with keys: "
        '"category" (a 1-2 word label like "Work", "Study", "Health", "Personal", "Finance") '
        'and "reason" (one concise sentence).'
    )
    user_prompt = f"Task: {title}\nDescription: {description or 'None'}"
    result = _call_llm_json(system_prompt, user_prompt)

    category = str(result.get("category", "")).strip()
    reason = str(result.get("reason", "")).strip()
    if not category or not reason:
        raise AIServiceError("LLM returned an invalid category suggestion.", status_code=502)

    return {"category": category[:50], "reason": reason}


def suggest_subtasks(title: str, description: str = "") -> dict:
    """Ask the LLM to break a task into 3-5 concrete, actionable subtasks."""
    system_prompt = (
        "You are a productivity assistant. Break the given task into 3 to 5 small, actionable steps. "
        'Return ONLY a JSON object with key "subtasks" containing a list of short strings.'
    )
    user_prompt = f"Task: {title}\nDescription: {description or 'None'}"
    result = _call_llm_json(system_prompt, user_prompt)

    raw_subtasks = result.get("subtasks")
    if not isinstance(raw_subtasks, list) or not raw_subtasks:
        raise AIServiceError("LLM returned an invalid subtasks list.", status_code=502)

    cleaned = [str(item).strip()[:200] for item in raw_subtasks if str(item).strip()]
    if not cleaned:
        raise AIServiceError("LLM returned empty subtasks.", status_code=502)

    return {"subtasks": cleaned[:5]}


def generate_daily_schedule(tasks: list[dict]) -> dict:
    """Ask the LLM to organize pending tasks into a realistic daily schedule."""
    system_prompt = (
        "You are a daily planner assistant. Organize the user's pending tasks into a realistic "
        "time-blocked schedule for today. Return ONLY a JSON object with keys: "
        '"summary" (1-2 sentences) and "schedule" (list of objects with keys '
        '"time_block", "task_id", "title", and "reason").'
    )
    user_prompt = f"Pending tasks:\n{json.dumps(tasks, indent=2)}"
    result = _call_llm_json(system_prompt, user_prompt)

    schedule = result.get("schedule")
    summary = str(result.get("summary", "")).strip()
    if not isinstance(schedule, list) or not summary:
        raise AIServiceError("LLM returned an invalid daily schedule.", status_code=502)

    return {"summary": summary, "schedule": schedule}
