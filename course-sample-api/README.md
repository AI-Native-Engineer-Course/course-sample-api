# course-sample-api

Minimal FastAPI service used as the pipeline target for **Module 4 Lesson 4 — *Shipping with Confidence: Using AI to Write GitHub Actions CI/CD Pipelines*** in *The AI-Native Engineer* course.

The app itself is intentionally small. The point is to give the GitHub Actions workflow you generate in the hands-on something real to **lint, test, build, scan, and deploy** — not to be a realistic product.

## What's in here

| Path | Purpose |
|---|---|
| `app/main.py` | FastAPI app with `/health`, `/products`, `/products/{id}` |
| `tests/test_main.py` | Four passing pytest tests using `TestClient` |
| `requirements.txt` | Runtime deps (FastAPI, Uvicorn, Pydantic) |
| `requirements-dev.txt` | Dev deps for lint/test/coverage/security |
| `pyproject.toml` | Ruff + pytest config |
| `Dockerfile` | Image used by the build & deploy pipeline jobs |
| `.gitignore` | Standard Python ignores |

## Quick start (local)

```bash
# Clone
git clone https://github.com/<your-org>/course-sample-api.git
cd course-sample-api

# Create and activate a virtualenv
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows (Command Prompt):
.venv\Scripts\activate.bat
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Install dev dependencies (includes runtime deps)
pip install -r requirements-dev.txt

# Run the tests — must show "4 passed" before continuing the hands-on
pytest

# (Optional) Run the app locally
uvicorn app.main:app --reload
# Then open http://localhost:8000/docs
```

## Hands-on usage

You'll generate a `.github/workflows/ci.yml` file during the lesson — do not write one by hand. The three prompts in the hands-on will produce:

1. **Base CI:** lint (ruff) → test (pytest) → build (Docker image)
2. **Hardened CI:** adds coverage (pytest-cov) and security scanning (bandit + pip-audit)
3. **Deploy:** adds a deploy job gated on the previous two

Commit the generated workflow, push, and watch it turn green in the **Actions** tab.
