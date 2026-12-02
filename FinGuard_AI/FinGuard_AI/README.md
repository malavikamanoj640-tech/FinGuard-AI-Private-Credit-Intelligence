# FinGuard AI — Private Credit Intelligence Platform

A Flask + MySQL academic banking prototype for preliminary credit-risk modelling, affordability analysis, customer records, application workflow, manual document verification, repayment simulation, rule-based exception indicators, portfolio analytics and officer access management.

**Visual theme:** Midnight Plum & Champagne  
**Backend:** Python / Flask  
**Database:** MySQL (`finguard_db`)  
**Frontend:** Bootstrap 5, custom CSS and Chart.js  
**Machine learning:** scikit-learn Random Forest with a model-comparison lab  
**Local AI:** Ollama with `qwen2.5:0.5b` (optional; the rest of the application works without Ollama)

> **Academic-use notice:** This is a learning and portfolio prototype. The included credit dataset is synthetic. Never enter real customer data or use its model output to make real lending decisions.

## Features

### Credit intelligence
- Preliminary model-estimated default-risk probability and Low / Moderate / High risk bands.
- EMI, current FOIR and post-loan FOIR calculations.
- What-if loan simulator and standalone EMI calculator.
- Customer 360° directory and profile with assessment history.
- Model comparison lab covering Logistic Regression, Random Forest, Extra Trees and Gradient Boosting.
- Optional SHAP local contribution view when the optional package is installed.

### Banking operations
- Application pipeline with Submitted, Under Review, Verified, Approved and Rejected workflow stages.
- Document Centre for PDF, PNG and JPEG uploads, private file storage, authenticated downloads and manual officer verification.
- Repayment monitor with generated demonstration schedules and demo payment statuses.
- Rule-based fraud/anomaly indicators for manual review; these are prompts, not fraud findings.
- Loan product catalogue, portfolio analytics, audit trail, officer account management, CSV export and PDF reports.

### FinGuard AI assistant
Six local Qwen assistant features are preserved:
1. General AI chat
2. Loan-risk explanation
3. Customer 360° summary
4. Document analysis
5. Financial-report explanation
6. Banking knowledge assistant

Qwen runs locally through Ollama. It is optional and does not change the model's stored probability or risk band. Assistant output is draft explanatory text and must be checked against source records.

## Requirements

- Windows 10/11 (the included batch launcher is Windows-oriented; manual setup also works on other platforms).
- Python 3.11–3.13 recommended.
- MySQL 8.x or a compatible XAMPP MySQL/MariaDB setup.
- Ollama is optional. To use the assistant, install Ollama and pull `qwen2.5:0.5b`.

## Run locally on Windows

1. Extract the repository to a normal folder, for example `D:\FinGuard_AI`.
2. Start MySQL in XAMPP. Apache is only needed if you use phpMyAdmin.
3. Import `database.sql` through `http://localhost/phpmyadmin` if your MySQL account cannot create databases. The app also attempts to initialise the schema on first startup.
4. Open Command Prompt or PowerShell in the project folder and create a virtual environment:

   ```bat
   py -3.13 -m venv venv
   venv\Scriptsctivate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and set your local MySQL details. Generate a strong local secret with:

   ```bat
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

   Paste the generated value into `SECRET_KEY` in `.env`. Never commit `.env`.

6. Run the application:

   ```bat
   python app.py
   ```

7. Open `http://127.0.0.1:5000`.

You can also use `run_finguard.bat` after creating the virtual environment. It activates the environment and launches Flask.

## Local demo accounts

When `APP_ENV=development` and `ENABLE_DEMO_USERS=true`, first-time database setup creates these local academic demo accounts:

| Role | Username | Password |
|---|---|---|
| Administrator | `admin` | `Admin@123` |
| Credit Officer | `officer` | `Bank@123` |

Change both passwords immediately if you keep the accounts. Demo account creation is disabled automatically when `APP_ENV=production`; do not deploy with these credentials.

## Environment configuration

The application loads `.env` from the project folder. Common settings:

| Variable | Default | Purpose |
|---|---|---|
| `APP_ENV` | `development` | Use `production` for deployment configuration |
| `SECRET_KEY` | generated for local process | Required explicitly in production |
| `MYSQL_HOST` | `localhost` | MySQL host |
| `MYSQL_PORT` | `3306` | MySQL port |
| `MYSQL_USER` | `root` | MySQL username |
| `MYSQL_PASSWORD` | empty | MySQL password; set a password for non-local use |
| `MYSQL_DATABASE` | `finguard_db` | Database name |
| `ENABLE_DEMO_USERS` | `true` | Local-only demo account creation |
| `SESSION_COOKIE_SECURE` | `false` | Set `true` when served over HTTPS |
| `FLASK_HOST` | `127.0.0.1` | Bind address; keep loopback for local use |
| `FLASK_PORT` | `5000` | Local web port |
| `FLASK_DEBUG` | `false` | Debug mode is off by default |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Local Ollama endpoint |
| `OLLAMA_MODEL` | `qwen2.5:0.5b` | Installed Ollama model name |
| `OLLAMA_TIMEOUT` | `120` | Assistant request timeout in seconds |

For a production environment, configure `APP_ENV=production`, a strong externally managed `SECRET_KEY`, HTTPS, `SESSION_COOKIE_SECURE=true`, a least-privilege MySQL account, and a production WSGI server. Do not expose Flask's development server to the public internet.

## Database

`database.sql` creates the database and the core tables: `users`, `customers`, `assessments`, `audit_logs`, `loan_products`, `documents`, `repayments`, `fraud_flags` and `notifications`. The application includes compatibility checks for selected earlier schema versions. Back up an existing database before upgrading.

## Security and privacy notes

- CSRF protection is enabled for HTML forms and the JSON AI endpoint.
- Session cookies are HttpOnly and SameSite=Lax; secure-cookie mode can be enabled for HTTPS.
- Login clears the prior session before establishing the authenticated session.
- Security response headers are applied by Flask.
- Uploaded files are size-limited, extension-checked and signature-checked for PDF/PNG/JPEG, stored outside the static web directory, and downloaded only through an authenticated route.
- `.env`, private uploads, virtual environments, Python caches and local runtime files are excluded by `.gitignore`.
- Demo users are created only in development mode when explicitly enabled.

This is not a formal security certification. Before any real deployment, add an external security review, rate limiting, operational monitoring, backups, HTTPS termination, access policy review and a dedicated private document-storage service.

## Dataset and responsible use

`dataset/synthetic_credit_risk.csv` contains synthetic demonstration data. The bundled Random Forest model is trained on synthetic labels and is suitable only for an MCA demonstration, not real underwriting. Model-comparison metrics describe performance on this synthetic dataset and must not be represented as real bank performance.

The fraud/anomaly centre uses simple rules and is not a fraud-detection model or a fraud finding. Document status is manually entered by an officer; the application does not authenticate identity documents. PDF text extraction is best-effort; scanned documents may require separately configured OCR. Repayment schedules and payment statuses are simulated, not live bank transactions.

FinGuard AI is a **decision-support prototype**. It must not autonomously approve or reject applications or replace bank policy, verified bureau data, KYC checks, underwriting or authorized human judgement.

## Optional Qwen setup

1. Install and start Ollama.
2. Run `ollama pull qwen2.5:0.5b` once if the model is not installed.
3. Confirm it appears in `ollama list`.
4. Start FinGuard AI and open **FinGuard AI Assistant** after signing in.

If Ollama is unavailable, the other application modules remain usable. Qwen 0.5B is a compact model and may produce shallow or incorrect explanations. Verify every statement against the source data.

## Tests and development

Install test dependencies and run:

```bat
pip install -r requirements-dev.txt
pytest -q
python -m compileall -q .
```

See `TESTING_CHECKLIST.md` for manual end-to-end checks and `PROJECT_REPORT.md` for the academic project report. `requirements-advanced.txt` contains optional SHAP support.

## Repository contents

- `app.py` — Flask routes, database integration, credit model orchestration and local AI integration.
- `config.py`, `.env.example` — configuration defaults and safe environment template.
- `database.sql` — MySQL schema and sample product records.
- `models/` — bundled model and model-training script.
- `dataset/` — synthetic dataset for academic demonstration.
- `templates/`, `static/` — existing Midnight Plum & Champagne UI.
- `private_uploads/` — private runtime storage; contents are ignored by Git.
- `PROJECT_REPORT.md`, `TESTING_CHECKLIST.md` — academic documentation and manual verification plan.
