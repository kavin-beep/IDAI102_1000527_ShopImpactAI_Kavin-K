<div align="center">

<img src="docs/media/banner-slate.svg" alt="ShopImpact — Shop mindful, grow greener. Pip the plant pal cheers in the centre of a slate studio layout." width="100%"/>

<p>
  <a href="https://github.com/kavin-beep/IDAI102_1000527_ShopImpactAI_Kavin-K/actions/workflows/tests.yml"><img src="https://github.com/kavin-beep/IDAI102_1000527_ShopImpactAI_Kavin-K/actions/workflows/tests.yml/badge.svg" alt="GitHub Actions test status"/></a>
  <img src="https://img.shields.io/badge/Python-3.12-DCE6EA?style=flat-square&logo=python&logoColor=3E4B53&labelColor=3E4B53" alt="Python 3.12"/>
  <img src="https://img.shields.io/badge/Streamlit-1.55-DCE6EA?style=flat-square&logo=streamlit&logoColor=FF4B4B&labelColor=3E4B53" alt="Streamlit 1.55"/>
  <img src="https://img.shields.io/badge/Python_Turtle-artwork-9FD8B4?style=flat-square&labelColor=3E4B53" alt="Python Turtle artwork"/>
  <img src="https://img.shields.io/badge/Mascot-Pip_the_plant_pal-F7D46B?style=flat-square&labelColor=3E4B53" alt="Mascot: Pip the plant pal"/>
  <img src="https://img.shields.io/badge/Neon-PostgreSQL-DCE6EA?style=flat-square&logo=postgresql&logoColor=white&labelColor=3E4B53" alt="Neon PostgreSQL"/>
  <img src="https://img.shields.io/badge/Tests-114%20passing-9FD8B4?style=flat-square&labelColor=3E4B53" alt="114 tests passing"/>
</p>

### 🌐 [Open the live Streamlit app →](https://idai1021000527shopimpactaikavin-k-cefqvmssqhbckbs4renald.streamlit.app/)

<sub><a href="https://canva.link/v8iiqeb2k0bxb1g">Canva deck (21 slides)</a> · <a href="docs/design.md">Design &amp; wireframes</a> · <a href="docs/testing.md">Test evidence</a> · <a href="docs/deployment.md">Deployment guide</a> · <a href="docs/requirements.md">Rubric coverage</a></sub>

</div>

---

## 🛍️ Project overview

**ShopImpact** turns everyday shopping into a calm, gallery-like habit journal. You log what you buy (product type, brand,
price, date), watch a **live CO₂e estimate** as you type, review a **monthly dashboard** of spending and impact, earn
**badges** and **Python Turtle artwork** for eco-friendly choices, explore **greener alternatives**, and look after
**Pip**, a cheerful potted-plant pal with white gloves and red sneakers. Pip stands centre stage on the home page,
lives in the corner of every page, gives tips when you tap it, and **grows new leaves and flowers** when you stay inside
your goals. ShopImpact implements **Scenario 1 (ShopImpact Conscious Shopping Dashboard)** of the Year 1 Python
Programming assessment.

### Problem statement

I built ShopImpact for people who find it hard to see the possible environmental impact of everyday purchases, how much
they spend over time, and which lower-impact alternatives are practical. ShopImpact presents these ideas in a simple,
private shopping journal and never pretends that rough estimates are exact product measurements.

### Objectives

- Record purchases, edit or delete them, and review monthly spending and estimated impact.
- Explain broad category estimates and everyday equivalents clearly.
- Encourage reuse, repair and a mindful 7-day wishlist **without guilt**, using a friendly companion instead of warnings.
- Provide private, persistent accounts and usable export, import and backup tools.
- Verify the implementation with 114 automated tests and recorded browser checks.

### Who I designed it for

Students, young adults and eco-curious families who want a plain-language overview of their shopping habits, with no
specialist carbon-accounting knowledge. The layout works on desktop and narrow mobile screens. The emotions I designed
for are **awareness, empowerment and fun**, not guilt.

> **An estimate, with a clear purpose.** CO₂e means carbon dioxide equivalent. ShopImpact estimates impact as
> **price × category factor**. It does not measure a specific product's actual emissions.

| Built with | Persistence | Checks | Release |
| :---: | :---: | :---: | :---: |
| Python 3.12 · Streamlit · Altair · Turtle | SQLite / Neon PostgreSQL | 114 tests passed locally · 2 Dec 2026 | Streamlit Community Cloud, deploys from `main` |

---

## ✨ Key features

### 🧾 Compulsory features from the brief

| Brief requirement | Where it lives in ShopImpact |
| --- | --- |
| Input fields: product type, price, brand | **Dashboard → Add a purchase** (plus purchase date), with category icons and validation |
| Real-time CO₂ impact calculation | A **live preview strip** recalculates `price × category multiplier` on every change |
| Monthly dashboard of total spend and CO₂ | The hero's *This month* strip, KPI cards, category bars and donut, goal rings and a month-in-a-sentence summary |
| Fun badges ("Eco Saver", "Low Impact Shopper") | Fixed monthly rules in `logic.badges()` (plus *Repair Champion*), shown with a Turtle rosette |
| Greener alternatives for each product type | Three ideas per category, named reuse and repair options with official links, and a *Compare a different choice* tool |
| Turtle graphic for eco-friendly choices | `tools/draw_rewards.py` draws a **leaf**, a **footprint** and a **badge rosette** with Python `turtle`. The dashboard shows each one only when it is earned and replays the pen strokes in order |

### 🪴 Pip, the interactive plant pal

- **A pet icon in the bottom-right corner.** Tap it and Pip **pops out** with a greeting that uses your name. Pip also stands **centre stage on the home page**; tap Pip there for a tip.
- **Tap Pip** for a fresh eco tip (mood-aware tips come first), press **✨ Quote** for a motivational quote, and **🤗 Pet** or **press and hold** for a hug.
- **Touch effects:** stroke Pip to tickle its leaves (heart eyes), double-tap to make Pip **hide behind its gloves**, tap five times quickly to make Pip **dizzy**, or leave it alone and it **dozes off** (Zzz). Pip's **eyes follow your pointer**, it tilts in 3D, its gloves wave, and taps send out ripples and floating hearts.
- **Expressions that follow your goals:** *Thriving* 🤩 → *Happy* 😊 → *Calm* 🙂 → *Worried* 😟 → *Sad* 😢 → *Wilting* 🥀. Pip's mood score falls when estimated CO₂e **or** spending goes past your goals. Its leaves droop and turn brown, tears and sweat appear, **smog clouds** gather, and Pip says which goal you went over. When a new purchase changes its mood, Pip pops out to react.
- **Growth levels:** 🌰 Seed → 🌱 Seedling → 🪴 Sapling → 🌿 Leafy buddy → 🌸 Blooming champion. Each stage adds leaves, and the last one adds flowers. Each month within the CO₂e goal (+3) and within the spending goal (+1) helps Pip grow; a month over the CO₂e goal sets it back (−2). Reuse and repair choices (+1) and skipped wishlist items (+2) help too.
- **Insights pop-up:** opening **📈 Insights** brings Pip to the **centre of the screen** with its stage, a **pet mood bar**, a growth bar and a comment. The Insights page also has Pip's full **growth & mood** panel and a six-month **mood history** bar.

<div align="center"><img src="docs/media/v4/08-pip-moods-stages.png" alt="Pip's six moods from thriving to wilting, and its five growth stages from seed to blooming champion" width="92%"/></div>

### 🎨 "Slate Studio" interface

- **A gallery-style layout modelled on a modern 3D-studio landing page:** a thin **left rail** with a menu button (it opens the settings and goals drawer) and rotated quick links (*Pip*, *Insights*, *Goals*); a top bar with the **ShopImpact.** wordmark, an **underline nav** and a square **Add a purchase** button; a three-column hero with a **/03 index**, **Pip centre stage** on a soft spotlight, and a headline with a call to action; and a **This month | Turtle leaf | Tip of the day** strip along the bottom.
- **An interactive background:** a matte slate canvas with a soft **spotlight that follows the pointer**, faint **concentric rings** with parallax, slow **drifting dust** that moves out of the pointer's way, and **ripples** where you tap.
- **Type and surfaces:** DM Sans throughout, flat hairline panels, matte buttons, `/01`-style section indexes and gentle 3D tilt on tiles.
- **Themes:** *Normal* (slate studio), *Day* (misty light) and *Night* (charcoal with teal light). **High contrast** and an **Animated scenery** switch are in the drawer, and the device's reduced-motion setting is respected everywhere.

### ⏸️ Habits, not guilt

- **Mindful wishlist:** park a want for 7 days, then skip it (+25 eco points, money kept in your pocket) or buy it (it becomes a purchase with a fresh estimate).
- **Eco journey:** eco points, five levels, a reuse streak and lifetime milestones. **A random eco tip** appears after every purchase.
- **Everyday equivalents:** each month's estimate pictured as car kilometres, phone charges and tree-months, using US EPA factors.

### 🔐 Private accounts (sign-in logic unchanged)

- Email-or-username sign-in, recovery codes, optional email verification and reset links.
- Salted **Argon2id** password hashes, hashed sessions, rate limiting and protection against conflicting edits in two tabs.

---

## 🖼️ Screens

<table>
  <tr>
    <td width="50%"><img src="docs/media/v4/01-sign-in.jpg" alt="Sign-in page: slate cover with Pip cheering, beside the sign-in form, with the left rail"/><br/><sub><b>Sign in</b> — slate cover with Pip; sign-in logic unchanged</sub></td>
    <td width="50%"><img src="docs/media/v4/02-dashboard.jpg" alt="Home: wordmark, underline nav, month index, Pip centre stage, headline and call to action, and a this-month, Turtle leaf and tip strip"/><br/><sub><b>Home</b> — rail, nav, /03 index, Pip centre stage, this-month strip</sub></td>
  </tr>
  <tr>
    <td><img src="docs/media/v4/05-insights-popup.jpg" alt="Insights opens with Pip centred on screen, showing its growth stage, mood bar, growth bar and a comment"/><br/><sub><b>Insights pop-up</b> — Pip jumps to the centre with growth and mood</sub></td>
    <td><img src="docs/media/v4/06-growth-and-dock.jpg" alt="Pip's growth and mood panel with a pet mood bar and growth stages, and the corner dock open with Pip's greeting"/><br/><sub><b>Growth &amp; mood + corner dock</b> — pet mood bar, stages, greeting</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/media/v4/07-turtle-art.png" alt="Three Python Turtle drawings: a leaf, a footprint with a sprout and a scalloped badge rosette" width="80%"/><br/><sub><b>Python Turtle artwork</b> — leaf (reuse or repair choice) · footprint (month within the CO₂e goal) · rosette (badge earned). The app replays each pen stroke in order.</sub></td>
  </tr>
</table>

<details>
<summary><strong>🗂️ Previous design (v2, "Conscious Market Journal")</strong></summary>
<br/>
<img src="docs/media/shopimpact-demo.gif" alt="Walkthrough of the earlier cinematic version with market footage" width="92%"/>
<br/><sub>Kept for the design history in <a href="docs/design.md">docs/design.md</a>.</sub>
</details>

<sub>Screenshots use fictional purchases in an isolated local test account. The month shown is far over its spending goal, so Pip is wilting.</sub>

---

## ⚙️ How it works

<div align="center"><img src="docs/media/architecture.svg" alt="Architecture: browser, motion layer, Streamlit app, Python logic, reference data, accounts and database" width="100%"/></div>

```mermaid
flowchart LR
    A[Your account] --> B[Log a purchase]
    A --> W[Mindful wishlist]
    W -- buy --> B
    W -- skip --> J[Eco journey]
    B --> C[Python calculations]
    C --> D[Dashboard and Insights]
    C --> T[Turtle leaf, footprint, badge]
    C --> S[Pip: mood and growth]
    W --> S
    B --> J
    B --> E[(SQLite or PostgreSQL)]
    W --> E
    E --> D
    D --> F[CSV reports and JSON backups]
```

### 📐 Data and calculations

- **Emission factors:** final **USEEIO Supply Chain GHG Emission Factors v1.4.0** (Cornerstone Sustainability Data Initiative, October 2025), IPCC AR6 warming potentials and 2024 USD prices. INR factors use the World Bank 2024 annual-average exchange rate. Values, source rows, mappings and URLs live in `data/emission_sources.json` and `data/product_catalog.json`.
- **Pip's mood score:** `100 × (1 − pressure ÷ 2)`, where *pressure* is the larger of *CO₂e ÷ CO₂e goal* and *spend ÷ spending goal*. Exactly on the goal scores 50 (*Calm*). Skipped wishlist items add up to 10 points. Six score bands map to six expressions (`mascot.py`).
- **Everyday equivalents:** US EPA Greenhouse Gas Equivalencies Calculator factors (page updated 4 August 2026): 3.93 × 10⁻⁴ t CO₂e per average petrol-car mile, 1.24 × 10⁻⁵ t CO₂ per smartphone charge and 0.060 t CO₂ per urban tree seedling per year (`data/equivalents.json`). They picture the estimate; they are not measurements, offsets or savings.
- **Honest limits:** these are **rough reference estimates**. US sector averages, broad category mappings, a fixed historical exchange rate and unadjusted prices are not a validated India-specific footprint. New and reused versions use the same factor; no unsupported reuse discount is invented. See the [methodology and migration policy](docs/2026-update.md).

---

## 🧭 Pages

| Tab | What you do there |
| --- | --- |
| 🌿 **Dashboard** | Pick a month, add a purchase with a live estimate, and review charts, goal rings, badges, Turtle art, tips, equivalents and alternatives |
| ⏸️ **Mindful wishlist** | Park a want for 7 days, then skip it or buy it |
| 📈 **Insights** | Pip pops to the centre; growth & mood panel, mood history, six-month trend, category mix and goal balance |
| 🏆 **Eco journey** | Level, eco points breakdown, lifetime milestones and monthly badges |
| 🧾 **History & backups** | Search, filter, sort, edit, delete, export CSV, and back up or restore JSON |
| 📚 **How it works** | Assumptions, factor table, privacy notes and estimate recalculation |

The hero's nav links and the rail's quick links jump straight to these tabs. Pip's pet icon sits in the bottom-right
corner on every signed-in page. The rail's menu button opens the drawer with your account, **Theme & animation**,
account email, monthly spending and CO₂e goals, and high contrast.

---

## 🔌 Integration details

| Piece | How it connects |
| --- | --- |
| `app.py` → `logic.py` | `make_purchase()` validates inputs and computes `price × multiplier` with `Decimal`; `summary()` and `badges()` drive the dashboard |
| `app.py` → `mascot.py` | `pet_state()` turns the month's CO₂e and spending against your goals into a 0–100 mood score; `growth_points()` and `growth_stage()` compute Pip's growth from your whole history |
| `pet_ui.py` → browser | Python builds Pip's SVG for the current mood and stage. A hidden helper component injects one script into the page **once**, then sends fresh data on every rerun, so the dock, tips and animations survive Streamlit reruns |
| `ui.py` → browser | The same pattern injects the spotlight, rings, dust canvas, left rail and tile tilt once, so the background never restarts; the rail and hero links click the matching Streamlit tab |
| `tools/draw_rewards.py` → `assets/turtle/*.svg` | Python `turtle.TNavigator` geometry is recorded as SVG strokes; `ui.turtle_art()` embeds them and numbers each stroke for the replay animation |
| `account_ui.py` / `accounts.py` → database | SQLite locally or Neon PostgreSQL in the cloud via SQLAlchemy; purchases, goals and the wishlist are saved per account |
| `charts.py` | Altair bars, donuts, trend area and Pip's mood-history bar, in a soft studio palette |

---

## 🚀 Run it locally

```powershell
git clone https://github.com/kavin-beep/IDAI102_1000527_ShopImpactAI_Kavin-K.git
cd IDAI102_1000527_ShopImpactAI_Kavin-K
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt --no-cache-dir
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

Open the URL printed in the terminal (normally http://localhost:8501), create an account, save the recovery code privately
and sign in. Accounts start empty; no demo purchases are loaded. Refreshing the page signs you out but keeps your saved
purchases, and sessions expire after 12 hours. VS Code tasks and a *Run ShopImpact* debug configuration are included.

**Regenerate the Python Turtle artwork**

```powershell
.\.venv\Scripts\python.exe tools/draw_rewards.py
.\.venv\Scripts\python.exe tools/draw_rewards.py --preview
```

The first command writes `assets/turtle/leaf.svg`, `footprint.svg` and `badge.svg` using `turtle.TNavigator` with an SVG pen
adapter, so the cloud server never needs Tk. `--preview` draws the same recipes in a desktop `turtle.Turtle` window.

---

## ☁️ Deployment instructions (Streamlit Community Cloud)

1. Push this repository to GitHub. It already contains `app.py` and `requirements.txt`.
2. On [share.streamlit.io](https://share.streamlit.io), choose **Create app → Deploy a public app from GitHub**, then pick this repository, branch `main` and entry point `app.py`.
3. In **Advanced settings → Secrets**, add `SHOPIMPACT_PUBLIC = true` and `SHOPIMPACT_DATABASE_URL` for a persistent PostgreSQL database (see [`.streamlit/secrets.example.toml`](.streamlit/secrets.example.toml) and the [Neon walkthrough](docs/neon-setup.md)). Optional email delivery is described in the [Gmail setup guide](docs/email-setup.md).
4. Click **Deploy**. Every push to `main` redeploys the app. Full steps are in the [deployment instructions](docs/deployment.md).

**Live app:** https://idai1021000527shopimpactaikavin-k-cefqvmssqhbckbs4renald.streamlit.app/

---

## 🔒 Storage and privacy

- Without hosted settings, accounts are stored in `personal_data/shopimpact.db`, which is excluded from Git. Local SQLite accounts are not migrated automatically; export purchases before switching and restore them into a hosted account.
- Each account has isolated purchases and settings. Passwords use salted Argon2id hashes; session and recovery tokens are stored as hashes. Five failed login or recovery attempts block that identifier for 15 minutes. Recovery rotates the code and revokes previous sessions. The database administrator can access purchase data; it is not end-to-end encrypted.
- Purchases save automatically on add, edit, delete and restore. Wishlist items save in the account's settings, alongside goals; skipped items never become purchases. JSON backups exclude credentials, sessions, settings and the wishlist. Imports accept up to 1,000 records and 2 MB.
- Pip keeps no data of its own: its mood and growth are recalculated from your saved purchases, goals and wishlist on every visit. Only whether its panel is open is remembered in the browser tab.

---

## 🧪 Testing

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**114 automated tests pass**, and every push and pull request runs the suite on GitHub Actions. Tests use disposable
databases and never write to real accounts. Browser checks for this release are recorded in [test evidence](docs/testing.md).

| Test file | What it checks |
| --- | --- |
| [tests/test_logic.py](tests/test_logic.py) | Decimal rounding, price and date validation, factor provenance, summaries and badge rules |
| [tests/test_mascot.py](tests/test_mascot.py) | Pip's six moods, spending-over-budget reactions, the wishlist bonus, growth points and stages, tips, SVG states and the mood bar |
| [tests/test_insights.py](tests/test_insights.py) | Six-month trends, month shifting, goal balance and history filters |
| [tests/test_journey.py](tests/test_journey.py) | Eco points, levels, streaks, milestones, EPA equivalents and the wishlist lifecycle |
| [tests/test_accounts.py](tests/test_accounts.py), [tests/test_account_service.py](tests/test_account_service.py) | Registration, hashing, isolation, recovery, rate limiting and conflicting saves |
| [tests/test_app.py](tests/test_app.py) | Real Streamlit flows: sign-in, themes, add/edit/delete, Turtle art after a reuse purchase, tip toasts, Pip's dock, the Insights stage and mood bar, over-goal expressions, wishlist and backups |
| [tests/test_email_actions.py](tests/test_email_actions.py), [tests/test_email_delivery.py](tests/test_email_delivery.py) | Verification and reset links, and safe email delivery |
| [tests/test_database_setup.py](tests/test_database_setup.py) | Hosted database configuration helpers |

---

## 🗂️ Project structure

```text
IDAI102_1000527_ShopImpactAI_Kavin-K/
├── app.py              # Dashboard, wishlist, insights, journey, history and backups
├── mascot.py           # Pip's mood score, six moods, growth points, five stages, tips and quotes
├── pet_ui.py           # Pip's shaded SVG, expressions, corner dock and Insights pop-up
├── ui.py               # Slate Studio design system: rail, hero, spotlight, rings, dust, themes, Turtle art
├── charts.py           # Altair bars, donuts, trend areas and the mood-history bar
├── logic.py            # Decimal calculations, purchases, monthly summaries, badge rules
├── insights.py         # Six-month trends, goal balance and filtered history views
├── journey.py          # Eco points, levels, streaks, milestones, equivalents, wishlist
├── account_ui.py       # Sign-in, registration, recovery and authenticated saves
├── accounts.py         # Argon2id passwords, sessions, recovery and database storage
├── storage.py          # Validated JSON import/export and spreadsheet-safe CSV
├── email_delivery.py   # Optional verification and reset emails
├── assets/turtle/      # Python-Turtle-generated leaf, footprint and badge SVGs
├── data/               # Product catalog, source evidence, EPA equivalents, tips, links
├── tools/              # Turtle artwork generator, database and email setup helpers
├── tests/              # 114 tests with disposable databases
├── docs/               # Design and wireframes, methodology, testing, deployment; docs/media holds README art
└── output/             # 10-page guide (PDF) and PowerPoint presentation
```

---

## 🧰 Tech stack

| Layer | Tools |
| --- | --- |
| App | Python 3.12, Streamlit, Vega-Altair, pandas, `datetime`, `decimal` |
| Graphics | Python `turtle` (TNavigator geometry → SVG), an inline SVG mascot, Canvas 2D dust and ripples, CSS animation |
| Design | DM Sans; slate `#3E4B53`, mist `#DCE6EA`, sage `#9FD8B4`, pot yellow `#F7D46B` |
| Data | USEEIO v1.4, World Bank 2024 INR rate, US EPA equivalencies |
| Accounts and storage | SQLAlchemy, Neon PostgreSQL or SQLite, argon2-cffi |
| Quality | unittest + Streamlit AppTest, GitHub Actions |

---

## 📚 References

- [USEEIO v1.4 published dataset](https://zenodo.org/records/17202747)
- [World Bank 2024 INR exchange rate](https://api.worldbank.org/v2/country/IND/indicator/PA.NUS.FCRF?date=2024&format=json)
- [US EPA Greenhouse Gas Equivalencies Calculator — calculations and references](https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator-calculations-and-references)
- [Streamlit main concepts](https://docs.streamlit.io/get-started/fundamentals/main-concepts) and [database guidance](https://docs.streamlit.io/develop/concepts/connections/connecting-to-data)
- [Vega-Altair charts](https://altair-viz.github.io/)
- [Python Turtle](https://docs.python.org/3/library/turtle.html)
- [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- Layout and style references: a 3D-art studio landing-page concept (slate canvas, left rail, centred 3D character, events/news strip) and a set of modern web and app UI shots (misty light and charcoal themes); style reference only, no assets copied
- Font: [DM Sans](https://fonts.google.com/specimen/DM+Sans)

---

## 🙏 Credits

- Name: Kavin K
- Grade: IBCP Y1
- Name of Mentor: Syed Ali Beema S
- Registration No: 1000527
- Name of School: Jain Vidyalaya
- AI assistance: OpenAI ChatGPT (Codex) assisted me with coding, debugging and documentation; Anthropic Claude assisted me with the ShopImpact 2.0 redesign, the Slate Studio interface, the Pip plant-pal mascot, new features and presentations. I made the project decisions and final choices.

<div align="center"><sub>Small choices. A clearer picture. 🪴</sub></div>
