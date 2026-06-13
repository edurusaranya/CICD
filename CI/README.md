# ⚙️ CI/CD Pipeline with GitHub Actions

> **CodTech IT Solutions — DevOps Internship Project**  
> A complete CI/CD pipeline using GitHub Actions with automated linting, testing, Docker builds, and image publishing.

![CI/CD](https://github.com/YOUR_USERNAME/cicd-github-actions/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-80%25_coverage-green)

---

## 📁 Project Structure

```
cicd-github-actions/
├── .github/
│   └── workflows/
│       ├── ci.yml           ← Main CI/CD pipeline (5 jobs)
│       ├── pr-check.yml     ← Pull request validation
│       └── nightly.yml      ← Scheduled nightly test run
├── app/
│   ├── app.py               ← Flask application (5 routes)
│   ├── templates/
│   │   └── index.html       ← Dashboard UI
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── tests/
│   └── test_app.py          ← 30+ unit & integration tests
├── Dockerfile               ← Multi-stage Docker build
├── docker-compose.yml
├── requirements.txt
├── pytest.ini               ← Pytest + coverage config
├── .flake8                  ← Linter config
├── .gitignore
└── README.md
```

---

## 🔄 CI/CD Pipeline — 5 Stages

```
Push to GitHub
      │
      ▼
┌─────────────┐
│ 1. 🔍 LINT  │  flake8 — code style check
└──────┬──────┘
       │ (only if lint passes)
       ▼
┌─────────────┐
│ 2. 🧪 TEST  │  pytest on Python 3.10 & 3.11
│             │  coverage must be ≥ 80%
└──────┬──────┘
       │ (only if tests pass)
       ▼
┌─────────────┐
│ 3. 🐳 BUILD │  docker build + health check
└──────┬──────┘
       │ (main branch only)
       ▼
┌─────────────┐
│ 4. 📦 PUSH  │  publish image → GitHub Container Registry
└──────┬──────┘
       │ (always runs)
       ▼
┌─────────────┐
│ 5. 📋 NOTIFY│  pipeline summary in GitHub UI
└─────────────┘
```

---

## 🔗 API Endpoints

| Method | Endpoint | Description | Tests |
|--------|----------|-------------|-------|
| GET | `/` | Home dashboard | ✅ Integration |
| GET | `/health` | Health check JSON | ✅ 5 unit tests |
| GET | `/api/info` | App metadata | ✅ 5 unit tests |
| GET | `/api/calculator/<op>/<a>/<b>` | Math operations | ✅ 10 unit tests |
| GET | `/api/stats` | Statistics output | ✅ 5 unit tests |

### Supported calculator operations
```
/api/calculator/add/10/5       → 15.0
/api/calculator/subtract/10/5  → 5.0
/api/calculator/multiply/4/5   → 20.0
/api/calculator/divide/10/2    → 5.0
/api/calculator/divide/10/0    → 400 error
```

---

## 🧪 Tests

**30+ tests** across 6 test classes:

```bash
# Run tests locally
pip install -r requirements.txt
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=term-missing
```

Expected output:
```
tests/test_app.py::TestHealthEndpoint::test_health_returns_200      PASSED
tests/test_app.py::TestHealthEndpoint::test_health_status_is_healthy PASSED
tests/test_app.py::TestCalculatorEndpoint::test_add                 PASSED
...
---------- coverage: 92% ----------
30 passed in 0.45s
```

---

## 🚀 Quick Start

### Run locally with Python
```bash
git clone https://github.com/YOUR_USERNAME/cicd-github-actions.git
cd cicd-github-actions
pip install -r requirements.txt
python app/app.py
# Open http://localhost:5000
```

### Run with Docker
```bash
docker-compose up --build
# Open http://localhost:5000
```

---

## 📤 Upload to GitHub & Trigger Pipeline

```bash
# 1. Clone this project
git clone https://github.com/YOUR_USERNAME/cicd-github-actions.git
cd cicd-github-actions

# 2. Make any change (e.g. update README)
echo "# updated" >> README.md

# 3. Push — this triggers the pipeline automatically!
git add .
git commit -m "trigger: ci/cd pipeline test"
git push origin main
```

Then go to your GitHub repo → **Actions tab** to watch it run live.

---

## 📦 GitHub Container Registry

After a successful push to `main`, the Docker image is published at:
```
ghcr.io/YOUR_USERNAME/cicd-github-actions:latest
```

Pull and run it anywhere:
```bash
docker pull ghcr.io/YOUR_USERNAME/cicd-github-actions:latest
docker run -p 5000:5000 ghcr.io/YOUR_USERNAME/cicd-github-actions:latest
```

---

## ⚙️ GitHub Actions Workflows

| File | Trigger | Purpose |
|------|---------|---------|
| `ci.yml` | push to main/develop, PR | Full 5-stage pipeline |
| `pr-check.yml` | Pull Requests to main | Lint + test before merge |
| `nightly.yml` | Every night at midnight UTC | Scheduled health check |

---

## 🔒 Security Features

- Non-root Docker user (`appuser`)
- Multi-stage Docker build (smaller image)
- `GITHUB_TOKEN` used for registry auth (no manual secrets needed)
- Flake8 enforces clean code on every push

---

## 👤 Author

**Your Name**  
CodTech IT Solutions — DevOps Internship  
📧 your.email@example.com  
🔗 [GitHub](https://github.com/YOUR_USERNAME)

---

## 📄 License

Created as part of CodTech IT Solutions DevOps Internship Program.
