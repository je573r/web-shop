# Minimalist Python Web-Shop

A small FastAPI-based storefront with server-rendered HTML and a Gemini-powered assistant for product questions.

## Features

- Product catalog rendered from Python data
- REST API endpoints for products and chat
- Jinja2 template for the storefront
- Gemini-backed assistant with a local deterministic fallback for development and tests
- Pytest unit coverage and Playwright E2E coverage

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set your Gemini key if you want live assistant responses:

```bash
export GEMINI_API_KEY="your-key"
```

If `GEMINI_API_KEY` is not set, the app uses a local deterministic assistant so the site still works.

If you prefer a file-based setup, copy `.env.example` to `.env` and fill in the key there.

## Run the app

```bash
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## API

### GET /products
Returns the catalog as JSON.

### GET /api/products
Alias for the product list endpoint.

### POST /api/chat
Request body:

```json
{
  "message": "Which product is best for everyday use?"
}
```

Response body:

```json
{
  "reply": "...",
  "status": "ok"
}
```

### POST /api/assistant
Alias for the chat endpoint, useful if you want the route name to match the feature.

This endpoint is designed for direct testing in Postman or any REST client.

## Testing

Run unit tests:

```bash
pytest tests/test_unit.py
```

Run E2E tests after installing Playwright browsers:

```bash
playwright install
pytest tests/test_e2e.py
```

## Recommended uv workflow

If you use `uv`, the local setup is:

```bash
uv venv .venv
source .venv/bin/activate
uv pip sync requirements.txt
```

After that, run the app with:

```bash
uvicorn app:app --reload
```

If `uvicorn` reports `click` is missing, rerun the sync step so the environment matches `requirements.txt`.

## Ready To Push

Before pushing to GitHub, make sure `.env` is not committed and use `.env.example` as the template for local secrets.

Suggested first push flow:

```bash
git init
git add .
git commit -m "Initial minimal web shop"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

## Notes

- The assistant is intentionally narrow in scope: it should answer only from the catalog.
- The implementation keeps the data layer simple on purpose so the first version stays easy to review and extend.
