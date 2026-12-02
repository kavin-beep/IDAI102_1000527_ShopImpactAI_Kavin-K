"""Rules for Pip the plant pal: mood, growth, tips and drawing states."""
import unittest

import mascot
import pet_ui
from logic import make_purchase


class MoodTests(unittest.TestCase):
    """Pip's mood follows the tightest goal and rewards skipped wishlist items."""

    def test_score_is_fifty_exactly_at_the_goal(self):
        """Verifies the score boundary at the goal and the bands either side."""
        self.assertEqual(mascot.mood_score(10, 10), 50.0)
        self.assertEqual(mascot.mood_for(50.0), "calm")
        self.assertEqual(mascot.mood_for(49.9), "worried")
        self.assertEqual(mascot.mood_score(0, 10), 100.0)

    def test_every_mood_is_reachable_from_carbon_alone(self):
        """Verifies six distinct expressions from thriving to distressed."""
        moods = [mascot.pet_state(co2, 100)["mood"] for co2 in (10, 50, 90, 120, 150, 250)]
        self.assertEqual(moods, ["thriving", "happy", "calm", "worried", "sad", "distressed"])

    def test_spending_over_budget_also_changes_the_expression(self):
        """Verifies buying more than the spending goal lowers the mood even with low CO2e."""
        state = mascot.pet_state(5, 100, spend=3000, budget=1000)
        self.assertEqual(state["mood"], "distressed")
        self.assertIn("Over goal: spending.", state["comment"])
        both = mascot.pet_state(130, 100, spend=1300, budget=1000)
        self.assertIn("estimated CO₂e and spending", both["comment"])

    def test_skipped_wishlist_items_give_a_capped_bonus(self):
        """Verifies the wishlist bonus lifts the score by at most ten points."""
        self.assertEqual(mascot.mood_score(50, 100, co2_not_added=10), 77.0)
        self.assertEqual(mascot.mood_score(50, 100, co2_not_added=10_000), 85.0)

    def test_invalid_goal_is_rejected(self):
        """Verifies a zero carbon goal raises a clear error."""
        with self.assertRaises(ValueError):
            mascot.mood_score(5, 0)


class GrowthTests(unittest.TestCase):
    """Growth comes from months kept inside goals, reuse choices and mindful skips."""

    def test_new_user_starts_as_an_egg(self):
        """Verifies an empty history is the first stage."""
        stage = mascot.growth_stage(mascot.growth_points([], 100, 1000))
        self.assertEqual((stage["key"], stage["number"], stage["to_next"]), ("seed", 1, 3))

    def test_good_months_grow_and_bad_months_set_back(self):
        """Verifies +3/+1 for a good month, −2 for an over-goal month and a floor at zero."""
        good = [make_purchase("Second-hand clothing", 100, "Shop", "2026-01-05")]
        self.assertEqual(mascot.growth_points(good, 100, 1000), 3 + 1 + 1)
        bad = [make_purchase("New electronics", 900000, "Shop", "2026-01-05")]
        self.assertEqual(mascot.growth_points(bad, 10, 1000), 0)
        mixed = good + [make_purchase("New electronics", 900000, "Shop", "2026-02-05")]
        self.assertEqual(mascot.growth_points(mixed, 100, 1000), 4 - 2 + 1)

    def test_skipped_wishes_count_and_stages_progress(self):
        """Verifies skipped wishes add growth and the last stage is complete."""
        self.assertEqual(mascot.growth_points([], 100, 1000, [{"status": "skipped"}] * 2), 4)
        self.assertEqual(mascot.growth_stage(12)["key"], "sapling")
        top = mascot.growth_stage(80)
        self.assertEqual((top["key"], top["progress"], top["next_label"]), ("blooming", 1.0, None))

    def test_tips_lead_with_mood_specific_advice(self):
        """Verifies worried moods get corrective tips first and app tips are appended once."""
        tips = mascot.tips_for("sad", ["Extra tip", mascot.TIPS["general"][0]])
        self.assertEqual(tips[0], mascot.TIPS["bad"][0])
        self.assertEqual(tips.count(mascot.TIPS["general"][0]), 1)
        self.assertIn("Extra tip", tips)
        self.assertEqual(mascot.tips_for("happy")[0], mascot.TIPS["good"][0])

    def test_mood_history_has_one_row_per_month(self):
        """Verifies the Insights mood bar rows carry month, mood, score and comment."""
        rows = mascot.mood_history([{"month": "2026-01", "co2": 5, "spend": 100}, {"month": "2026-02", "co2": 500, "spend": 100}], 100, 1000)
        self.assertEqual([r["Mood"] for r in rows], ["Thriving", "Wilting"])
        self.assertEqual(set(rows[0]), {"Month", "Mood", "Score", "Comment"})


class DrawingTests(unittest.TestCase):
    """The Pip drawing carries mood, stage and an accessible label."""

    def test_svg_has_unique_ids_mood_stage_and_label(self):
        """Verifies two drawings can share a page and expose their state in text."""
        stage = mascot.growth_stage(30)
        svg = pet_ui.pet_svg("abc", "worried", stage)
        self.assertIn('data-mood="worried"', svg)
        self.assertIn('data-stage="leafy"', svg)
        self.assertIn('id="abc-pot"', svg)
        self.assertIn("url(#abc-leaf)", svg)
        self.assertIn('aria-label="Pip the plant pal, worried, growth stage Leafy buddy"', svg)
        with self.assertRaises(ValueError):
            pet_ui.pet_svg("x", "grumpy", stage)

    def test_every_mood_and_interaction_has_a_face(self):
        """Verifies the stylesheet defines a mouth for each mood and every touch reaction."""
        for mood in mascot.MOOD_KEYS:
            self.assertIn(f'.pip[data-mood="{mood}"] .m-{mood}', pet_ui.PET_CSS)
        for fx in ("love", "dizzy", "happy", "sleepy", "surprised", "shell"):
            self.assertIn(f'.pip[data-fx="{fx}"]', pet_ui.PET_CSS)

    def test_dock_payload_greets_user_and_explains_growth(self):
        """Verifies the dock greeting, insight comment and stage details."""
        payload = pet_ui.dock_payload("alice", mascot.pet_state(150, 100), mascot.growth_stage(5), ["t"], ["q"])
        self.assertEqual(payload["username"], "alice")
        self.assertIn("I'm Pip, your plant pal! Today I feel sad", payload["greeting"])
        self.assertIn("7 more growth points", payload["insight_comment"])
        self.assertEqual(payload["mood"], "sad")
        self.assertIn('data-mood="sad"', payload["svg_dock"])

    def test_insights_stage_has_meter_growth_and_path(self):
        """Verifies the in-page stage exposes the mood bar value and all growth stages."""
        markup = pet_ui.insights_stage(mascot.pet_state(30, 100), mascot.growth_stage(12))
        self.assertIn('aria-valuenow="85"', markup)
        self.assertIn('<span class="on">🪴 Sapling</span>', markup)
        self.assertIn('<span class="done">🌰 Seed</span>', markup)
        self.assertIn("16 growth points to Leafy buddy", markup)


if __name__ == "__main__":
    unittest.main()
