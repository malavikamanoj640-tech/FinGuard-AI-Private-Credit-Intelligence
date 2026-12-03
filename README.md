# FinGuard AI – Private Credit Intelligence Platform

An AI-powered academic banking application designed to support preliminary credit-risk assessment, customer analysis, document management and lending workflow operations.

**FinGuard AI** combines Python, Flask, MySQL, Machine Learning and optional local Qwen AI to demonstrate how technology can support private-credit operations through an integrated banking dashboard.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--learn-green)
![AI](https://img.shields.io/badge/AI-Ollama%20%7C%20Qwen-purple)

## Project Overview

FinGuard AI is an MCA-level academic project that demonstrates a private-credit intelligence workflow. It brings customer information, preliminary credit-risk estimates, loan affordability calculations, document verification and portfolio insights together in one application.

The platform uses a **Midnight Plum & Champagne** visual theme and provides role-based access for administrators and credit officers.

## Key Features

### 1. Credit Intelligence
- Preliminary machine-learning-based credit-risk estimation.
- Low, Moderate and High risk categories.
- EMI and FOIR calculations.
- Loan affordability analysis.
- What-if loan simulation.
- Model comparison laboratory.

### 2. Customer 360°
- Customer directory and individual profiles.
- Customer assessment history.
- Consolidated customer information.
- Credit application tracking.

### 3. Document Centre
- Upload PDF, PNG and JPEG documents.
- Private document storage.
- Authenticated document downloads.
- Manual document verification and officer notes.

### 4. Banking Operations
- Application pipeline and status tracking.
- Loan product catalogue.
- Repayment schedule monitoring.
- Rule-based fraud and anomaly review indicators.
- Audit trail and officer account management.

### 5. Analytics and Reporting
- Portfolio analytics dashboard.
- Credit assessment history.
- CSV exports and PDF reports.
- EMI calculator and loan simulator.

### 6. Local AI Assistant
Optional integration with **Ollama and Qwen 2.5 (0.5B)**.

The assistant supports:
- General banking-related questions.
- Loan-risk explanations.
- Customer 360° summaries.
- Document analysis.
- Financial-report explanations.
- Banking knowledge assistance.

The AI assistant runs locally through Ollama. Its responses are explanatory suggestions and should be checked against source records.

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, Flask |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Machine Learning | Scikit-learn, Pandas, NumPy |
| AI Integration | Ollama, Qwen 2.5 (0.5B) |
| Model Storage | Joblib |
| Reporting | ReportLab, CSV |
| Security | Flask-WTF CSRF protection, password hashing, session controls |

## Project Structure

```text
FinGuard_AI/
│
├── app.py
├── config.py
├── database.sql
├── requirements.txt
├── requirements-dev.txt
├── requirements-advanced.txt
├── .env.example
├── .gitignore
├── README.md
│
├── dataset/
│   └── synthetic_credit_risk.csv
│
├── models/
│   ├── credit_risk_model.pkl
│   └── train_model.py
│
├── templates/
│   ├── dashboard.html
│   ├── customers.html
│   ├── customer_profile.html
│   ├── assessment.html
│   ├── documents.html
│   ├── analytics.html
│   ├── fraud_review.html
│   └── ...
│
├── static/
│   ├── css/
│   └── js/
│
├── private_uploads/
│
├── tests/
│   └── test_security.py
│
├── PROJECT_REPORT.md
└── TESTING_CHECKLIST.md
```

## Installation and Setup

### Prerequisites

- Python 3.11 or later.
- MySQL 8.x or XAMPP MySQL/MariaDB.
- Git (for cloning the repository).
- Ollama (optional, for local AI features).

### Step 1 – Clone the Repository

```bash
git clone https://github.com/malavikamanoj640-tech/FinGuard-AI-Private-Credit-Intelligence.git
cd FinGuard-AI-Private-Credit-Intelligence
```

### Step 2 – Create a Virtual Environment

**Windows:**

```bash
py -3.13 -m venv venv
venv\Scripts\activate
```

### Step 3 – Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4 – Configure the Database

1. Start MySQL using XAMPP.
2. Open phpMyAdmin.
3. Import `database.sql`.
4. Configure your local database credentials in the `.env` file.

### Step 5 – Configure Environment Variables

Copy `.env.example` to `.env` and update the settings.

Generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set the generated value as `SECRET_KEY` in `.env`.

**Never upload your `.env` file or private customer documents to GitHub.**

### Step 6 – Run the Application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Optional: Configure Local Qwen AI

1. Install Ollama.
2. Open a terminal.
3. Download the model:

```bash
ollama pull qwen2.5:0.5b
```

4. Confirm installation:

```bash
ollama list
```

5. Start Ollama and launch FinGuard AI.

The main application modules can operate without Ollama; the AI assistant requires the local Ollama service.

## Demo Accounts

For local academic testing, demo accounts can be created when development mode and demo-user creation are enabled.

| Role | Username | Password |
|---|---|---|
| Administrator | `admin` | `Admin@123` |
| Credit Officer | `officer` | `Bank@123` |

These are demonstration credentials only. Change them before sharing the application and never use them in a public deployment.

## Security and Privacy

The project includes:
- Password hashing.
- CSRF protection.
- Session security controls.
- Upload size and file-type validation.
- Private document storage.
- Authenticated document access.
- Security response headers.
- Environment-based configuration.

This project is an academic prototype, not a formally security-audited banking application. Additional security assessment is necessary before deployment.

## Responsible Use Disclaimer

FinGuard AI is developed strictly for **academic, learning and portfolio demonstration purposes**.

- The included credit-risk dataset is synthetic.
- Model outputs are estimates, not actual credit decisions.
- Fraud indicators are rule-based review prompts, not confirmed fraud findings.
- Repayment schedules and payment statuses are simulated.
- Document verification is performed manually by an authorized officer.
- AI-generated explanations may contain errors and require verification.

FinGuard AI does not replace bank policies, verified credit-bureau information, KYC checks, professional underwriting or authorized human judgement.

## Testing

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run automated tests:

```bash
pytest -q
```

Compile Python files:

```bash
python -m compileall -q .
```

Refer to `TESTING_CHECKLIST.md` for manual testing steps.
---
<img width="1820" height="907" alt="image" src="https://github.com/user-attachments/assets/c01af7f4-dbbc-410c-b81c-f05e49de5136" />

<img width="1096" height="847" alt="image" src="https://github.com/user-attachments/assets/e0d70197-9b04-4a92-adc2-e4c5b98557e0" />

<img width="1887" height="867" alt="image" src="https://github.com/user-attachments/assets/960f130f-c6a9-4c84-a11f-0e252a6c34f2" />

<img width="1882" height="912" alt="image" src="https://github.com/user-attachments/assets/0dc4fd99-964c-425a-b9f1-44588cc8d0a3" />

<img width="1862" height="911" alt="image" src="https://github.com/user-attachments/assets/6a06cb9a-049e-46bc-957f-deaabfea95ec" />


## Project Information

**Project:** FinGuard AI – Private Credit Intelligence Platform  
**Category:**  Banking Technology  
**Developer:** Malavika Manoj  


---

⭐ If you find this project interesting, consider starring the repository.

