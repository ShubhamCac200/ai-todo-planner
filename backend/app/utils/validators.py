from datetime import datetime
from app.utils.errors import ValidationError

VALID_PRIORITIES = {"low", "medium", "high"}


def require_json(req) -> dict:
    """Ensure the incoming Flask request contains a valid JSON object."""
    if not req.is_json:
        raise ValidationError("Request Content-Type must be application/json.")

    data = req.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a valid JSON object.")

    return data


def validate_non_empty_string(data: dict, field_name: str, max_length: int = 500) -> str:
    """Validate that a required field exists, is a string, and is not blank."""
    value = data.get(field_name)

    if value is None:
        raise ValidationError(f"'{field_name}' is required.")

    if not isinstance(value, str):
        raise ValidationError(f"'{field_name}' must be a string.")

    cleaned = value.strip()
    if not cleaned:
        raise ValidationError(f"'{field_name}' cannot be empty.")

    if len(cleaned) > max_length:
        raise ValidationError(f"'{field_name}' cannot exceed {max_length} characters.")

    return cleaned


def validate_optional_string(data: dict, field_name: str, max_length: int = 500) -> str | None:
    """Validate an optional string field (returns None if omitted or null)."""
    value = data.get(field_name)
    if value is None:
        return None

    if not isinstance(value, str):
        raise ValidationError(f"'{field_name}' must be a string.")

    cleaned = value.strip()
    if len(cleaned) > max_length:
        raise ValidationError(f"'{field_name}' cannot exceed {max_length} characters.")

    return cleaned if cleaned else None


def validate_priority(value) -> str:
    """Validate task priority against allowed values (low, medium, high)."""
    if value is None:
        return "medium"

    if not isinstance(value, str):
        raise ValidationError("'priority' must be a string.")

    normalized = value.strip().lower()
    if normalized not in VALID_PRIORITIES:
        allowed = ", ".join(sorted(VALID_PRIORITIES))
        raise ValidationError(f"'priority' must be one of: {allowed}.")

    return normalized


def validate_deadline(value) -> datetime | None:
    """Parse an optional ISO-8601 date/datetime string (e.g. '2026-12-20T18:00:00')."""
    if value is None or value == "":
        return None

    if not isinstance(value, str):
        raise ValidationError("'deadline' must be an ISO-8601 date string.")

    try:
        return datetime.fromisoformat(value.strip())
    except ValueError:
        raise ValidationError(
            "'deadline' must be a valid ISO-8601 date/time (e.g. '2026-12-20' or '2026-12-20T18:00:00')."
        )
