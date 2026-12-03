# Rubric coverage (Appendix A, 60 marks)

Current on 3 December 2026. I mapped each rubric descriptor to the evidence a marker can open. Marks are awarded by the
assessor; this page only shows where I aimed to meet each Distinguished descriptor.

## 1 · Understand the problem & plan your design (10)

| Distinguished descriptor | Evidence |
| --- | --- |
| Deep, creative exploration of user needs | [design.md §1–3](design.md): users, pain points, emotions (awareness, empowerment, fun, not guilt) |
| Clear sketches / wireframes | [Feature mind-map](media/feature-mindmap.svg), [dashboard wireframe](media/wireframe-dashboard.svg), Insights pop-up and page-map wireframes in [design.md](design.md); Canva deck slides 3–5 |
| Thoughtfully chosen colour palette and layout | [design.md §5](design.md): palette table with an **Earth** theme in the brief's forest green, wheat and soil brown; font and layout rationale |
| Compulsory + creative optional features planned | [design.md §4](design.md): must-have and nice-to-have table, each mapped to where it is built |

## 2 · Build your Python logic (15)

| Distinguished descriptor | Evidence |
| --- | --- |
| Clear, modular logic | One job per module: `logic.py` (calculations), `insights.py`, `journey.py`, `mascot.py`, `storage.py`, `accounts.py`; small functions such as `impact()`, `summary()`, `badges()` |
| Well-structured data (lists, dicts) | Purchases are a **list of dicts** (product type, price, brand, date, estimate); the catalog is a **dict** of product types with multiplier, `lower_impact` flag and an `alternatives` list (`data/product_catalog.json`) |
| Correct, thoughtful calculations | `price × multiplier` with `Decimal` and half-up rounding; sourced USEEIO factors converted to INR; month/year boundaries; 22 logic tests |
| Rules for badges & suggestions | `logic.badges()`: Eco Saver, Low Impact Shopper, Repair Champion; three alternatives per product type plus named options in `data/alternative_links.json` |
| Creative touches | Pip's mood score and growth stages (`mascot.py`), eco points and levels (`journey.py`), everyday equivalents, wishlist |
| Well-commented | A docstring on every function and module, plus inline comments where the rules need explaining |

## 3 · Build an interactive Streamlit interface (15)

| Distinguished descriptor | Evidence |
| --- | --- |
| Highly interactive, colourful UI | Four themes (Normal, Day, Night, **Earth**) plus high contrast; buttons, select boxes, number inputs, goal **sliders**, **checkboxes** (high contrast, motion, delete confirmation), date input, page bar, Pip's touch reactions |
| Well-organised layout | Inputs at the top of the dashboard, monthly dashboard in the centre, badges, Turtle drawings and tips in the side column ([wireframe](media/wireframe-dashboard.svg)) |
| Live updates | Animated month line with a control bar, hover tooltip and zoom scrubber; *Undo last entry* with *Put it back*; live estimate while typing; totals, badges, Turtle art and Pip's mood update on every purchase ([testing.md §2](testing.md)) |
| Turtle graphics | `tools/draw_rewards.py` draws a leaf and a badge rosette with Python `turtle`; the app replays each pen stroke |
| Friendly language, clear visual hierarchy | Large KPI numbers, `/01` section indexes, plain-language captions; Pip's encouraging comments instead of warnings |
| All compulsory features | See the compulsory-feature table in the [README](../README.md#-compulsory-features-from-the-brief) |

## 4 · Test & add creative features (10)

| Distinguished descriptor | Evidence |
| --- | --- |
| Thorough testing | 121 automated tests, including a 12-purchase new-user walkthrough through the real form; a page-by-page and Pip browser checklist ([testing.md](testing.md)) |
| Usability feedback acted on | Five participants ([usability-feedback.md](usability-feedback.md)); each comment's resulting change is listed |
| Creative features (eco tips, quotes, Turtle animations) | Random eco tip after every purchase, Pip's quotes, replayed Turtle strokes, Pip the plant pal, wishlist, Eco journey, Day/Night themes |
| Polished user experience | Bugs found in testing and their fixes ([testing.md §4](testing.md)) |

## 5 · GitHub repository & documentation (10)

| Distinguished descriptor | Evidence |
| --- | --- |
| Fully functional deployment | [Live Streamlit app](https://idai1021000527shopimpactaikavin-k-dm9anascfhnvcnwqpfxnda.streamlit.app/), redeployed from `main` |
| Clear README | [README](../README.md): project overview, features, screenshots of every page, integration details, deployment instructions, live link |
| Neat GitHub repo | `app.py`, `requirements.txt` and modules at the root; `data/`, `assets/`, `tools/`, `tests/`, `docs/`; GitHub Actions runs the tests |
| Repository name | `IDAI102_1000527_ShopImpactAI_Kavin-K` (IDAI102 + student ID + name) |

## Still to do before I submit

- I need to give `ai.assignments@wacpinternational.org` access to the repository, as the brief requires.
- I need to create the submission PDF with the GitHub link, my full name, registration number, CRS name, course name and school.
