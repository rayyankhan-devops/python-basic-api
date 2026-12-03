# Python Basic API

A minimal, zero-dependency Python HTTP API built with the standard library `http.server` module, including a `/health` endpoint.

## Endpoints

- `GET /` — Welcome message and available routes
- `GET /health` — Service health status, uptime, and timestamp
- `GET /api/info` — Application and Python runtime details

## Run Locally

```bash
python3 app.py
```

The server listens on `http://localhost:8000` (or the `PORT` environment variable).
