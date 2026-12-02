# FinGuard AI 2.0 — Manual Testing Checklist

These are local verification steps. They are not a claim that the project has been tested against your specific XAMPP installation.

## Setup and access
1. Start MySQL in XAMPP; import `database.sql` if the app user cannot create a database.
2. Install `requirements.txt`, optionally install `requirements-advanced.txt`, then run `python app.py`.
3. Confirm `/` displays the public landing page.
4. Sign in as `officer` / `Bank@123`; confirm the officer dashboard opens.
5. Sign out, sign in as `admin` / `Admin@123`; confirm User Administration is available.
6. Sign in as a Credit Officer and attempt `/users`; confirm access is denied.
7. Confirm protected pages redirect unauthenticated users to login.

## Credit assessment and model
8. Create an assessment with valid values; confirm a result with model estimate, risk band, EMI and FOIR.
9. Try zero income, zero loan amount, zero tenure and out-of-range credit score; confirm validation messages.
10. Confirm customer appears in Customer 360° and the assessment register.
11. Open the Model Comparison Lab; confirm four classifiers and Accuracy, Precision, Recall, F1 and ROC-AUC are displayed.
12. If SHAP is installed, confirm local feature contributions appear on the assessment result; otherwise confirm the graceful unavailable message.
13. Use the What-if Simulator; confirm it does not create a permanent assessment.
14. Test EMI calculator for positive interest and zero interest.

## Banking operations
15. Update application status in the pipeline and refresh; confirm it persists.
16. Upload a PDF/JPG/PNG document to an assessment; confirm unsupported extensions are rejected.
17. Download the uploaded document while logged in; confirm the download route is protected when signed out.
18. Change document verification status and add an officer note; confirm persistence.
19. Generate a repayment schedule from an assessment result; confirm duplicate schedule generation is prevented.
20. Mark a demo installment as paid; confirm status and paid date are updated.
21. Open Fraud Indicators; confirm applicable heuristic flags are listed and can be moved to Reviewed/Closed.
22. Open Portfolio Analytics; confirm monthly activity, pipeline mix, risk bands and repayment summary render.
23. Export the assessment register CSV and download an assessment PDF.
24. Confirm login/logout, assessment, document, application, repayment and export actions appear in Audit Trail.

## Responsive UI
25. Check desktop layout: fixed sidebar and main content should not overlap.
26. Check tablet width: sidebar should narrow and main content should remain visible.
27. Check mobile width: sidebar should become a stacked/horizontal navigation block without covering the page.

## Data and limitations
28. Confirm demo dataset and model are labelled synthetic.
29. Confirm no feature is described as a real bank bureau integration, live repayment feed, automated fraud determination or autonomous lending decision.
30. Back up `finguard_db` and `private_uploads/` before moving or upgrading the project.


## Security regression checks (added in this upgrade)

- [ ] POST forms without a valid CSRF token are rejected.
- [ ] The AI Assistant JSON POST includes the CSRF header and still responds when Ollama is running.
- [ ] Login rotates the session and sets a permanent session lifetime.
- [ ] Sign out uses POST and clears the session.
- [ ] Debug mode is off by default.
- [ ] Production startup fails when `SECRET_KEY` is not explicitly configured.
- [ ] Production mode does not create default demo users.
- [ ] Upload rejects unsupported extensions, mismatched file signatures and files larger than 8 MB.
- [ ] Uploaded files remain outside `static/` and cannot be downloaded without authentication.
- [ ] Attempted path traversal in a stored document name does not escape `private_uploads/`.
- [ ] `.env` and private upload contents are not included in the Git repository.
