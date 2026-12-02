# GitHub publication checklist

Before making this repository public:

- [ ] Review every file for credentials, personal data and real customer records.
- [ ] Confirm `.env` is not staged; only `.env.example` belongs in Git.
- [ ] Confirm `private_uploads/` contains only `.gitkeep`.
- [ ] Do not commit a local MySQL dump containing real data.
- [ ] Run `pip install -r requirements-dev.txt`, `python -m compileall -q .` and `pytest -q`.
- [ ] Run the manual checklist in `TESTING_CHECKLIST.md` against a fresh local database.
- [ ] Add genuine application screenshots to a `screenshots/` folder if desired; do not use fabricated screenshots.
- [ ] Choose and add an explicit open-source licence only if you intend to grant reuse rights. Without a licence, default copyright restrictions apply.
- [ ] Use a public repository description that clearly calls this an academic decision-support prototype using synthetic data.

A public GitHub repository is source-code publication, not a public production deployment. Keep the running application bound to localhost unless it is deployed behind a properly configured production stack.
