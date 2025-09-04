
# ACEest Fitness & Gym — DevOps Assignment (Flask + Pytest + Docker + GitHub Actions)

A minimal, production-ready Flask service for a fitness & gym management use case, fully wired with:
- **Git** & **GitHub** workflow
- **Unit tests** with **pytest**
- **Docker** containerization
- **CI/CD pipeline** using **GitHub Actions**: build image + run tests (locally and inside Docker)

> Designed to be simple yet realistic so you can extend it easily for coursework or future projects.

---

## 🗂 Project Structure

```
devops-aceest-fitness/
├─ app/
│  ├─ __init__.py
│  └─ routes.py
├─ tests/
│  └─ test_routes.py
├─ .github/
│  └─ workflows/
│     └─ ci.yml
├─ requirements.txt
├─ Dockerfile
├─ .gitignore
├─ pytest.ini
├─ gunicorn.conf.py
└─ README.md
```

---

## 🚀 Running Locally (no Docker)

### 1) Create & activate a virtual environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 2) Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3) Run the app
```bash
# Development server
FLASK_APP=app flask run --host=0.0.0.0 --port=5000
# or
python -m app
```

### 4) Try it
- Health: `GET http://localhost:5000/health`
- List workouts: `GET http://localhost:5000/api/workouts`
- Add workout: `POST http://localhost:5000/api/workouts` with JSON body:
  ```json
  { "workout": "Running", "duration": 30 }
  ```

---

## ✅ Running Tests Locally

```bash
pytest -q
```

Pytest is configured via `pytest.ini` and uses Flask's test client for fast, isolated tests.

---

## 🐳 Build & Run with Docker

### Build
```bash
docker build -t aceest-fitness:latest .
```

### Run
```bash
docker run --rm -p 5000:5000 aceest-fitness:latest
```

### Test inside the container
```bash
# runs pytest inside the built image
docker run --rm aceest-fitness:latest pytest -q
```

> The Dockerfile includes test tools, so CI can execute tests in the built image.

---

## 🔁 CI/CD with GitHub Actions

The workflow is defined at `.github/workflows/ci.yml` and will:
1. Run on every `push` and `pull_request`.
2. Set up Python, install dependencies, and run **pytest** on the host.
3. Build the **Docker image**.
4. Run **pytest inside the Docker container** to validate the image.

You should see two green checks: one for local env tests, one for in-container tests.

---

## 🧭 Git & GitHub Quickstart

```bash
# Initialize and commit
git init
git add .
git commit -m "feat: initial commit — Flask app, tests, Docker, CI"

# Create a new GitHub repo (via UI) and copy its URL, then:
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

Once pushed, check the **Actions** tab to see the CI pipeline run.

---

## 🧩 Extending the App (ideas)
- Persist data using SQLite/Postgres
- Add authentication & role-based access
- Add Swagger/OpenAPI docs
- Add more unit tests & coverage report
- Add CD step to push image to GHCR or Docker Hub

---

## 📄 License
MIT (or as required by your course submission)
