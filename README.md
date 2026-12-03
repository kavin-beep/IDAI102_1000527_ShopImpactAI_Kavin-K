<div align="center">

<img src="docs/media/banner-slate.svg" alt="ShopImpact — Shop mindful, grow greener. Pip the plant pal cheers in the centre of a slate studio layout." width="100%"/>

<p>
  <a href="https://github.com/kavin-beep/IDAI102_1000527_ShopImpactAI_Kavin-K/actions/workflows/tests.yml"><img src="https://github.com/kavin-beep/IDAI102_1000527_ShopImpactAI_Kavin-K/actions/workflows/tests.yml/badge.svg" alt="GitHub Actions test status"/></a>
  <img src="https://img.shields.io/badge/Python-3.12-DCE6EA?style=flat-square&logo=python&logoColor=3E4B53&labelColor=3E4B53" alt="Python 3.12"/>
  <img src="https://img.shields.io/badge/Streamlit-1.55-DCE6EA?style=flat-square&logo=streamlit&logoColor=FF4B4B&labelColor=3E4B53" alt="Streamlit 1.55"/>
  <img src="https://img.shields.io/badge/Python_Turtle-artwork-9FD8B4?style=flat-square&labelColor=3E4B53" alt="Python Turtle artwork"/>
  <img src="https://img.shields.io/badge/Mascot-Pip_the_plant_pal-F7D46B?style=flat-square&labelColor=3E4B53" alt="Mascot: Pip the plant pal"/>
  <img src="https://img.shields.io/badge/Neon-PostgreSQL-DCE6EA?style=flat-square&logo=postgresql&logoColor=white&labelColor=3E4B53" alt="Neon PostgreSQL"/>
  <img src="https://img.shields.io/badge/Tests-121%20passing-9FD8B4?style=flat-square&labelColor=3E4B53" alt="121 tests passing"/>
</p>

### 🌐 [Open the live Streamlit app →](https://idai1021000527shopimpactaikavin-k-dm9anascfhnvcnwqpfxnda.streamlit.app/)

<sub><a href="https://www.canva.com/design/DAHXULbUgX8/NSEVRZJq2wOXBqV0Tf16qA/view">Canva deck (24 slides, rubric-mapped)</a> · <a href="docs/design.md">Design &amp; wireframes</a> · <a href="docs/testing.md">Test evidence</a> · <a href="docs/deployment.md">Deployment guide</a> · <a href="docs/requirements.md">Rubric coverage</a></sub>

</div>

---

## 🛍️ Project overview

I built **ShopImpact** to turn everyday shopping into a calm, gallery-like habit journal. In my app you log what you buy
(product type, brand, price, date), watch a **live CO₂e estimate** as you type, review a **monthly dashboard** of
spending and impact, earn **badges** and **Python Turtle artwork** for eco-friendly choices and explore **greener
alternatives**. I also created **Pip**, a cheerful potted-plant pal with white gloves and red sneakers. I put Pip centre
stage on the home page and in the corner of every page, where it gives tips when tapped and **grows new leaves and
flowers** when you stay inside your goals. With ShopImpact I implemented **Scenario 1 (ShopImpact Conscious Shopping Dashboard)** of the Year 1 Python
Programming assessment.

### Problem statement

I built ShopImpact for people who find it hard to see the possible environmental impact of everyday purchases, how much
they spend over time, and which lower-impact alternatives are practical. ShopImpact presents these ideas in a simple,
private shopping journal, and I made sure it never pretends that rough estimates are exact product measurements.

### Objectives

My objectives were to:

- Record purchases, edit or delete them, and review monthly spending and estimated impact.
- Explain broad category estimates and everyday equivalents clearly.
- Encourage reuse, repair and a mindful 7-day wishlist **without guilt**, using a friendly companion instead of warnings.
- Provide private, persistent accounts and usable export, import and backup tools.
- Verify the implementation with 121 automated tests and recorded browser checks.

### Who I designed it for

Students, young adults and eco-curious families who want a plain-language overview of their shopping habits, with no
specialist carbon-accounting knowledge. The layout works on desktop and narrow mobile screens. The emotions I designed
for are **awareness, empowerment and fun**, not guilt.

> **An estimate, with a clear purpose.** CO₂e means carbon dioxide equivalent. ShopImpact estimates impact as
> **price × category factor**. It does not measure a specific product's actual emissions.

| Built with | Persistence | Checks | Release |
| :---: | :---: | :---: | :---: |
| Python 3.12 · Streamlit · Altair · Turtle | SQLite / Neon PostgreSQL | 121 tests passed locally · 3 Dec 2026 | Streamlit Community Cloud, deploys from `main` |

---

## ✨ Key features

### 🧾 Compulsory features from the brief

I built every compulsory feature from the brief:

| Brief requirement | Where it lives in ShopImpact |
| --- | --- |
| Input fields: product type, price, brand | **Dashboard → Add a purchase** (plus purchase date), with category icons and validation |
| Real-time CO₂ impact calculation | A **live preview strip** recalculates `price × category multiplier` on every change |
| Monthly dashboard of total spend and CO₂ | The hero's *This month* strip, KPI cards, an **animated month line** (CO₂e or spending, running total or per day), goal rings and a month-in-a-sentence summary |
| Fun badges ("Eco Saver", "Low Impact Shopper") | Fixed monthly rules in `logic.badges()` (plus *Repair Champion*), shown with a Turtle rosette |
| Greener alternatives for each product type | Three ideas per category, named reuse and repair options with official links, and a *Compare a different choice* tool |
| Turtle graphic for eco-friendly choices | `tools/draw_rewards.py` draws a **leaf** and a **badge rosette** with Python `turtle`. The dashboard shows each one side by side only when it is earned and replays the pen strokes in order |

### 🪴 Pip, the interactive plant pal

This is how I designed Pip to behave:

- **A pet icon in the bottom-right corner.** Tap it and Pip **pops out** with a greeting that uses your name. Pip also stands **centre stage on the home page**; tap Pip there for a tip.
- **Tap Pip** for a fresh eco tip (mood-aware tips come first), press **✨ Quote** for a motivational quote, and **🤗 Pet** or **press and hold** for a hug.
- **Touch effects:** stroke Pip to tickle its leaves (heart eyes), double-tap to make Pip **hide behind its gloves**, tap five times quickly to make Pip **dizzy**, or leave it alone and it **dozes off** (Zzz). Pip's **eyes follow your pointer**, it tilts in 3D, its gloves wave, and taps send out ripples and floating hearts.
- **Expressions that follow your goals:** *Thriving* 🤩 → *Happy* 😊 → *Calm* 🙂 → *Worried* 😟 → *Sad* 😢 → *Wilting* 🥀. Pip's mood score falls when estimated CO₂e **or** spending goes past your goals. Its leaves droop and turn brown, tears and sweat appear, **smog clouds** gather, and Pip says which goal you went over. When a new purchase changes its mood, Pip pops out to react.
- **Growth levels:** 🌰 Seed → 🌱 Seedling → 🪴 Sapling → 🌿 Leafy buddy → 🌸 Blooming champion. Each stage adds leaves, and the last one adds flowers. Each month within the CO₂e goal (+3) and within the spending goal (+1) helps Pip grow; a month over the CO₂e goal sets it back (−2). Reuse and repair choices (+1) and skipped wishlist items (+2) help too.
- **Evolution on the Eco journey page:** the level card shows **Pip itself** instead of an emoji, and an evolution path (Seedling → Sprout → Sapling → Young tree → Forest keeper) shows Pip growing at each eco level, with future forms greyed out until you reach them.
- **Insights pop-up:** opening **📈 Insights** brings Pip to the **centre of the screen** with its stage, a **pet mood bar**, a growth bar and a comment. The Insights page also has Pip's full **growth & mood** panel and a six-month **mood history** bar.

<div align="center"><img src="docs/media/pages/15-pip-moods-stages.png" alt="Pip's six moods from thriving to wilting, and its five growth stages from seed to blooming champion" width="92%"/></div>

### 🎨 "Slate Studio" interface

I designed the interface around these ideas:

- **A gallery-style layout modelled on a modern 3D-studio landing page:** a thin **left rail** with a menu button (it opens the settings and goals drawer) and rotated quick links (*Pip*, *Insights*, *Goals*); a three-column hero with a **/03 index**, **Pip centre stage** on a soft spotlight, and a headline with a call to action; and a **This month | Turtle leaf | Tip of the day** strip along the bottom.
- **A page bar instead of tabs:** Streamlit's tab strip is replaced by a **sticky page bar** with the **ShopImpact.** wordmark and an **underline nav** (Dashboard · Wishlist · Insights · Journey · History · Guide). It stays at the top while you scroll and switches pages instantly.
- **A cinematic month line on the dashboard:** a glowing line draws itself in with a bright comet, the area fills with a gradient, colour-coded purchase markers pop in and today's point pulses. A **control bar** switches between CO₂e and spending and between a running total and per-day values (with an animated total and goal readout), a dashed **goal line** appears as you near it, hovering (or the arrow keys) shows a tooltip with that day's purchases, and a **scrubber bar** underneath lets you drag to zoom into part of the month.
- **Cinematic Insights charts:** the donut has a soft outer halo and a large centre total, the six-month trend is a lit line over a gradient wash with value labels and a **dashed goal line**, and Pip's mood history is a timeline of glowing, mood-coloured orbs.
- **An interactive background:** a matte slate canvas with a soft **spotlight that follows the pointer**, faint **concentric rings** with parallax, slow **drifting dust** that moves out of the pointer's way, and **ripples** where you tap.
- **Type and surfaces:** DM Sans throughout, flat hairline panels, matte buttons, `/01`-style section indexes and gentle 3D tilt on tiles.
- **Themes:** *Normal* (slate studio), *Day* (misty light, with every label, input and paragraph in dark ink), *Night* (charcoal with teal light) and *Earth* (the brief's earthy palette: forest green, wheat beige and soil brown). Add `?theme=Day`, `?theme=Night` or `?theme=Earth` to the app link to open it in that theme. **High contrast** and an **Animated scenery** switch are in the drawer, and the device's reduced-motion setting is respected everywhere.

### ⏸️ Habits, not guilt

I added these to encourage good habits without making anyone feel bad:

- **Mindful wishlist:** park a want for 7 days, then skip it (+25 eco points, money kept in your pocket) or buy it (it becomes a purchase with a fresh estimate).
- **Eco journey:** eco points, five levels, a reuse streak and lifetime milestones. **A random eco tip** appears after every purchase.
- **Everyday equivalents:** each month's estimate pictured as car kilometres, phone charges and tree-months, using US EPA factors.

### 🔐 Private accounts (sign-in logic unchanged)

I gave every shopper a private account and kept my sign-in logic unchanged through the redesign:

- Email-or-username sign-in, recovery codes, optional email verification and reset links.
- Salted **Argon2id** password hashes, hashed sessions, rate limiting and protection against conflicting edits in two tabs.

---

## 🖼️ Screens, page by page

<sub>I took these screenshots with fictional purchases in an isolated local test account.</sub>

### 🔐 Sign in
<img src="docs/media/pages/01-sign-in.jpg" alt="Sign-in page: slate cover with Pip cheering beside the sign-in, create-account and recover tabs, with the left rail"/>

### 🌿 Dashboard
<table>
  <tr>
    <td width="50%"><img src="docs/media/pages/02-dashboard-hero.jpg" alt="Home hero with the month index, Pip thriving centre stage, headline and call to action, and the this-month, Turtle leaf and tip strip"/><br/><sub><b>Hero</b> — /03 index, Pip centre stage, this-month strip</sub></td>
    <td width="50%"><img src="docs/media/pages/03-dashboard-overview.jpg" alt="Sticky page bar with the wordmark and underline nav above the monthly overview, KPI cards and the add-a-purchase form"/><br/><sub><b>Page bar + monthly overview</b> — KPIs and the live estimate form</sub></td>
  </tr>
  <tr>
    <td><img src="docs/media/pages/04-dashboard-charts.jpg" alt="Animated month line with a control bar, goal line, purchase markers, a hover tooltip and a zoom scrubber, beside badges and Turtle leaf and rosette tiles"/><br/><sub><b>Your month at a glance</b> — animated month line, badges, Turtle art</sub></td>
    <td><img src="docs/media/pages/13-pip-dock.jpg" alt="Pip popped out of the corner pot icon with a greeting, mood meter and Tip, Quote and Pet buttons"/><br/><sub><b>Pip's corner dock</b> — greeting, mood meter, tips and quotes</sub></td>
  </tr>
</table>

### ⏸️ Mindful wishlist
<img src="docs/media/pages/05-wishlist.jpg" alt="Wishlist with waiting, kept and CO2e-not-added totals, the add form and cooling-off cards with skip, buy and remove buttons"/>

### 📈 Insights
<table>
  <tr>
    <td width="50%"><img src="docs/media/pages/06-insights-popup.jpg" alt="Pip pops to the centre of the screen on Insights with its stage, comment, mood bar and growth bar"/><br/><sub><b>Pip pops to the centre</b> — stage, mood bar, growth bar</sub></td>
    <td width="50%"><img src="docs/media/pages/07-insights-growth.jpg" alt="Pip's growth and mood panel with a pet mood bar, growth bar and five growth stages"/><br/><sub><b>Growth &amp; mood panel</b> — pet mood bar and stages</sub></td>
  </tr>
  <tr>
    <td><img src="docs/media/pages/08-insights-mood-history.jpg" alt="Mood history timeline with glowing mood-coloured orbs and scores for six months"/><br/><sub><b>Mood history</b> — a timeline of glowing mood orbs</sub></td>
    <td><img src="docs/media/pages/09-insights-trend.jpg" alt="Six-month spending trend with a lit line, value labels and a dashed goal line, beside a haloed category donut"/><br/><sub><b>Six-month trend</b> — lit line, value labels, dashed goal</sub></td>
  </tr>
</table>

### 🏆 Eco journey
<img src="docs/media/pages/10-journey.jpg" alt="Eco journey: Pip as a sapling with points to the next evolution, and an evolution path from seedling to forest keeper with future forms greyed out"/>

### 🧾 History & backups
<img src="docs/media/pages/11-history.jpg" alt="Purchase history with search, month, category and sort filters and a table with an estimated CO2e progress column"/>

### 📚 How it works
<img src="docs/media/pages/12-guide.jpg" alt="Guide page with the factor table, source links and privacy notes"/>

### ☀️ Day theme
<img src="docs/media/pages/14-day-theme.jpg" alt="Day theme: misty light canvas with dark text, the settings drawer with goals, and Pip thriving in the hero"/>

### 🪴 Pip's moods and growth · 🐢 Python Turtle artwork
<table>
  <tr>
    <td width="60%"><img src="docs/media/pages/15-pip-moods-stages.png" alt="Pip's six moods from thriving to wilting, and five growth stages from seed to blooming champion"/></td>
    <td width="40%"><img src="docs/media/pages/16-turtle-art.png" alt="Two Python Turtle drawings: a leaf and a scalloped badge rosette"/><br/><sub>Leaf for a reuse or repair choice · rosette for an earned badge. The app replays each Turtle pen stroke in order.</sub></td>
  </tr>
</table>


---

## ⚙️ How it works

This is how I connected the parts of my app:

<div align="center"><img src="docs/media/architecture.svg" alt="Architecture: browser, motion layer, Streamlit app, Python logic, reference data, accounts and database" width="100%"/></div>

```mermaid
flowchart LR
    A[Your account] --> B[Log a purchase]
    A --> W[Mindful wishlist]
    W -- buy --> B
    W -- skip --> J[Eco journey]
    B --> C[Python calculations]
    C --> D[Dashboard and Insights]
    C --> T[Turtle leaf and badge]
    C --> S[Pip: mood and growth]
    W --> S
    B --> J
    B --> E[(SQLite or PostgreSQL)]
    W --> E
    E --> D
    D --> F[CSV reports and JSON backups]
```

### 📐 Data and calculations

- **Emission factors:** I used the final **USEEIO Supply Chain GHG Emission Factors v1.4.0** (Cornerstone Sustainability Data Initiative, October 2025), IPCC AR6 warming potentials and 2024 USD prices. INR factors use the World Bank 2024 annual-average exchange rate. Values, source rows, mappings and URLs live in `data/emission_sources.json` and `data/product_catalog.json`.
- **Pip's mood score:** `100 × (1 − pressure ÷ 2)`, where *pressure* is the larger of *CO₂e ÷ CO₂e goal* and *spend ÷ spending goal*. Exactly on the goal scores 50 (*Calm*). Skipped wishlist items add up to 10 points. Six score bands map to six expressions (`mascot.py`).
- **Everyday equivalents:** US EPA Greenhouse Gas Equivalencies Calculator factors (page updated 4 August 2026): 3.93 × 10⁻⁴ t CO₂e per average petrol-car mile, 1.24 × 10⁻⁵ t CO₂ per smartphone charge and 0.060 t CO₂ per urban tree seedling per year (`data/equivalents.json`). They picture the estimate; they are not measurements, offsets or savings.
- **Honest limits:** I treat these as **rough reference estimates**. US sector averages, broad category mappings, a fixed historical exchange rate and unadjusted prices are not a validated India-specific footprint. New and reused versions use the same factor; no unsupported reuse discount is invented. See the [methodology and migration policy](docs/2026-update.md).

---

## 🧭 Pages

| Tab | What you do there |
| --- | --- |
| 🌿 **Dashboard** | Pick a month, add a purchase with a live estimate (or **undo the last entry** and put it back), and review the animated month line, goal rings, badges, Turtle art, tips, equivalents and alternatives |
| ⏸️ **Mindful wishlist** | Park a want for 7 days, then skip it or buy it |
| 📈 **Insights** | Pip pops to the centre; growth & mood panel, mood history, six-month trend, category mix and goal balance |
| 🏆 **Eco journey** | Pip's evolution path by eco level, points breakdown, lifetime milestones and monthly badges |
| 🧾 **History & backups** | Search, filter, sort, edit, delete, export CSV, and back up or restore JSON |
| 📚 **How it works** | Assumptions, factor table, privacy notes and estimate recalculation |

The sticky page bar and the rail's quick links switch between these pages. Pip's pet icon sits in the bottom-right
corner on every signed-in page. The rail's menu button opens the drawer with your account, **Theme & animation**,
account email, monthly spending and CO₂e goals, and high contrast.

---

## 🔌 Integration details

I split the work into small modules and integrated them like this:

| Piece | How it connects |
| --- | --- |
| `app.py` → `logic.py` | `make_purchase()` validates inputs and computes `price × multiplier` with `Decimal`; `summary()` and `badges()` drive the dashboard |
| `app.py` → `mascot.py` | `pet_state()` turns the month's CO₂e and spending against your goals into a 0–100 mood score; `growth_points()` and `growth_stage()` compute Pip's growth from your whole history |
| `pet_ui.py` → browser | Python builds Pip's SVG for the current mood and stage. A hidden helper component injects one script into the page **once**, then sends fresh data on every rerun, so the dock, tips and animations survive Streamlit reruns |
| `ui.py` → browser | The same pattern injects the spotlight, rings, dust canvas, left rail and tile tilt once, so the background never restarts. Streamlit's tab strip is visually hidden; the sticky page bar and rail links click the matching tab, so tab state works as before |
| `tools/draw_rewards.py` → `assets/turtle/*.svg` | Python `turtle.TNavigator` geometry is recorded as SVG strokes; `ui.turtle_art()` embeds them and numbers each stroke for the replay animation |
| `account_ui.py` / `accounts.py` → database | SQLite locally or Neon PostgreSQL in the cloud via SQLAlchemy; purchases, goals and the wishlist are saved per account |
| `line_chart.py` → browser | Python groups the month's purchases by day; a self-contained SVG/JavaScript page (a Streamlit component) draws the animated line, control bar, tooltip and zoom scrubber in the current theme's colours |
| `charts.py` | Layered Altair charts with glow halos for Insights: a haloed donut, a lit trend line with a dashed goal and Pip's mood timeline |

---

## 🚀 Run it locally

These are the steps I use to run my app:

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

The first command writes `assets/turtle/leaf.svg` and `badge.svg` using `turtle.TNavigator` with an SVG pen
adapter, so the cloud server never needs Tk. `--preview` draws the same recipes in a desktop `turtle.Turtle` window.

---

## ☁️ Deployment instructions (Streamlit Community Cloud)

This is how I deployed my app:

1. Push this repository to GitHub. It already contains `app.py` and `requirements.txt`.
2. On [share.streamlit.io](https://share.streamlit.io), choose **Create app → Deploy a public app from GitHub**, then pick this repository, branch `main` and entry point `app.py`.
3. In **Advanced settings → Secrets**, add `SHOPIMPACT_PUBLIC = true` and `SHOPIMPACT_DATABASE_URL` for a persistent PostgreSQL database (see [`.streamlit/secrets.example.toml`](.streamlit/secrets.example.toml) and the [Neon walkthrough](docs/neon-setup.md)). Optional email delivery is described in the [Gmail setup guide](docs/email-setup.md).
4. Click **Deploy**. Every push to `main` redeploys the app. Full steps are in the [deployment instructions](docs/deployment.md).

**Live app:** https://idai1021000527shopimpactaikavin-k-dm9anascfhnvcnwqpfxnda.streamlit.app/

---

## 🔒 Storage and privacy

This is how I handle your data:

- Without hosted settings, accounts are stored in `personal_data/shopimpact.db`, which is excluded from Git. Local SQLite accounts are not migrated automatically; export purchases before switching and restore them into a hosted account.
- Each account has isolated purchases and settings. Passwords use salted Argon2id hashes; session and recovery tokens are stored as hashes. Five failed login or recovery attempts block that identifier for 15 minutes. Recovery rotates the code and revokes previous sessions. The database administrator can access purchase data; it is not end-to-end encrypted.
- Purchases save automatically on add, edit, delete and restore. Wishlist items save in the account's settings, alongside goals; skipped items never become purchases. JSON backups exclude credentials, sessions, settings and the wishlist. Imports accept up to 1,000 records and 2 MB.
- Pip keeps no data of its own: its mood and growth are recalculated from your saved purchases, goals and wishlist on every visit. Only whether its panel is open is remembered in the browser tab.

---

## 🧪 Testing

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

I wrote tests for my app and **all 121 pass**; I set GitHub Actions to run them on every push and pull request. My tests
use disposable databases and never write to real accounts. My browser checks, a 12-purchase new-user walkthrough and the bugs they found are recorded in [test evidence](docs/testing.md); feedback from five testers and the changes it led to are in [usability feedback](docs/usability-feedback.md).

| Test file | What it checks |
| --- | --- |
| [tests/test_logic.py](tests/test_logic.py) | Decimal rounding, price and date validation, factor provenance, summaries and badge rules |
| [tests/test_mascot.py](tests/test_mascot.py) | Pip's six moods, spending-over-budget reactions, the wishlist bonus, growth points and stages, tips, SVG states and the mood bar |
| [tests/test_insights.py](tests/test_insights.py) | Six-month trends, month shifting, goal balance and history filters |
| [tests/test_journey.py](tests/test_journey.py) | Eco points, levels, streaks, milestones, EPA equivalents and the wishlist lifecycle |
| [tests/test_accounts.py](tests/test_accounts.py), [tests/test_account_service.py](tests/test_account_service.py) | Registration, hashing, isolation, recovery, rate limiting and conflicting saves |
| [tests/test_app.py](tests/test_app.py) | Real Streamlit flows: sign-in, themes, add/edit/delete, undo last entry and put it back, the animated month line's data and controls, Turtle art after a reuse purchase, tip toasts, Pip's dock, the page bar and Pip's evolution path, the Insights stage and mood bar, over-goal expressions, chart goal lines and label room, wishlist and backups |
| [tests/test_email_actions.py](tests/test_email_actions.py), [tests/test_email_delivery.py](tests/test_email_delivery.py) | Verification and reset links, and safe email delivery |
| [tests/test_database_setup.py](tests/test_database_setup.py) | Hosted database configuration helpers |

---

## 🗂️ Project structure

I organised my repository like this:

```text
IDAI102_1000527_ShopImpactAI_Kavin-K/
├── app.py              # Dashboard, wishlist, insights, journey, history and backups
├── mascot.py           # Pip's mood score, six moods, growth points, five stages, tips and quotes
├── pet_ui.py           # Pip's shaded SVG, expressions, corner dock and Insights pop-up
├── ui.py               # Slate Studio design system: rail, page bar, hero, spotlight, rings, dust, themes, Turtle art
├── line_chart.py       # Dashboard's animated month line: control bar, tooltip, goal line, zoom scrubber
├── charts.py           # Insights' Altair donut, trend line with goal, and Pip's mood timeline
├── logic.py            # Decimal calculations, purchases, monthly summaries, badge rules
├── insights.py         # Six-month trends, goal balance and filtered history views
├── journey.py          # Eco points, levels, streaks, milestones, equivalents, wishlist
├── account_ui.py       # Sign-in, registration, recovery and authenticated saves
├── accounts.py         # Argon2id passwords, sessions, recovery and database storage
├── storage.py          # Validated JSON import/export and spreadsheet-safe CSV
├── email_delivery.py   # Optional verification and reset emails
├── assets/turtle/      # Python-Turtle-generated leaf and badge SVGs
├── data/               # Product catalog, source evidence, EPA equivalents, tips, links
├── tools/              # Turtle artwork generator, database and email setup helpers
├── tests/              # 121 tests with disposable databases
└── docs/               # Planning and wireframes, methodology, test evidence, deployment, rubric coverage; docs/media holds screenshots
```

---

## 🧰 Tech stack

The tools I used:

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

The sources I relied on:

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
