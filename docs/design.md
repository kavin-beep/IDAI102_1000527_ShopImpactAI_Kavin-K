# Stage 1 · Understand the problem and plan the design

This is my planning record for ShopImpact (Scenario 1). It covers who the app is for, the problem it solves, the
feelings it should create, the features I planned (must-have and nice-to-have), the colour palette, and the
wireframes I drew before building the current version.

## 1. Who will use it?

| User | What they need | What that means for the design |
| --- | --- | --- |
| **Students and young adults** (my main user) | A quick way to log a purchase on a phone between classes and see whether a month is "good" | Four short inputs, a live estimate as they type, one-tap page switching, works at 390 px wide |
| **Eco-curious families** | A shared, plain-language picture of the month's spending and impact | Large numbers, everyday comparisons (car km, phone charges), no carbon jargon without an explanation |
| **First-time users** | Confidence that the numbers are honest | Every estimate is labelled *price × category factor*, with sources and limits in the *How it works* page |

## 2. Pain points it solves

1. **Hidden impact:** a receipt shows the price, never the environmental cost. → a live CO₂e estimate for every purchase.
2. **No overview:** people forget what they bought last month. → a monthly dashboard, goal rings and a six-month trend.
3. **No practical next step:** "buy less" is vague. → greener alternatives for each product type and a *compare a different choice* tool.
4. **Impulse buys:** → a mindful wishlist with a 7-day cool-off.
5. **Sustainability feels like a chore or a telling-off.** → badges, Turtle drawings and Pip the plant pal reward good choices.

## 3. Emotions to create: awareness, empowerment and fun (not guilt)

I wanted people to feel these three things, and designed for each:

| Emotion | How the design creates it |
| --- | --- |
| **Awareness** | Live estimate, monthly totals, everyday equivalents, mood history |
| **Empowerment** | Personal goals with sliders, alternatives for every category, the wishlist's *skip it* button, honest explanations |
| **Fun, not guilt** | Pip cheers, grows leaves and flowers and gives tips; badges and Turtle drawings celebrate choices; going over a goal gives a gentle comment and a tip, never a red warning screen |

## 4. Feature plan: must-have and nice-to-have

I sorted the features into the brief's compulsory features (must-have) and optional extras (nice-to-have), first as a
mind-map and then as the table below.

<img src="media/feature-mindmap.svg" alt="Feature mind-map: ShopImpact in the centre, six must-have features, three nice-to-have features from the brief and five of my own" width="100%"/>
 Every row is built; the last column shows where.

| Priority | Feature | Where it is built |
| --- | --- | --- |
| Must-have | Inputs: product type, price, brand (+ date) | Dashboard → *Add a purchase* (`app.py`) |
| Must-have | Real-time CO₂ calculation (price × multiplier) | Live preview strip; `logic.impact()` |
| Must-have | Monthly dashboard of total spend and CO₂ | KPI cards, an animated month line with a control bar and zoom scrubber, goal rings (`app.py`, `line_chart.py`) |
| Must-have | Badges: Eco Saver, Low Impact Shopper (+ Repair Champion) | `logic.badges()` with fixed rules |
| Must-have | Greener alternatives for each product type | `data/product_catalog.json` → `alternatives`, plus named options in `data/alternative_links.json` |
| Must-have | Turtle graphic for eco-friendly choices | `tools/draw_rewards.py` draws a leaf and a badge rosette with `turtle` |
| Nice-to-have (brief) | Random eco tip after each purchase | Toast after every purchase (`data/eco_tips.json`) |
| Nice-to-have (brief) | Dark / high-contrast mode | Normal, Day, Night and Earth themes plus high contrast |
| Nice-to-have (brief) | Motivational quotes | Pip's *Quote* button (`mascot.QUOTES`) |
| Nice-to-have (mine) | A friendly companion | Pip the plant pal: 6 moods, 5 growth stages, tips, touch reactions, Insights pop-up |
| Nice-to-have (mine) | Personal goals | Spending and CO₂e goal sliders that drive goal rings and Pip's mood |
| Nice-to-have (mine) | Mindful wishlist, Eco journey, Insights | 7-day cool-off, eco points and levels, six-month trends |
| Nice-to-have (mine) | Private accounts and backups | Argon2id passwords, recovery codes, JSON backup and CSV export |

## 5. Visual style and palette

The brief asks for earth tones (green, beige, blue, brown) and friendly icons. The default **Normal** theme is a calm
"stone and garden" palette: a slate-blue base (river stone and dusk sky), sage green for positive results, sun yellow
for Pip and clay for over-goal states. The **Earth** theme is the brief's palette in full: a forest-green canvas,
wheat-beige text, soil-brown buttons and leaf-green accents. I let users switch between them in the drawer, or open
`?theme=Earth`.

| Token | Colour | Earth tone it stands for | Use |
| --- | --- | --- | --- |
| Slate | `#3E4B53` → `#56666E` | river stone / dusk sky (blue) | Canvas and hero spotlight |
| Mist | `#DCE6EA` / `#EEF2F4` | morning mist | Text, primary buttons, nav underline |
| Sage | `#9FD8B4` | leaves (green) | Positive states, chips, chart accents |
| Sun yellow | `#F7D46B` | sunlight | Pip's pot, highlights |
| Clay | `#E59A86` | terracotta (brown) | Over-goal states, always paired with text |
| Day theme | `#D3E2E8` → `#EEF4F6` with ink `#26323A` | light sky | Bright-room reading |
| Earth theme | forest `#4E5D40` → `#36412F`, wheat `#F3EEDF`, soil `#C8A96B`, leaf `#A8D5A2` | forest, wheat, soil, leaves | The brief's earthy palette, one switch away |

Font: **DM Sans** (17 px base for readability) with large numbers on cards and small uppercase labels. Icons sit next
to every category, and colour is never the only signal; there is always a text label as well.

## 6. Wireframes

**Signed-in dashboard.** I put the inputs at the top, the monthly dashboard is in the centre, and badges, Turtle drawings
and tips are in the side column, as the brief suggests. Pip's pot icon waits in the bottom-right corner.

<img src="media/wireframe-dashboard.svg" alt="Wireframe: page bar, hero with Pip, inputs at the top, monthly dashboard in the centre, badges and Turtle drawings on the side, Pip's corner dock" width="100%"/>

**Insights pop-up**

```text
Insights tab opens -> the page dims and Pip pops to the centre:
            +--------------------------------------+
            |   INSIGHTS . PIP'S GROWTH CHECK       |
            |   Pip is worried                      |
            |   Stage 3 of 5 . Sapling              |
            |            (    Pip    )              |
            |  [ Pip says: comment + growth ]       |
            |  MOOD   [clay ... yellow ... sage] o  |
            |  GROWTH [=======.........]            |
            |        [ Back to my corner ]          |
            +--------------------------------------+
```

**Page map**

```text
Sign in ─► Dashboard ─┬─ Mindful wishlist ─(buy)─► purchase
                      ├─ Insights (Pip pop-up, trends, mood history)
                      ├─ Eco journey (levels, Pip's evolution)
                      ├─ History & backups (search, edit, CSV, JSON)
                      └─ How it works (factors, sources, privacy)
```

## 7. Pip's design plan

I planned each of Pip's behaviours against a need:

| Need | Design decision |
| --- | --- |
| Opened from a pet icon in the corner | A pot icon sits bottom-right; Pip pops out with a greeting that uses the user's name |
| Tips on click | Each tap gives the next tip; when the user is over a goal, corrective tips come first |
| Expression changes with high CO₂e | Six moods from one 0–100 score (CO₂e or spending pressure); leaves droop and brown, tears and smog appear as the score drops |
| A comment when buying beyond the goal | The comment names the goal that was exceeded; when a purchase changes its mood, Pip pops out and reacts |
| Growth levels | Seed → Seedling → Sapling → Leafy buddy → Blooming champion; +3 / +1 for months inside the CO₂e / spending goal, −2 for a month over the CO₂e goal, +1 per reuse choice, +2 per skipped wish |
| Mood bar on Insights | A colour track with a pot marker, the number and a text label, exposed as an ARIA meter |
| Accessible | Keyboard-focusable, live-region speech bubble, text for every state, Escape to close, reduced motion respected |

## 8. How the plan changed (design history)

- In **v1** I used an earthy green-and-cream palette with the monthly goals in a sidebar.
- In **v2** ("Conscious Market Journal") I added market and forest video. Usability feedback ([usability-feedback.md](usability-feedback.md)) said the moving video distracted people while typing and slowed phones, so I added a motion switch and later removed the video.
- In **v3** ("Slate Studio", current) I moved to a calmer, faster canvas and replaced the decorative tree mascot with Pip, so the companion actually reacts to the user's goals.
