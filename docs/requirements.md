# Assessment requirements status

Current on 2 December 2026. The rubric totals 60 marks: planning 10, Python logic 15, interface 15, testing/creativity 10, GitHub/documentation 10. Distinguished is the highest named tier; no grade is guaranteed.

| Requirement | Evidence and current status |
| --- | --- |
| User needs, sketches, palette and feature planning | docs/design.md: user needs, v1 and v3 wireframes, palette table, fonts and Pip's design plan |
| Product type, price, brand and date | Implemented and exercised in interface/browser checks |
| Price times multiplier calculation | Implemented; published EPA source rows and historical currency conversion recorded |
| Monthly spending and estimated CO2 dashboard | Implemented; month/year logic tested; desktop dashboard inspected |
| Badges and rules | Implemented and boundary-tested |
| Alternatives for each product type | Three shopping approaches per category plus named options with official source links; no unsupported ethical certification |
| Turtle footprint, leaf or badge | All three: `tools/draw_rewards.py` draws a leaf, a footprint and a badge rosette with Python turtle geometry; the dashboard shows each only when earned and replays the strokes |
| Lists, dictionaries, control structures, datetime and modular code | Implemented in logic, storage, accounts and interface modules |
| Interactive UI and live updates | Working local app; add/edit/delete and saved preferences tested |
| 10–15 varied purchases for testing | 15 labelled synthetic records in tests; none preloaded for real users |
| Creative additions | Pip the interactive plant pal (6 moods, 5 growth stages, tips, quotes, touch effects, Insights pop-up and mood bar), the Slate Studio layout with an interactive spotlight, rings and dust background, a tip after every purchase, motivational quotes, themes, high contrast, private accounts, wishlist and backups |
| Email account features | Email/password login, verification, reset and account-change workflows are implemented, covered by automated tests and checked end-to-end with email delivery |
| Thorough testing | 114 automated tests pass; browser review of the v3 interface and Pip recorded in docs/testing.md with screenshots |
| Genuine usability feedback and refinement | Feedback collected from five participants; see docs/usability-feedback.md |
| app.py and requirements.txt | Present; dependencies installed and checked |
| Detailed README | Project overview, compulsory-feature table, integration details, deployment instructions, live link and v3 screenshots |
| GitHub repository, naming and assessor access | Pending my actual repository and student details |
| Streamlit Cloud deployment | Public app deployed; external end-to-end checks, redeployment and provider backup restoration completed; live URL in README |
| Submission PDF | Pending my real name, registration number, school, repository and live links |

The real app has no demo workspace. Synthetic data belongs only in tests and in the separate browser QA database. Local accounts use SQLite; public mode requires PostgreSQL. Do not mark public deployment complete based on a local server or an example secrets file.
