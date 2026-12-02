# FinGuard AI 2.0 — MCA Project Report Blueprint

## 1. Project title
**FinGuard AI: Explainable AI-Based Credit Intelligence and Loan Operations Management System**

## 2. Abstract
FinGuard AI is an academic web-based decision-support prototype for preliminary loan-risk assessment and credit operations. It combines a supervised classification model with EMI and Fixed Obligation to Income Ratio (FOIR) calculations, customer-level assessment history, a what-if simulator, manual document verification, a loan application workflow, rule-based anomaly indicators, repayment schedule simulation, portfolio analytics and officer audit logging. The system is implemented using Python Flask and MySQL, with a responsive Bootstrap interface. It is designed to demonstrate the integration of machine learning, financial calculations, relational database design and role-aware workflow management. It does not make autonomous lending decisions.

## 3. Problem statement
Preliminary credit assessment can involve repetitive calculations, fragmented customer context and multiple hand-offs between customer information, supporting documents and application status. This project demonstrates a centralized prototype that organizes the information, provides a model-estimated risk indicator and records review activity for an authorized human officer.

## 4. Objectives
- Develop a public landing page and secure officer workspace.
- Store officer, customer, assessment, document and repayment data in MySQL.
- Estimate preliminary default risk using a supervised classification model.
- Calculate reducing-balance EMI, current FOIR and post-loan FOIR.
- Compare multiple classification algorithms using a fixed holdout experiment.
- Display local SHAP feature contributions when the optional dependency is installed.
- Maintain customer 360° profiles and longitudinal assessment history.
- Simulate affordability changes through a what-if interface.
- Manage application workflow, document verification and officer remarks.
- Generate rule-based exception indicators for manual review.
- Simulate repayment schedules and payment status tracking.
- Provide portfolio analytics, PDF/CSV exports and an audit trail.
- Restrict user account creation to an administrator role.

## 5. Technology stack
- Frontend: HTML5, CSS3, Bootstrap 5, JavaScript, Chart.js
- Backend: Python, Flask
- Database: MySQL using XAMPP / phpMyAdmin
- ML/data processing: scikit-learn, NumPy, pandas, joblib
- Explainability: SHAP (optional installation)
- Reporting: ReportLab PDF and CSV export

## 6. System modules
1. Public product landing page and officer authentication
2. Role-aware officer workspace and portfolio dashboard
3. Customer 360° directory and profile
4. Preliminary credit-risk assessment
5. EMI, current FOIR and post-loan FOIR calculation
6. Rule-based risk indicators and optional SHAP local explanation
7. What-if loan scenario simulator and EMI calculator
8. Loan product catalogue with illustrative terms
9. Application pipeline: Submitted, Under Review, Verified, Approved, Rejected
10. Document upload, private storage and manual verification status
11. Rule-based anomaly/fraud-indicator review centre
12. Repayment schedule generation and simulated payment monitoring
13. Portfolio analytics and model comparison lab
14. Admin-only officer account management
15. Audit trail and PDF/CSV report exports

## 7. Machine-learning methodology
The bundled synthetic dataset contains applicant and loan attributes such as age, monthly income, employment type, experience, requested amount, tenure, existing EMI, credit score, existing loans and previous default disclosure. A stratified train/test split is used in the training script. The bundled Random Forest classifier returns a probability estimate for the positive synthetic label. The application maps this probability to demonstration risk bands: LOW below 0.35, MODERATE from 0.35 to below 0.65, and HIGH at or above 0.65.

The model comparison lab trains Logistic Regression, Random Forest, Extra Trees and Gradient Boosting on the same fixed split and reports accuracy, precision, recall, F1 and ROC-AUC. SHAP TreeExplainer can provide local feature contributions for the packaged tree model when installed. Rule-based indicators are presented separately and must not be confused with SHAP contributions.

## 8. Financial calculations
The monthly interest rate is the annual nominal rate divided by 12. EMI is calculated using the standard reducing-balance formula. Current FOIR is existing monthly EMI divided by monthly income multiplied by 100. Post-loan FOIR adds the proposed EMI to existing EMI before dividing by monthly income. These are indicative calculations; a real lender may apply additional policy definitions and verified obligations.

## 9. Database design
- `users`: officer credentials, role and creation timestamp
- `customers`: reusable customer profile and declared financial attributes
- `assessments`: submitted features, model estimate, financial metrics and application status
- `loan_products`: illustrative product catalogue and limits
- `documents`: private uploaded file metadata, verification status and officer note
- `repayments`: simulated EMI installment schedule and payment status
- `fraud_flags`: rule-based indicators and manual review status
- `audit_logs`: officer activity history
- `notifications`: reserved table for future notification expansion

## 10. Research gap and implementation contribution
A useful academic gap for this project is the separation of model prediction from affordability calculations and operational review. A model score alone does not explain the complete application context. FinGuard AI demonstrates an integrated workflow where a model-estimated risk signal is viewed alongside EMI/FOIR, customer history, supporting-document status, exception indicators and officer workflow events. This is a system-integration contribution, not a claim of a novel machine-learning algorithm.

## 11. Validation and testing
- Verify required fields, positive income/loan amount/tenure and credit-score range.
- Verify EMI calculation against hand-calculated examples, including zero interest.
- Confirm the classifier returns a probability between zero and one.
- Compare four classifiers on a reproducible stratified holdout split.
- Confirm new assessment records persist in MySQL and appear in customer history.
- Confirm application status changes persist and create audit records.
- Upload supported file types and reject unsupported file extensions.
- Confirm document download requires officer authentication and manual status changes persist.
- Generate a repayment schedule once per assessment and test marking an installment paid.
- Confirm due-date processing marks past-due unpaid installments as overdue.
- Confirm fraud indicator rules create review records and status updates persist.
- Confirm only Admin can create user accounts.
- Confirm PDF and CSV exports contain the selected assessment data.
- Test desktop, tablet and mobile navigation widths.

## 12. Responsible use, limitations and ethics
The dataset and labels are synthetic. Model evaluation metrics do not establish real-world banking performance or suitability. Sample product rates and limits are illustrative, not official bank terms. SHAP values explain the model output but do not establish causation. Rule-based flags are prompts for verification, not findings of fraud. Document verification is manual; the prototype does not perform OCR, identity authentication, malware scanning or statement parsing. Repayment schedules and payment events are simulated; there is no live payment gateway or bank integration. The audit trail is not tamper-proof. This prototype must not be used for real lending decisions or store real customer personal/financial data. Authorized human review, current institutional policy, verified documents and appropriate legal/compliance controls remain essential.

## 13. Future scope
- Maker-checker approval and fine-grained permissions
- Real OCR and document tamper/malware checks in a controlled environment
- Secure bureau/provider integrations where authorized
- Model drift monitoring, fairness analysis and version registry
- Notification delivery and scheduled background jobs
- Automated unit/integration tests, CSRF protection, HTTPS and deployment hardening
- Database migration management and immutable audit storage
