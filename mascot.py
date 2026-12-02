"""Pip the plant pal: mood, growth and tip rules for the ShopImpact mascot.

Pure Python with no interface code, so every rule is easy to test. Pip reacts
to the user's own goals: estimated CO₂e against the carbon goal and spending against
the spending goal. Moods and growth are encouragement, not measurements of real-world
emissions or verified savings.
"""
from logic import CATALOG, month_records, summary

NAME = "Pip"

# (minimum mood score, key, label, emoji) — ordered from best to worst.
MOODS = [
    (85, "thriving", "Thriving", "🤩"),
    (68, "happy", "Happy", "😊"),
    (50, "calm", "Calm", "🙂"),
    (35, "worried", "Worried", "😟"),
    (20, "sad", "Sad", "😢"),
    (0, "distressed", "Wilting", "🥀"),
]
MOOD_KEYS = [key for _, key, _, _ in MOODS]
MOOD_LABELS = {key: label for _, key, label, _ in MOODS}
MOOD_EMOJI = {key: emoji for _, key, _, emoji in MOODS}
MOOD_COLORS = {
    "thriving": "#5EF2B0", "happy": "#7BE0A0", "calm": "#8FB8FF",
    "worried": "#F5C76B", "sad": "#F2915E", "distressed": "#FF5D7A",
}

MOOD_COMMENTS = {
    "thriving": "Pip is blooming! Your estimated CO₂e and spending sit well inside your goals.",
    "happy": "Pip is happy and leafy. You are comfortably within your goals this month.",
    "calm": "Pip is calm. You are close to a goal, so a mindful pause would help.",
    "worried": "Pip looks worried and its leaves are drooping. You have gone past a goal this month.",
    "sad": "Pip is sad and thirsty. Purchases are well above your goal. Try a repair, reuse or wishlist pause.",
    "distressed": "Pip is wilting in the smog! This month is far above your goal. Every skipped buy helps.",
}

# (minimum growth points, key, label, emoji, size scale for the drawing)
STAGES = [
    (0, "seed", "Seed", "🌰", 0.78),
    (3, "seedling", "Seedling", "🌱", 0.84),
    (12, "sapling", "Sapling", "🪴", 0.9),
    (28, "leafy", "Leafy buddy", "🌿", 0.96),
    (50, "blooming", "Blooming champion", "🌸", 1.0),
]

QUOTES = [
    "Small choices can grow into lasting habits.",
    "A mindful pause is progress, too.",
    "The greenest product is often the one you already own.",
    "Small seeds grow into tall trees.",
    "Be kind to yourself while you care for the planet.",
    "Every thoughtful purchase is a vote for the world you want.",
]

GROWTH_RULES = {"within_carbon": 3, "within_budget": 1, "over_carbon": -2, "lower_choice": 1, "skipped": 2}

TIPS = {
    "general": [
        "Tap my pot to say hi — and pause before every 'add to cart'.",
        "Second-hand first: pre-loved clothes skip most of the new-production footprint.",
        "Repairing a gadget usually beats replacing it. I love a good fix!",
        "Park impulse buys in the Mindful wishlist for 7 days. Most wants fade.",
        "Reusable bottles, bags and boxes keep single-use plastic out of my soil.",
        "Borrow or rent things you will only use once.",
        "Fewer, better things: quality lasts longer than trends.",
    ],
    "good": [
        "You are inside your goals — keep that rhythm going!",
        "Every month inside your goal helps me grow a new leaf.",
        "Celebrate a no-buy day today. I will cheer with both gloves!",
    ],
    "bad": [
        "Too much CO₂e makes my leaves droop. Try skipping one non-essential buy.",
        "Over the goal? Check the Mindful wishlist before the next purchase.",
        "Swap one new item for a refurbished or second-hand one this week.",
        "Could something you already own do the job? Shopping your cupboard is free.",
    ],
}


def _ratio(used, goal):
    """Share of a goal used, treating a missing or zero goal as no pressure."""
    return float(used) / float(goal) if goal and float(goal) > 0 else 0.0


def mood_score(estimated_co2, carbon_goal, spend=0, budget=0, co2_not_added=0):
    """Return a 0–100 mood score; 50 means exactly at the tightest goal."""
    if not carbon_goal or float(carbon_goal) <= 0:
        raise ValueError("The monthly CO₂e goal must be greater than zero.")
    pressure = max(_ratio(estimated_co2, carbon_goal), _ratio(spend, budget))
    score = 100 * (1 - pressure / 2)
    score += min(10.0, _ratio(co2_not_added, carbon_goal) * 20)
    return round(max(0.0, min(100.0, score)), 1)


def mood_for(score):
    """Map a mood score to Pip's mood key."""
    return next(key for minimum, key, _, _ in MOODS if score >= minimum)


def pet_state(estimated_co2, carbon_goal, spend=0, budget=0, co2_not_added=0):
    """Combine score, mood and the goal that is under the most pressure."""
    score = mood_score(estimated_co2, carbon_goal, spend, budget, co2_not_added)
    mood = mood_for(score)
    co2_ratio, spend_ratio = _ratio(estimated_co2, carbon_goal), _ratio(spend, budget)
    over = [name for name, ratio in (("estimated CO₂e", co2_ratio), ("spending", spend_ratio)) if ratio > 1]
    comment = MOOD_COMMENTS[mood]
    if over:
        comment += f" Over goal: {' and '.join(over)}."
    return {"score": score, "mood": mood, "label": MOOD_LABELS[mood], "emoji": MOOD_EMOJI[mood],
            "color": MOOD_COLORS[mood], "comment": comment, "co2_ratio": round(co2_ratio, 3),
            "spend_ratio": round(spend_ratio, 3), "over": over}


def growth_points(records, carbon_goal, budget, wishlist=()):
    """Growth earned month by month: within-goal months help, over-goal months set Pip back."""
    points = 0
    for month in sorted({p["purchase_date"][:7] for p in records}):
        totals = summary(month_records(records, month))
        if float(totals["co2"]) <= float(carbon_goal):
            points += GROWTH_RULES["within_carbon"]
        else:
            points += GROWTH_RULES["over_carbon"]
        if budget and float(totals["spend"]) <= float(budget):
            points += GROWTH_RULES["within_budget"]
        points = max(points, 0)
    points += sum(bool(CATALOG.get(p["product_type"], {}).get("lower_impact")) for p in records) * GROWTH_RULES["lower_choice"]
    points += sum(item.get("status") == "skipped" for item in wishlist) * GROWTH_RULES["skipped"]
    return max(points, 0)


def growth_stage(points):
    """Map growth points to a stage with progress toward the next one."""
    index = max(i for i, stage in enumerate(STAGES) if points >= stage[0])
    minimum, key, label, emoji, scale = STAGES[index]
    if index + 1 < len(STAGES):
        upcoming = STAGES[index + 1]
        progress, to_next, next_label = (points - minimum) / (upcoming[0] - minimum), upcoming[0] - points, upcoming[2]
    else:
        progress, to_next, next_label = 1.0, 0, None
    return {"index": index, "number": index + 1, "key": key, "label": label, "emoji": emoji, "scale": scale,
            "points": points, "progress": round(progress, 4), "to_next": to_next, "next_label": next_label}


def tips_for(mood, eco_tips=()):
    """Mood-aware tips first, then general tips and the app's own eco tips."""
    focus = TIPS["bad"] if mood in {"worried", "sad", "distressed"} else TIPS["good"]
    return list(focus) + TIPS["general"] + [tip for tip in eco_tips if tip not in TIPS["general"]]


def mood_history(trend, carbon_goal, budget, co2_not_added=0):
    """One mood per month of a monthly_trend() result, for the Insights mood bar."""
    rows = []
    for row in trend:
        state = pet_state(row["co2"], carbon_goal, row["spend"], budget, co2_not_added)
        rows.append({"Month": row["month"], "Mood": state["label"], "Score": state["score"], "Comment": state["comment"]})
    return rows
