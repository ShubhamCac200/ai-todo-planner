# AI Integration Guide

## Core Concepts

- **What is an LLM API?** An HTTP service (like OpenAI, Groq, or OpenRouter) that accepts text prompts and returns AI-generated completions. Our backend uses the `openai` Python SDK configured via `OPENAI_API_KEY`, `OPENAI_BASE_URL`, and `OPENAI_MODEL` in `backend/.env`.
- **What is a Prompt?** The structured instructions and context we send to the LLM.
- **System vs. User Messages:**
  - `system` message: Sets the AI's role, rules, and output format (e.g., *"Return ONLY a JSON object with keys 'priority' and 'reason'"*).
  - `user` message: Contains the specific task data to analyze.
- **Structured JSON Output:** Passing `response_format={"type": "json_object"}` forces the LLM to return valid JSON instead of conversational prose.
- **Validating AI Output:** Even with JSON mode, LLMs can hallucinate fields. In `app/services/ai_service.py`, we parse with `json.loads()`, check types (`isinstance`), and verify `priority` is in `{"low", "medium", "high"}` before returning anything.
- **Handling API Failures:** Missing API keys return `503 Service Unavailable`, and `OpenAIError` or invalid JSON returns `502 Bad Gateway` via `AIServiceError`—never crashing the server.

## Safety Rule: Human-in-the-Loop
The LLM **never** writes to SQLite.
1. Frontend calls `/api/ai/...` -> Backend asks LLM -> Backend validates JSON -> Frontend displays the suggestion.
2. Only when the user clicks **Approve** does the frontend call `PUT /api/tasks/<id>` or `POST /api/tasks/<id>/subtasks` to save it.
