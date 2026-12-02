# Design and intended needs

I designed ShopImpact for students, young adults and families who want to understand purchases without specialist knowledge. I prioritised quick entry, understandable totals, practical suggestions and encouragement without guilt. I used an earthy green and cream palette, visible labels, whitespace and a separate explanation of the model's limitations.

## Current layout

The 2026 "Conscious Market Journal" design places the app over slow, crossfading second-hand market, clothes-rack and forest footage (Mixkit, free licence) with a warm grain and bokeh layer. Panels are dark glass with Fraunces serif headlines, mono kickers and numbered section headings. The sign-in page pairs a video cover panel with labelled account forms; on narrow screens the panels stack. Day warms the footage with a sun glow, Night tints it blue with stars, and turning off animated scenery (or the device's reduced-motion setting) removes the video. High contrast switches to black, white and yellow with no footage. Captions keep their intended text colour without Streamlit's default opacity reduction. A shared stylesheet supports the same appearance across account and shopping pages.

```text
+----------------------+--------------------------------------------------+
| ShopImpact           | Title and reference estimate notice              |
| Account / sign out   | Dashboard | Insights | History | How it works     |
| High contrast        |                                                  |
|                      | Month selection                                  |
| Monthly goals        | Spending total | CO2 estimate | Lower choices    |
| Spending             |                                                  |
| Estimated CO2e       | Product type | Price | Brand | Date              |
|                      | Live impact preview                [Add purchase]|
| Backup reminder      | Category chart             | Achievements      |
|                      | Goal progress              | Turtle leaf       |
|                      |                            | Rotating tip      |
|                      | Alternatives and comparison                      |
+----------------------+--------------------------------------------------+
```

Insights shows six calendar months ending at a chosen month, average purchase, remaining or exceeded spending goal, previous-month change and largest spending category. Missing entries are described explicitly and are not treated as proof of zero spending or emissions.

History combines search, month and category filters with date/price/impact sorting. Filtered results have their own totals and CSV download. The edit selector follows the displayed results; a zero-result view hides edit/delete controls while full backups remain available. Editing, explicit delete confirmation and confirmed JSON restoration remain supported. The explanation tab describes assumptions and privacy. I reviewed the browser at a 390-pixel viewport with the sidebar collapsed and confirmed that the inputs stacked correctly; I detected no horizontal document overflow.

## Design choices

Use text labels with badge symbols so meaning is not conveyed by colour alone. Keep the most important totals above the chart. Present alternatives as options, without guilt or unsupported brand endorsements. Require sign-in before showing purchase data. Keep each account separate and show that entries save automatically. Recovery codes and explicit deletion support account ownership. Synthetic test entries never populate live accounts.

I reviewed high contrast in Chrome and corrected the primary-button text. I still need to complete full keyboard navigation, zoom and screen-reader assessments; a contrast toggle alone is not an accessibility certification.

## Feedback to collect

I will ask real people to add a purchase, find a monthly total, edit a mistake, compare two choices and save/restore a backup. I will record my observations and permission-appropriate notes. I have not conducted usability feedback yet.

## 2026 v3: "Slate Studio" and Pip the plant pal

### What changed and why

- **Who it is for:** the same students, young adults and families. The brief asks for "a friendly companion" and for users to feel **awareness, empowerment and fun (not guilt)**. The earlier tree mascot was only decoration, so v3 adds **Pip**, a cheerful potted plant (yellow pot with a face, broad leaves, white cartoon gloves and red sneakers) that reacts to your goals and can be played with. The heavy stock footage is replaced by a lighter, calmer canvas that loads faster on phones.
- **Layout reference:** a 3D-art studio landing-page concept with a matte slate canvas, a thin left rail (menu button and rotated links), a top bar with a wordmark, underline nav and a square call-to-action, a three-column hero with a `/01` index on the left, a large 3D character in the centre and a headline on the right, and an *Events | image | News* strip along the bottom. ShopImpact follows that structure closely, with Pip as the centre-stage character. A collage of modern web and app UI shots informed the *Day* (misty light) and *Night* (charcoal with a teal accent) themes.
- **Why a plant pal:** a growing plant is an intuitive picture of "doing well" — more leaves and flowers when you stay inside your goals, drooping brown leaves and smog when you go over them.

### Palette and type

| Token | Colour | Use |
| --- | --- | --- |
| Slate | `#3E4B53` → `#56666E` | Canvas and hero spotlight |
| Raised slate | `#5E6E77` | Matte buttons, the corner pet icon |
| Mist | `#DCE6EA` / `#EEF2F4` | Text, primary buttons, nav underline |
| Sage | `#9FD8B4` | Positive states, chips, chart accents |
| Pot yellow | `#F7D46B` | Pip's pot and arms |
| Sneaker red | `#E2513C` | Pip's sneakers |
| Clay | `#E59A86` | Over-goal states (always paired with text) |

Font: **DM Sans** for everything (17 px base for readability), with small uppercase letter-spaced labels such as *THIS MONTH* and *TIP OF THE DAY*. Text labels always accompany colour.

### Wireframe: signed-in home

```text
+------+---------------------------------------------------------------------------+
| ===  |  ShopImpact.     Dashboard  Wishlist  Insights  Journey  History  Guide   [Add a purchase] |
|      |                  ---                                                       |
|      |                                                                            |
|      |  /03                            ( spotlight )        [ Welcome back, demo ] |
|      |  ------                           .-------.          Shop mindful,         |
|      |  December 2026 overview          (  Pip   )          grow greener          |
|      |  Level 3 . Sapling                '-------'          Log what you buy ...  |
|      |  230 eco points                  ~ shadow ~          [ Start this month ]  |
|  P   |  5-month streak . 0 skips                                                  |
|  i   | +--------------------------------+-----------+---------------------------+ |
|  p   | | THIS MONTH                     |  Turtle   | TIP OF THE DAY            | |
|      | | Spending . INR 56,250          |   leaf    | A small idea from Pip     | |
| Ins. | | Estimated CO2e . 50.3 kg       |  (art)    | How estimates work...     | |
| Goals| +--------------------------------+-----------+---------------------------+ |
|      |  Dashboard | Wishlist | Insights | Journey | History | How it works       |
|      |  /01 ----  Monthly overview                                [month v]      |
|      |  [ Spend ] [ CO2e ] [ Reuse choices ]                                     |
|      |  Add a purchase: type | price | brand | date  -> LIVE PREVIEW  [Add]      |
|      |  Charts + goal rings             | Badges + Turtle art + tip               |
|      |                                                              [Pip panel]  |
|      |                                                                  [pot]    |
+------+---------------------------------------------------------------------------+
```

### Wireframe: Insights pop-up

```text
Insights tab opens -> the page dims and Pip pops to the centre:
            +--------------------------------------+
            |   INSIGHTS . PIP'S GROWTH CHECK       |
            |   Pip is worried                      |
            |   Stage 3 of 5 . Sapling              |
            |            (    Pip    )              |
            |  [ Pip says: comment + growth ]       |
            |  MOOD   [red ... amber ... sage]  o   |
            |  GROWTH [=======.........]            |
            |        [ Back to my corner ]          |
            +--------------------------------------+
```

### Pip's design plan

| Need | Design decision |
| --- | --- |
| Opened from a pet icon in the corner | A pot icon sits bottom-right; Pip pops out with a greeting that uses the user's name. Whether the panel is open is remembered for the tab |
| Tips on click | Each tap gives the next tip. When the user is over a goal, corrective tips come first |
| Expression changes with high CO₂e | Six moods come from one 0–100 score (CO₂e or spending pressure). Leaves droop and brown, tears, sweat and smog appear as the score drops |
| A comment when buying beyond the goal | The comment names the goal that was exceeded (CO₂e, spending or both). When a purchase changes its mood, Pip pops out and reacts |
| Growth levels from managing goals | Seed → Seedling → Sapling → Leafy buddy → Blooming champion, with more leaves at each stage and flowers at the top. +3 and +1 for months inside the CO₂e and spending goals, −2 for a month over the CO₂e goal, +1 per reuse choice, +2 per skipped wish |
| Mood bar on Insights | A colour track with a pot marker, the number and a text label, exposed as an ARIA meter |
| Highly interactive | Tap (tip, jump or spin), stroke (tickle the leaves), long press (hug), double-tap (hide behind its gloves), five quick taps (dizzy), idle (dozes off); eyes follow the pointer, gloves wave, 3D tilt, ripples and hearts |
| Accessible | Keyboard-focusable button and Pip, a live-region speech bubble, text for every state, Escape to close, and the motion switch and reduced-motion setting respected |

The earlier tree mascot and its browser turtle animation are removed, so the app has one companion instead of two.
