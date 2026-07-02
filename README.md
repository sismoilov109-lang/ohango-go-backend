# Yonariq Backend

Flask API for the Ohango GO taxi mobile app.

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt --trusted-host pypi.org --trusted-host files.pythonhosted.org
copy .env.example .env
python app.py
```

Server runs on `http://localhost:5000`

## Endpoints

- `POST /auth/login` — login
- `POST /auth/register` — register
- `GET /taxi/nearby` — nearby taxis
- `POST /taxi/order` — create taxi order
- `GET /user/profile` — user profile
- `GET /user/history` — trip history
- `GET /health` — health check

## Deploy

Uses `Procfile` for Heroku/Railway:

```
web: python app.py
```

Set `PORT` environment variable on the host.
