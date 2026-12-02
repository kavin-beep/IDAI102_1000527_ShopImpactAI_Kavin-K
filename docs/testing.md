# Test evidence

I verified this with Python 3.12.14 and Streamlit 1.55.0 on 3 October 2026.

## Automated checks

I ran all 94 tests successfully using `python -m unittest discover -s tests -v`. I ran `python -m pip check`, and it reported no broken requirements.

Twenty core tests cover Decimal arithmetic, validation, month/year boundaries, totals, badge thresholds, category alternatives, source-factor derivation, no invented reuse discount, backup validation, explicit legacy migration and CSV formula neutralization. Sixteen account tests cover isolation, persistence across a new database connection, salted hashes, weak/duplicate credentials, lockout, conflicting saves, recovery rotation, session revocation/expiry, password-reset races during login, deletion and rejection of SQLite in public mode. Streamlit tests cover the login gate, empty state, invalid input, purchase editing/deletion, persistent preferences, registration, filtered edit choices and immediate goal changes in Insights.

Seven Insights tests cover year boundaries, empty calendar months, exact totals and rounded averages, missing versus zero-spend baselines, combined filters and numeric sorting without changing saved records.

I wrote seven setup-helper tests to verify TLS requirements, provider parameters, hidden credentials in error messages and unchanged settings after connection failure, including clipboard setup and safe connection diagnostics. I use mocks, so these tests do not connect to an external database.

I use temporary databases in all automated account tests. I do not write to personal accounts. I keep 15 synthetic records in the sample fixture without loading them into the live application.

Email coverage includes case-insensitive matching, invalid and duplicate email rejection, shared login lockout across aliases, password-confirmed linking/change, recovery by email and repeatable migration of an existing SQLite database with purchases and sessions preserved. UI checks exercise email registration/login and adding an email to an existing account. Explicit environment settings override private file settings, so UI tests stay isolated even when this workspace is configured for Neon.

I applied and verified the email migration with Neon using a temporary account. Case-insensitive email login, username login, duplicate-email rejection and password-confirmed email change passed. I deleted the temporary account. I confirmed in Chrome that the hosted-configured app shows the email-or-username sign-in field and email registration field, then I refreshed the sign-in screenshot.

On 3 October 2026, I passed nine email-action tests and six SMTP/link tests without real email delivery. I covered verification gating, hashed and single-use tokens, expiry, purpose isolation, resend cooldown, email-change invalidation, recovery-code invalidation, concurrent token claims, reset session revocation, deletion cleanup, trusted link addresses and verified SSL/STARTTLS. I also passed three interface tests covering verification confirmation, query-token removal, reset completion and immediate home-page access after signup even when delivery is enabled. I kept the sign-in screen free of a Verify email tab; optional verification remains in the signed-in sidebar.

I ran Neon checks that passed for verification gating, verification completion, email-link password reset, session revocation and replay rejection. I deleted the temporary account. Since those initial checks, I completed the external end-to-end checks, including real email delivery, public deployment workflows, redeployment and provider backup restoration.

## Browser evidence

On 3 October 2026, I reviewed the redesigned sign-in page, dashboard, Insights, filtered history, rewards and saved contrast settings in Chrome. At 390 pixels, the sign-in and collapsed-sidebar dashboard had no horizontal document overflow. I confirmed that searching to zero matches hides edit/delete controls without changing saved purchases. I corrected caption opacity so the chosen text colours remain readable. I updated the images using 15 synthetic entries in a separate SQLite database. Streamlit's startup secret-file loading required me to direct this preview to its own settings file; I did not use real Neon accounts. The actual Neon-configured app's sign-in screen also loaded successfully after I made the changes.

After I simplified signup on 3 October 2026, I used Chrome to verify the running Neon-backed app: the Verify email tab is absent, registration immediately opens the home dashboard, and subsequent sign-in works with both a case-normalized email and username. I deleted the synthetic QA account and refreshed the sign-in screenshot.

A service-cache regression test verifies that a reloaded account implementation receives a fresh cached service. This prevents stale exception classes from escaping interface error handling while developing. A separate interface test confirms incorrect credentials produce a normal message without crashing. Existing SQLite accounts still do not automatically migrate to Neon.

I used an isolated QA server and test database for actual Chrome browser checks. I verified registration, sign-in, purchase entry, Repair Champion/Turtle display, JSON download, deletion followed by JSON restoration, saved contrast preferences and persistence after refresh. I confirmed that the 390-pixel mobile view with the sidebar collapsed had no horizontal document overflow. I inspected the desktop and mobile screenshots and stored the evidence in `docs/screenshots/`. I used fictional test identities and shop inputs in the screenshots.

I found low-contrast primary-button text under the contrast override during my review. I updated the stylesheet to preserve white text on a dark green primary button and darken captions. This particular change came from implementation review; participant feedback was collected separately and is recorded in `docs/usability-feedback.md`.

The achievement Turtle SVG is generated through Python Turtle navigation. Separately, the signed-in app places a
browser-rendered SVG turtle animation tracing a leaf and its center vein beside the Eco Tree Companion in one
bottom-corner dock. The app motion toggle and device reduced-motion preference show the completed leaf with a
stationary turtle instead. The optional desktop preview still depends on working Tk.

## Remaining checks

In my pre-repository review on 3 October 2026, I reran all 79 tests successfully in the project virtual environment and found no broken installed requirements. I added a UI regression test that deliberately supplies invalid email settings, verifies a safe warning without exposing the setting, signs in, saves a purchase, and confirms that email reset remains disabled. Email failure no longer prevents access to the shopping app. The test uses a disposable SQLite database; I sent no real emails or modified live Neon accounts during this review.

I checked the Git ignore rules using temporary Git metadata without initializing a repository in this project. I excluded private settings, databases, virtual environments, environment files and recovery-code downloads while keeping example settings included. I ran a targeted credential-pattern scan of eligible text files and found no real credentials. I reviewed five matching database strings in setup tests and confirmed they are synthetic fixtures. This was a targeted check, not an independent security audit.

I verified Neon PostgreSQL separately on 2 October 2026. I completed live checks for connection, schema creation, registration, login, two-account isolation, saved purchases across new database connections, stale-edit rejection and logout. I deleted the temporary QA accounts and confirmed that the actual app's sign-in page rendered with hosted settings. This is additional live evidence, separate from the 94 automated tests.

Human usability feedback was collected from five respondents and is recorded in `docs/usability-feedback.md`. External end-to-end checks for email, the public deployment, redeployment and provider backup restoration are complete. Full keyboard and screen-reader accessibility remain unverified. The narrow-screen screenshot is evidence of that viewport only, not a certification for every browser/device. A source-backed estimate remains approximate and is not independently validated carbon accounting.

## 2026 data and design update

On 25 November 2026, I ran all 94 tests successfully. The suite includes older-backup opt-in, immutable recalculation and confirmation before changing saved estimates. See [2026 update](2026-update.md) for source evidence and compatibility. I refreshed the presentation and PDF guides for this repository state.

On 27 November 2026, after restoring the project virtual environment's pinned dependencies, I reran `python -m unittest discover -s tests`. All 94 tests passed, including the sign-in and account workflows.

On 2 December 2026, I added Streamlit UI regression tests for the bottom-corner Eco Tree Companion: its distinct
expressions, compact motion-off fallback, signed-in greeting and click-to-cycle quotes. The browser-rendered Turtle now
traces its leaf inside the same dock, rather than appearing elsewhere in the app.

I added a six-month expression bar to Insights with fixed explanations for the tree's happy, proud and concerned
states. The selected month's explanation follows the bar and uses the same mood rules as the bottom-corner mascot. The
full suite now has 99 tests, and all 99 passed with the project virtual environment using
`python -m unittest discover -s tests -v`.

## 2026 v3: "Slate Studio" and Pip update

On 2 December 2026 I ran `python -m unittest discover -s tests` with Python 3.12 and Streamlit 1.55: **all 114 tests passed**.
New and changed coverage:

- `tests/test_mascot.py` (15 tests): the 50-point boundary at the goal, all six moods, spending over budget changing the expression, the capped wishlist bonus, invalid goals, growth from good and bad months with a floor at zero, skipped wishes, stage progress, mood-aware tips, mood-history rows, unique SVG ids and labels, a face for every mood and touch reaction, the dock greeting and the Insights mood meter.
- `tests/test_app.py`: Turtle artwork markup for the leaf, footprint and badge; a reuse purchase that draws the leaf and footprint and shows an eco-tip toast; the signed-in Pip dock data (and that the old tree dock is gone); the Insights growth and mood panel with an ARIA meter and the selected month's comment; a very large purchase making Pip wilt; and the mood-history chart's tooltips.

Browser check, using an isolated local SQLite account seeded with the 15 synthetic purchases from `tests/sample_purchases.json`, spread over six months:

| Step | Expected | Result |
| --- | --- | --- |
| Open the sign-in page | Slate cover with Pip, left rail; sign-in works as before | ✅ |
| Sign in | Home shows the wordmark, underline nav, `/03` index, Pip centre stage, headline, CTA and the This month / Turtle leaf / Tip strip | ✅ |
| A month far above the spending goal | Pip wilts: brown drooping leaves, tears, smog and a gasping face, and names the goal exceeded | ✅ |
| Click *Insights* in the hero nav | The Insights tab opens and Pip pops to the centre with stage, mood bar, growth bar and comment; the corner panel closes | ✅ |
| Close the pop-up | The growth and mood panel shows the mood bar, growth bar and five stages | ✅ |
| Tap the pot icon | Pip pops out of the corner with a greeting that uses the username | ✅ |
| Leave the page idle | Pip dozes off (Zzz) and wakes when the pointer moves | ✅ |
| All moods and stages | Rendered side by side from the same drawing code (`docs/media/v4/08-pip-moods-stages.png`) | ✅ |
| Turtle artwork | Leaf, footprint and rosette render from Python Turtle strokes (`docs/media/v4/07-turtle-art.png`) | ✅ |

Fixes made during this check: Streamlit's own sidebar arrow overlapped the rail's menu button, so it is now hidden behind the rail on desktop; Pip's leaves first looked small and spiky, so they were made broader and taller; leaf outlines, veins and the top-stage flowers did not show because CSS classes do not reach shapes reused with `<use>`, so their colours are now set on the shapes; growth stages looked too alike, so each stage now adds visibly more leaves; "become an in full bloom" grammar led to renaming the top stage *Blooming champion*; and the first footprint and rosette Turtle recipes were redrawn with corrected geometry. Screenshots are in `docs/media/v4/`.

Not yet verified for v3: a full keyboard-only and screen-reader pass, real phones, and the redeployed Streamlit Cloud app after this push.

### Follow-up: page bar, Pip's evolution, cinematic charts and fixes

On 2 December 2026, after a full page-by-page review, **all 116 tests passed**. Changes and fixes:

- **Removed the footprint drawing**; the dashboard now shows the Turtle leaf and badge rosette as compact tiles side by side. Before, the tiles were stacked full-size in the right column and left a large empty gap beside them.
- **Page bar replaces the tab strip:** a sticky wordmark / underline nav / *Add a purchase* bar switches pages by clicking the visually hidden Streamlit tabs. The sign-in page's own tabs are unaffected. Leftover tab scroll arrows are hidden.
- **Eco journey:** the level card and a five-step evolution path now show Pip growing instead of emoji icons.
- **Day theme:** native Streamlit text (markdown, labels, inputs, expanders, metrics, slider) is now dark on the light canvas; before, it stayed light and was nearly invisible.
- **Charts:** the mood-history chart rendered as an empty strip (zero-height bars) and is now a timeline of mood orbs; bar value labels were clipped at the right edge; the trend chart gained a dashed goal line.
- **Other fixes:** goal rings now read "6.53 kg of 60.00 kg" instead of "kg 6.53 of kg 60.00"; the blue info boxes now match the theme; dropdown menus were see-through and are now solid; Pip's "wants to say hi" hint now fades after six seconds; tables are excluded from the entrance animation and use fixed column widths, so every column draws on first view.

New tests: the page bar links all six pages and Eco journey shows five Pip forms; the trend chart draws a dashed goal line; the bar scale leaves room for value labels; the mood timeline's tooltips; and no footprint artwork is rendered. Page-by-page screenshots are in `docs/media/pages/`.

### Follow-up: Streamlit Cloud crash, missing pages and Pip

On the live app, Insights crashed with a `TypeError` in `charts.trend_area(..., goal=...)`. Streamlit Community Cloud keeps already-imported modules between deploys, and `app.py` refreshed `ui` and `journey` but not `charts`, so the older chart code (without the new `goal` option) was still used. Because the crash stopped the script part-way through, everything after it never rendered: the Journey, History and Guide pages and Pip's corner dock. Fixes:

- `app.py` now reloads `charts` after `ui`, and the sign-in page looks up `ui.brand_panel` at call time.
- Pip's dock is now rendered **before** the pages, so a problem on any page can never hide Pip.
- The *Add a purchase* button was removed from the page bar (the hero's *Start this month* button still jumps to the form).
- New regression tests: the app works with a deliberately stale `charts.trend_area` and still renders Journey, History, Guide and Pip; Pip's dock loads ahead of the pages; the page bar has no purchase button. **All 118 tests pass.**

Browser check of every Pip feature (local test account): pet icon present; open shows the greeting; *Tip* gives a new tip each press; *Quote* shows a quote; *Pet* → heart eyes; tap → tip with a bounce; double-tap → hides behind its gloves, then "Peekaboo!"; five quick taps → dizzy; long press → "Big hug!"; stroking → tickled; 25 s idle → asleep, pointer → wakes; eyes follow a real pointer left and right; a mood change pops Pip open with "Oh no…"; close works; Insights pops Pip to the centre with stage and mood, taps give tips, close returns it; taps on the Home, Insights and Journey Pips give tips; Journey shows five Pip forms; History and Guide render; no errors on any page.
