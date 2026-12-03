# Stage 4 · Test evidence

Current as of 3 December 2026 (Python 3.12, Streamlit 1.55). This page records how I tested ShopImpact: automated
tests, a new-user walkthrough with 12 varied purchases, browser checks of every page and of Pip, the bugs those checks
found, and the changes I made after usability feedback.

## 1. Automated tests: 121 passing

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

GitHub Actions runs the same suite on every push. Tests use disposable databases and never touch real accounts.

| Test file | Tests | What it checks |
| --- | ---: | --- |
| `tests/test_app.py` | 30 | The real Streamlit app (AppTest): sign-in, themes, add/edit/delete, **undo last entry and put it back**, the animated month line's data and controls, the 12-purchase walkthrough below, Turtle art, tip toasts, Pip's dock, page bar, Pip's evolution, Insights pop-up and mood bar, charts, wishlist, backups, history filters |
| `tests/test_logic.py` | 22 | `Decimal` price × multiplier, rounding, price/brand/date validation, month boundaries, summaries, badge thresholds, alternatives for every category, source factors |
| `tests/test_accounts.py` | 16 | Registration, Argon2id hashes, account isolation, lockout, recovery codes, sessions, conflicting saves |
| `tests/test_mascot.py` | 14 | Pip's six moods, the 50-point goal boundary, over-budget expressions, growth points and stages, tips, SVG states |
| `tests/test_journey.py` | 9 | Eco points, levels, streaks, milestones, EPA equivalents, wishlist lifecycle |
| `tests/test_email_actions.py` | 9 | Verification and reset links: hashed single-use tokens, expiry, session revocation |
| `tests/test_insights.py` | 7 | Six-month trends, year boundaries, empty months vs zero spend, goal balance, filters |
| `tests/test_database_setup.py` | 7 | Hosted-database helpers: TLS, hidden credentials in errors |
| `tests/test_email_delivery.py` | 6 | Safe email delivery settings |
| `tests/test_account_service.py` | 1 | Fresh cached account service after a reload |
| **Total** | **121** | **All pass** |

## 2. Acting as a new user: 12 varied purchases

The brief asks me to enter 10–15 purchases covering expensive, cheap, eco and non-eco items and check that totals update
immediately, badges are awarded correctly and the Turtle drawing appears at the right time. The test
`test_new_user_logs_twelve_varied_purchases_and_everything_updates_live` types these 12 purchases into the **real
form**, one at a time, and after **every** entry checks the on-screen *Monthly spend*, *Estimated CO₂e* and
*Reuse & repair* cards, the badges shown and whether each Turtle drawing is on the page.

| # | Purchase | Price (INR) | Est. CO₂e (kg) | Month spend | Month CO₂e | Eco choices | Badges shown | Turtle |
| ---: | --- | ---: | ---: | ---: | ---: | :---: | --- | --- |
| 1 | Second-hand clothing | 400 | 0.50 | 400 | 0.50 | 1/1 | — | leaf |
| 2 | Repair services | 300 | 0.35 | 700 | 0.85 | 2/2 | Repair Champion | leaf + rosette |
| 3 | Reusable household goods | 650 | 4.09 | 1,350 | 4.94 | 3/3 | Eco Saver, Low Impact Shopper, Repair Champion | leaf + rosette |
| 4 | Refurbished electronics | 1,500 | 1.00 | 2,850 | 5.94 | 4/4 | all three | leaf + rosette |
| 5 | New clothing | 2,500 | 3.11 | 5,350 | 9.05 | 4/5 | all three | leaf + rosette |
| 6 | Single-use household goods | 120 | 0.75 | 5,470 | 9.80 | 4/6 | all three | leaf + rosette |
| 7 | Leather footwear | 7,500 | 22.50 | 12,970 | 32.30 | 4/7 | Eco Saver, Repair Champion (eco share 57% < 60%) | leaf + rosette |
| 8 | Second-hand clothing | 250 | 0.31 | 13,220 | 32.61 | 5/8 | all three (back to 62%) | leaf + rosette |
| 9 | New electronics | 36,000 | 24.09 | 49,220 | 56.70 | 5/9 | Repair Champion (over 50 kg, so Eco Saver is lost) | leaf + rosette |
| 10 | Repair services | 800 | 0.95 | 50,020 | 57.65 | 6/10 | Low Impact Shopper, Repair Champion | leaf + rosette |
| 11 | Reusable household goods | 90 | 0.57 | 50,110 | 58.22 | 7/11 | Low Impact Shopper, Repair Champion | leaf + rosette |
| 12 | New clothing | 12,000 | 14.92 | 62,110 | 73.14 | 7/12 | Repair Champion | leaf + rosette |

**Result: all 12 steps passed.** Totals changed immediately after each *Add*, badges appeared **and disappeared**
exactly at their thresholds (Eco Saver at ≤ 50 kg with 3+ purchases; Low Impact Shopper at 3+ eco choices making up
≥ 60%), and each Turtle drawing showed only once it was earned. Every purchase also showed a random eco-tip toast.

## 3. Browser checks (Chrome, local test account with fictional data)

| Area | What I checked | Result |
| --- | --- | --- |
| Sign-in | Slate cover with Pip; sign in, create account and recover tabs work as before | ✅ |
| Page bar | Dashboard · Wishlist · Insights · Journey · History · Guide all open; bar stays at the top while scrolling | ✅ |
| Dashboard | Live estimate while typing, KPI cards, charts, goal rings, badges, Turtle leaf and rosette tiles, alternatives | ✅ |
| Pip's dock | Pot icon present; opens with a greeting using the username; *Tip* gives a new tip each press; *Quote* shows a quote; *Pet* gives heart eyes | ✅ |
| Pip's touch reactions | Tap → tip and bounce; double-tap → hides behind gloves, then "Peekaboo!"; five quick taps → dizzy; long press → "Big hug!"; stroke → tickled; 25 s idle → asleep, pointer wakes it; eyes follow the pointer | ✅ |
| Pip's moods | A month far over the goal makes Pip wilt and name the goal; a new purchase that changes its mood pops Pip open | ✅ |
| Insights | Pip pops to the centre with stage, mood bar and growth bar; closing returns it; trend chart with dashed goal line; mood-history timeline | ✅ |
| Eco journey | Level card and five-step evolution path show Pip growing, future forms greyed out | ✅ |
| History & Guide | Search, filters, sort, edit/delete with confirmation, CSV and JSON backup; Guide shows factors and sources | ✅ |
| Themes | Normal, Day, Night and Earth; every label, input and paragraph readable in Day; Earth recolours the canvas, buttons and Pip's dock; high contrast; motion switch | ✅ |
| Month line | Line draws itself in; purchase markers pop in; hover shows the day and its purchases; CO₂e / Spending and Running total / Per day switches redraw it; dragging the scrubber zooms (14–26 Nov) and Reset returns to the whole month; readable in Normal, Day, Night, Earth and high contrast | ✅ |
| Undo last entry | Removes only the newest entry (totals and the line update), shows a toast, and *Put it back* restores it | ✅ |
| Page bar while scrolled | Every page link (Dashboard → Guide) is clickable after scrolling, and each one opens its page | ✅ |
| Live deployment | The Streamlit Cloud app loads the sign-in page after the latest push (3 December 2026) | ✅ |

## 4. Bugs found while testing, and how I fixed them

| Found | Fix |
| --- | --- |
| On Streamlit Cloud, Insights crashed with a `TypeError` because the server kept an older `charts` module, and everything after the crash (Journey, History, Guide and Pip) disappeared | `app.py` now reloads `charts`, and Pip's dock renders before the pages, so one page can never hide Pip. Two regression tests cover this |
| Day theme: native text stayed light and was almost invisible | Day-theme styles now set dark ink for every label, input, metric and paragraph |
| The mood-history chart drew an empty strip; bar value labels were clipped | Rebuilt as a timeline of mood orbs; the bar scale leaves room for labels (tested) |
| Dropdown menus were see-through; goal rings read "kg 6.53 of kg 60.00" | Solid menus; rings now read "6.53 kg of 60.00 kg" |
| Turtle tiles left a large empty gap; the footprint drawing looked wrong | Leaf and rosette now sit side by side as compact tiles; the footprint was removed |
| Pip's leaves looked small and spiky, and growth stages looked too alike | Broader leaves; each stage adds visibly more leaves, with flowers at the top |
| Streamlit's sidebar arrow overlapped the rail's menu button | Arrow hidden behind the rail on desktop |
| Low-contrast primary-button text in high-contrast mode | White text on a dark primary button |
| After scrolling, Streamlit's invisible toolbar sat over the sticky page bar and swallowed clicks, so page links stopped working | The bar now sticks just below the header, and the header's empty area lets clicks through |
| The month line's first version placed every purchase marker in the top-left corner (the pop-in animation replaced its position), *Spending* showed "INR NaN", the zoom scrubber could only be moved, not drawn, at full view, and the footer was cut off | Markers sit in a positioning group with the animation inside; spending reads each purchase's price; at full view a drag draws a new range; the component is taller |
| After the page-bar fix, Streamlit's hidden sidebar arrow became clickable again and sat over the rail's settings button | The hidden arrow is click-through on desktop (tested) |
| (Earlier bar chart) In a narrow column the longest bar's value label was cut off ("4." instead of "4.09"), and the donut legend was truncated | Labels sit at the end of each track inside the chart, the bars get a wider column, and the duplicate donut legend is hidden beside the bars (tested) |

## 5. Usability feedback and what I changed

Five people tried the app (see [usability-feedback.md](usability-feedback.md)). Their feedback led to: a plain
explanation that CO₂e is an *estimate* with everyday equivalents; a month summary, goal rings and a six-month trend;
an animation switch (and later a calmer canvas without video); better mobile layout and private accounts; and the
mindful wishlist with eco points and levels.

## 6. Earlier release checks (still valid)

Before the v3 redesign I verified the hosted setup on Neon PostgreSQL (connection, schema, two-account isolation,
saves across connections, stale-edit rejection), real email verification and reset links, redeployment and provider
backup restoration, using temporary QA accounts that I then deleted.

## 7. Known limits

- A full keyboard-only and screen-reader audit has not been done; the app has keyboard focus, ARIA labels and text for every colour state, but that is not a certification.
- CO₂e figures are rough reference estimates (US sector averages × price), not measured product footprints.
