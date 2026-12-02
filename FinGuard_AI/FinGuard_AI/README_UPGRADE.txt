FINGUARD AI 2.0 — MCA-LEVEL UPGRADE

This package builds on the FinGuard AI MySQL edition and adds:
- portfolio analytics and assessment CSV export
- four-classifier model comparison lab
- optional SHAP local explanation on assessment results
- private document upload/download and manual verification workflow
- repayment schedule simulation and payment-status monitoring
- rule-based fraud/anomaly indicators for human review
- Admin-only officer account management and role-aware navigation
- PDF assessment report generation
- responsive sidebar/main-content layout corrections

See README.md for full setup, account credentials, configuration and limitations.

All included applicant data and ML labels are synthetic. The anomaly rules are prompts for verification, not findings of fraud. Document verification and repayment events are manual/simulated. This is an academic decision-support prototype, not a real bank lending system.


LOCAL AI: Qwen 2.5 0.5B through Ollama. Start Ollama and run `ollama list` to verify the model. Configure OLLAMA_MODEL=qwen2.5:0.5b if needed. Sign in and use the FinGuard AI Assistant sidebar item for chat, risk explanations, Customer 360 summaries, document analysis, financial report explanation and banking knowledge. See README.md section 9.
