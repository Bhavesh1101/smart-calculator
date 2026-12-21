# API

## `GET /`
Returns the calculator page.

## `POST /api/calculate`
Request (JSON): `{"expression": "3+4*2"}`

| Outcome | Status | Body |
|---|---|---|
| Success | 200 | `{"result": "11"}` |
| Engine error (division by zero, malformed, ...) | 400 | `{"error": "Cannot divide by zero"}` |
| Body is not JSON, key missing, or value not a string | 400 | `{"error": "Send JSON like ..."}` |
| Wrong method (GET) | 405 | standard Flask page |
| Body larger than 16 KB | 413 | standard Flask page |

The API is stateless. History is stored in the browser's `localStorage`.

Example:
```bash
curl -X POST http://127.0.0.1:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "(3+4)*2"}'
```
