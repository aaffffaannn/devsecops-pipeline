# 🔐 DevSecOps CI/CD Pipeline with Security Scanning

[![DevSecOps Pipeline](https://github.com/aaffffaannn/devsecops-pipeline/actions/workflows/devsecops.yml/badge.svg)](https://github.com/aaffffaannn/devsecops-pipeline/actions/workflows/devsecops.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED)](https://www.docker.com/)

A fully automated **DevSecOps CI/CD pipeline** built with GitHub Actions that integrates security scanning at every stage of the software delivery lifecycle. Security is not an afterthought — it's built directly into the pipeline.

## Pipeline Overview

```
Push Code → SAST Scan → Unit Tests → Build Image → Container Scan → Summary
              │               │             │              │
           Bandit          pytest        Docker          Trivy
         (Python SAST)   (coverage)    (multi-stage)  (CVE scan)
              │               │             │              │
           ❌ Fail on       ❌ Fail on    ❌ Fail on    ❌ Fail on
           Medium+         test fail     build error   CRITICAL/HIGH
           severity                                      CVEs
```

## Pipeline Stages

### Stage 1 — SAST (Static Application Security Testing)
**Tool:** [Bandit](https://bandit.readthedocs.io/)

Bandit scans Python source code for common security vulnerabilities before anything is built or deployed:
- Hardcoded passwords or secrets
- Use of insecure functions (eval, exec, pickle)
- SQL injection risks
- Insecure use of cryptography
- Command injection vulnerabilities

Fails the pipeline if **Medium or higher severity** issues are found.

### Stage 2 — Unit Tests
**Tool:** [pytest](https://pytest.org/) + pytest-cov

Runs the full test suite with code coverage reporting. Ensures functional correctness before the image is built.

### Stage 3 — Docker Build
**Tool:** Docker (multi-stage build)

Builds a production-ready Docker image using security best practices:
- Multi-stage build (smaller final image)
- Non-root user (`appuser`) to run the application
- Minimal base image (`python:3.12-slim`)
- Health check built in

### Stage 4 — Container Vulnerability Scan
**Tool:** [Trivy](https://trivy.dev/) by Aqua Security

Scans the built Docker image for known CVEs (Common Vulnerabilities and Exposures) across:
- OS packages (Debian/Alpine)
- Python dependencies
- Application libraries

**Fails the pipeline** if any **CRITICAL or HIGH** severity vulnerabilities are found that have available fixes.

## Project Structure

```
devsecops-pipeline/
├── .github/
│   └── workflows/
│       └── devsecops.yml      # Full CI/CD pipeline definition
├── app/
│   └── main.py                # Flask API application
├── tests/
│   └── test_app.py            # Unit tests with pytest
├── Dockerfile                 # Multi-stage, security-hardened Docker build
├── requirements.txt           # Python dependencies
├── .gitignore
└── README.md
```

## Security Features

| Feature | Tool | What it catches |
|---------|------|-----------------|
| SAST | Bandit | Insecure code patterns in Python |
| Unit Testing | pytest | Functional regressions |
| Multi-stage Docker build | Docker | Reduced attack surface |
| Non-root container user | Docker | Privilege escalation |
| Container CVE scanning | Trivy | Known OS & library vulnerabilities |
| Artifact retention | GitHub Actions | Audit trail for all reports |

## Running Locally

### Run the Flask app
```bash
pip install -r requirements.txt
python app/main.py
```

### Run tests
```bash
pip install pytest pytest-cov
pytest tests/ -v --cov=app
```

### Run SAST scan
```bash
pip install bandit
bandit -r app/ --severity-level medium
```

### Build and scan Docker image
```bash
docker build -t devsecops-demo:latest .
trivy image devsecops-demo:latest --severity CRITICAL,HIGH
```

## Why DevSecOps?

Traditional CI/CD pipelines focus only on building and deploying code. DevSecOps integrates security at every stage — also known as "shifting left" on security. This means:

- Security issues are caught **earlier** when they're cheaper to fix
- Every commit is automatically scanned — no manual security reviews needed
- Failed builds create a clear audit trail
- Security reports are stored as artifacts for compliance purposes

This pipeline demonstrates the core principles of **NIST SP 800-218 (Secure Software Development Framework)** and supports compliance with frameworks like **ISO 27001 (A.14.2 — Security in development)**.

## Author

**Affan Bin Adnan**
DevOps & Cybersecurity | EduQual Level 4 | ISO 27001 Lead Implementer & Auditor
[LinkedIn](https://www.linkedin.com/in/affan-bin-adnan-/) • [GitHub](https://github.com/aaffffaannn)

## License

MIT License — see [LICENSE](LICENSE) for details.
