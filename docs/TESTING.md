# Testing Guide

## Automated Testing with Pytest

We use **Pytest** with Flask's built-in `app.test_client()`. The test client lets us send simulated `GET` and `POST` requests directly to our Flask app in memory—without even needing to start the server.

### Running the Suite
```powershell
cd backend
.\venv\Scripts\pytest.exe -v
```

### Current Test Coverage (`tests/test_health.py`)
1. `test_health_check_returns_ok`: Verifies `GET /api/health` returns `200` and `status == "ok"`.
2. `test_echo_valid_message`: Verifies `POST /api/health/echo` trims whitespace and returns the message and length.
3. `test_echo_missing_message_returns_400`: Verifies missing required field triggers `ValidationError` (`400`).
4. `test_echo_non_json_returns_400`: Verifies non-JSON request body is rejected with `400`.
5. `test_unknown_route_returns_404_json`: Verifies unknown URLs return JSON `404` instead of HTML.
6. `test_wrong_method_returns_405_json`: Verifies wrong HTTP method on `/api/health` returns JSON `405`.

## Manual Testing in Postman
1. Start the server: `python run.py`
2. **Test Health Check:** Create a `GET` request to `http://localhost:5000/api/health` and click **Send**.
3. **Test Echo:** Create a `POST` request to `http://localhost:5000/api/health/echo`, go to **Body -> raw -> JSON**, enter `{"message": "Testing Postman"}`, and click **Send**.
4. **Test Validation:** Send `{}` in the body and observe the `400 Bad Request` JSON response.
