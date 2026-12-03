"""Exercise the real Streamlit interface without a browser."""
import unittest
import os
import tempfile
from unittest.mock import patch
from accounts import Accounts
from accounts import AccountError
from sqlalchemy import text
from pathlib import Path
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"


def by_label(elements, label):
    """Find a Streamlit AppTest element by its visible label."""
    return next(item for item in elements if item.label == label)


class AppTests(unittest.TestCase):
    """Exercise sign-in and shopping workflows through Streamlit's AppTest interface."""
    def setUp(self):
        """Point the app at an isolated database and create a test account."""
        self.tmp = tempfile.TemporaryDirectory()
        self.url = "sqlite:///" + (Path(self.tmp.name) / "ui.db").as_posix()
        self.env = patch.dict(os.environ, {"SHOPIMPACT_DATABASE_URL": self.url, "SHOPIMPACT_PUBLIC": "false", "SHOPIMPACT_EMAIL_ENABLED": "false"})
        self.env.start()
        self.require_verified_test = False
        self.db = Accounts(self.url)
        self.db.register("alice", "Testing only password 123")

    def tearDown(self):
        """Dispose cached services and restore the environment after each UI test."""
        from account_ui import account_service
        account_service(self.url, False, False).engine.dispose()
        if self.require_verified_test:
            account_service(self.url, False, True).engine.dispose()
        account_service.clear()
        self.db.engine.dispose()
        self.env.stop()
        self.tmp.cleanup()

    def app(self):
        """Launch the app, sign in as the test user, and return its dashboard state."""
        app = AppTest.from_file(str(APP), default_timeout=30).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.metric), 0)
        app.text_input(key="login_name").set_value("alice")
        app.text_input(key="login_password").set_value("Testing only password 123")
        by_label(app.button, "Sign in").click().run()
        self.assertFalse(app.exception)
        return app

    def test_initial_empty_dashboard(self):
        """Verifies initial empty dashboard."""
        app = self.app()
        self.assertEqual(app.metric[0].value, "INR 0.00")
        self.assertEqual(app.session_state["account_data"]["purchases"], [])

    def test_themes_work_before_sign_in_and_preserve_account_data(self):
        """Verifies themes work before sign in and preserve account data."""
        app = AppTest.from_file(str(APP), default_timeout=30).run()
        app.selectbox(key="visual_theme").select("Night").run()
        self.assertFalse(app.exception)
        self.assertTrue(any("si-night" in item.value for item in app.markdown))
        app.checkbox(key="scenery_motion").uncheck().run()
        self.assertTrue(any("si-night si-paused" in item.value for item in app.markdown))
        app.text_input(key="login_name").set_value("alice")
        app.text_input(key="login_password").set_value("Testing only password 123")
        by_label(app.button, "Sign in").click().run()
        self.assertEqual(app.selectbox(key="visual_theme").value, "Night")
        original = app.session_state["account_data"].copy()
        for theme in ["Day", "Normal", "Night", "Earth"]:
            app.selectbox(key="visual_theme").select(theme).run()
            self.assertFalse(app.exception)
            self.assertEqual(app.session_state["account_data"], original)
        # Earth applies the brief's earthy palette: forest green canvas, wheat text and soil-brown buttons.
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn("si-scenery si-earth", markup)
        self.assertIn("--si-bg-2:#36412F", markup)
        app.selectbox(key="visual_theme").select("Night").run()
        app.checkbox(key="contrast").check().run()
        self.assertTrue(any(".si-scenery {display:none;}" in item.value for item in app.markdown))
        # The hidden sidebar arrow stays click-through on desktop, so the rail settings button is reachable.
        import ui
        self.assertIn('[data-testid="stExpandSidebarButton"] * {pointer-events:none;}', ui.BASE_CSS)

    def test_turtle_art_replays_genuine_turtle_strokes(self):
        """Verifies each Python Turtle drawing is embedded with ordered pen strokes and a caption."""
        import ui

        for name in ("leaf", "badge"):
            markup = ui.turtle_art_markup(name, "caption text")
            self.assertIn('<figure class="si-turtle-art">', markup)
            self.assertIn('pathLength="1" style="--i:0"', markup)
            self.assertIn("Drawn by Python Turtle", markup)
            self.assertIn("caption text", markup)
        self.assertEqual(ui.turtle_art_markup("missing"), "")
        self.assertIn("@keyframes si-pen {from {stroke-dashoffset:1;}}", ui.BASE_CSS)

    def test_reuse_purchase_shows_turtle_leaf_and_tip_toast(self):
        """Verifies an eco-friendly purchase draws the Turtle leaf (and no footprint) and gives a tip."""
        app = self.app()
        app.selectbox(key="new_category").select("Second-hand clothing").run()
        app.number_input(key="new_price").set_value(200.0).run()
        app.text_input(key="new_brand").set_value("Local thrift").run()
        app.button(key="add").click().run()
        self.assertFalse(app.exception)
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn("A Turtle leaf for a reuse, repair or reusable choice", markup)
        self.assertIn('<div class="si-turtle-row">', markup)
        self.assertNotIn("Turtle footprint", markup)
        import ui
        self.assertEqual(ui.turtle_art_markup("footprint"), "")
        self.assertTrue(any("Eco tip:" in item.value for item in app.toast))

    def test_signed_in_app_renders_pip_dock_and_old_tree_is_gone(self):
        """Verifies the corner pet loader renders for signed-in users and the old tree dock is removed."""
        import ui
        import pet_ui

        with patch("pet_ui.components.html") as render:
            pet_ui.render_dock(pet_ui.dock_payload("alice", __import__("mascot").pet_state(5, 10), __import__("mascot").growth_stage(0),
                                                    ["tip"], ["quote"]))
            script = render.call_args.args[0]
        self.assertIn("P.__pip.update(", script)
        self.assertIn('"username": "alice"', script)
        self.assertNotIn("</script>\"", script)
        self.assertFalse(hasattr(ui, "tree_mascot"))
        app = self.app()
        self.assertFalse(any("A little encouragement" == button.label for button in app.button))
        self.assertFalse(any("Hi, alice!" in item.value for item in app.caption))

    def test_insights_shows_pip_stage_mood_bar_and_selected_month_comment(self):
        """Verifies Insights shows Pip centre stage with a mood bar, growth stage and month comment."""
        import mascot

        app = self.app()
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn('class="pip-inline"', markup)
        self.assertIn('role="meter"', markup)
        self.assertIn("Pet mood bar", markup)
        self.assertIn("Stage 1 of 5", markup)
        selected_month = app.selectbox(key="insight_month").value
        expected = f"{selected_month} · Thriving: {mascot.MOOD_COMMENTS['thriving']}"
        self.assertTrue(any(expected in item.value for item in app.info))

    def test_over_goal_purchases_change_pip_expression(self):
        """Verifies buying far beyond the goal changes Pip's mood and comment on Insights."""
        app = self.app()
        app.selectbox(key="new_category").select("New electronics").run()
        app.number_input(key="new_price").set_value(900000.0).run()
        app.text_input(key="new_brand").set_value("Gadget store").run()
        app.button(key="add").click().run()
        self.assertFalse(app.exception)
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn('data-mood="distressed"', markup)
        self.assertIn("Pip is wilting in the smog!", markup)

    def test_mood_history_chart_exposes_month_mood_score_and_reason(self):
        """Verifies Pip's mood timeline plots each month's score with mood colours and fixed-reason tooltips."""
        import charts

        chart = charts.mood_history_bar([
            {"Month": "2026-01", "Mood": "Sad", "Score": 25.0, "Comment": "Above the goal."},
            {"Month": "2026-02", "Mood": "Happy", "Score": 75.0, "Comment": "Within the goal."},
        ], "#EEF2F4")
        spec = chart.to_dict()
        orbs = next(layer for layer in spec["layer"] if "tooltip" in layer.get("encoding", {}))
        self.assertEqual(orbs["encoding"]["x"]["field"], "Month")
        self.assertEqual(orbs["encoding"]["y"]["field"], "Score")
        self.assertEqual(orbs["encoding"]["color"]["field"], "Mood")
        self.assertEqual([field["field"] for field in orbs["encoding"]["tooltip"]], ["Month", "Mood", "Score", "Comment"])

    def test_trend_chart_draws_dashed_goal_line_and_donut_legend_is_optional(self):
        """Verifies the cinematic trend shows the goal, and the donut legend can be hidden."""
        import charts

        trend = charts.trend_area(["2026-01", "2026-02"], [10.0, 30.0], "Estimated CO₂e (kg)", "#EEF2F4", goal=25.0).to_dict()
        rules = [layer for layer in trend["layer"] if layer["mark"]["type"] == "rule"]
        self.assertEqual(rules[0]["mark"]["strokeDash"], [6, 6])
        def legends(chart):
            return [layer["encoding"]["color"].get("legend", "default") for layer in chart.to_dict()["layer"] if "color" in layer.get("encoding", {})]
        self.assertTrue(all(item is None for item in legends(charts.category_donut({"Repair services": 4.0}, "kg", "#EEF2F4", legend=False))))
        self.assertTrue(all(item is not None for item in legends(charts.category_donut({"Repair services": 4.0}, "kg", "#EEF2F4"))))

    def test_month_line_series_and_cinematic_controls(self):
        """Verifies the dashboard line: day data stops at today, every purchase is plotted, and the page has the
        control bar, scrubber, animations, keyboard reading, goal line and a reduced-motion fallback."""
        from datetime import date
        import json
        import line_chart
        import logic

        buys = [logic.make_purchase("Second-hand clothing", 400, "Thrift", "2026-12-02"),
                logic.make_purchase("New electronics", 36000, "Store <b>", "2026-12-05")]
        data = line_chart.month_series(buys, "2026-12", today=date(2026, 12, 9))
        self.assertEqual((data["days"], data["last"]), (31, 9))  # current month: the line stops at today
        self.assertEqual([p["day"] for p in data["purchases"]], [2, 5])
        self.assertEqual(line_chart.month_series(buys, "2026-12", today=date(2027, 1, 3))["last"], 31)  # past month: full month
        html = line_chart.month_line_html(buys, "2026-12", "Earth", co2_goal=50, spend_goal=10000, today=date(2026, 12, 9))
        for piece in ['data-v="co2"', 'data-v="spend"', 'data-v="total"', 'data-v="day"', 'id="scrub"', 'id="reset"',
                      "getPointAtLength", "@keyframes pop", "@keyframes pulse", "ArrowRight", "prefers-reduced-motion", "class:'goal'"]:
            self.assertIn(piece, html)
        self.assertIn('"line": "#F3EEDF"', html)  # Earth colours
        self.assertIn("replace(/[&<>]/g, '')", html)  # shop names are stripped of HTML before the tooltip shows them
        payload = json.loads(html.split("const D = ")[1].split(", C = ")[0].replace(r"<\/", "</"))
        self.assertEqual(payload["goals"], {"co2": 50.0, "spend": 10000.0})
        self.assertTrue(payload["motion"])
        self.assertFalse(json.loads(line_chart.month_line_html(buys, "2026-12", high_contrast=True).split("const D = ")[1].split(", C = ")[0])["motion"])

    def test_undo_last_entry_then_put_it_back(self):
        """Verifies Undo last entry removes only the most recent purchase, and Put it back restores it."""
        app = self.app()
        for brand, price in [("First shop", 300.0), ("Second shop", 900.0)]:
            app.text_input(key="new_brand").set_value(brand).run()
            app.number_input(key="new_price").set_value(price).run()
            app.button(key="add").click().run()
        self.assertEqual([p["brand"] for p in app.session_state["account_data"]["purchases"]], ["First shop", "Second shop"])
        app.button(key="undo_last").click().run()
        self.assertFalse(app.exception)
        self.assertEqual([p["brand"] for p in app.session_state["account_data"]["purchases"]], ["First shop"])
        self.assertEqual(app.metric[0].value, "INR 300.00")
        self.assertTrue(any("Removed Second shop" in item.value for item in app.toast))
        app.button(key="redo_last").click().run()
        self.assertFalse(app.exception)
        self.assertEqual([p["brand"] for p in app.session_state["account_data"]["purchases"]], ["First shop", "Second shop"])
        self.assertEqual(app.metric[0].value, "INR 1,200.00")
        self.assertEqual(len(self.db.load(self.db.login("alice", "Testing only password 123"))["purchases"]), 2)
        # An entry removed by someone else in the same browser tab is never offered to this account.
        app.session_state["undone_purchase"] = ("bob", {**app.session_state["account_data"]["purchases"][0], "id": "bob-entry"})
        app.run()
        self.assertFalse(any(button.key == "redo_last" for button in app.button))

    def test_page_bar_replaces_tab_strip_and_journey_shows_pip_evolving(self):
        """Verifies the wordmark/nav page bar links every tab and Eco journey shows Pip's five forms."""
        app = self.app()
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn('class="si-top si-pagebar"', markup)
        for label in ["Dashboard", "Mindful wishlist", "Insights", "Eco journey", "History &amp; backups", "How it works"]:
            self.assertIn(f'data-si-tab="{label}"', markup)
        self.assertIn('<ol class="si-evo"', markup)
        self.assertEqual(markup.count('aria-label="Pip at level '), 5)
        self.assertIn('aria-label="Pip at eco level 1, Seedling"', markup)
        self.assertIn("Pip is a Seedling", markup)

    def test_stale_chart_module_is_refreshed_so_insights_and_later_pages_render(self):
        """Verifies a retained older charts module (as on Community Cloud) cannot crash Insights or hide later pages and Pip."""
        import charts

        def old_trend_area(months, values, measure, ink):
            raise AssertionError("stale chart code was used")

        with patch.object(charts, "trend_area", old_trend_area), patch("pet_ui.components.html") as render:
            app = self.app()
            self.assertFalse(app.exception)
        self.assertTrue(any("P.__pip.update(" in call.args[0] for call in render.call_args_list))  # Pip's dock rendered
        markup = " ".join(item.value for item in app.markdown)
        self.assertIn("Pip is a Seedling", markup)          # Eco journey page rendered
        self.assertTrue(any("Your purchase history" in item.value or "No purchases yet" in item.value for item in app.markdown))
        self.assertIn("An honest estimate, a helpful habit", markup)  # How it works page rendered

    def test_pip_dock_renders_before_pages_and_page_bar_has_no_purchase_button(self):
        """Verifies Pip's dock loads ahead of the page content and the page bar holds only the wordmark and nav."""
        with patch("pet_ui.components.html") as render:
            app = self.app()
            self.assertFalse(app.exception)
        scripts = [call.args[0] for call in render.call_args_list]
        self.assertTrue(any("P.__pip.update(" in script for script in scripts))
        bar = next(item.value for item in app.markdown if "si-pagebar" in item.value and "<header" in item.value)
        self.assertNotIn("Add a purchase", bar)
        self.assertIn('data-si-tab="Eco journey"', bar)

    def test_deployment_refreshes_cached_rules_and_backup_version(self):
        """Verifies deployment refreshes cached rules and backup version."""
        import logic
        import storage
        from unittest.mock import patch
        with patch.object(logic, "VERSION", "epa-2022-inr-reference-v2"), patch.object(
            storage, "VERSION", "epa-2022-inr-reference-v2"
        ):
            app = self.app()
            self.assertFalse(app.exception)
            self.assertEqual(logic.VERSION, "useeio-2024-inr-reference-v3")
            self.assertEqual(storage.VERSION, logic.VERSION)

    def test_saved_estimates_change_only_after_confirmed_recalculation(self):
        """Verifies saved estimates change only after confirmed recalculation."""
        from logic import make_purchase, VERSION
        from datetime import date
        row = make_purchase("New clothing", 1000, "Saved shop", date.today())
        row.update(methodology="epa-2022-inr-reference-v2", estimated_co2="1.53")
        token = self.db.login("alice", "Testing only password 123")
        saved = self.db.load(token)
        self.db.save(token, [row], saved["settings"], saved["revision"])
        app = self.app()
        self.assertEqual(app.metric[1].value, "1.53 kg")
        self.assertTrue(by_label(app.button, "Recalculate saved estimates").disabled)
        app.checkbox(key="approve_recalculation").check().run()
        by_label(app.button, "Recalculate saved estimates").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[1].value, "1.24 kg")
        latest = self.db.load(token)
        self.assertEqual(latest["purchases"][0]["methodology"], VERSION)
        self.assertEqual(latest["settings"], saved["settings"])

    def test_invalid_email_configuration_does_not_block_accounts(self):
        # Misconfigured optional SMTP must not break sign-in or purchase saving.
        """Verifies invalid email configuration does not block accounts."""
        with patch.dict(os.environ, {"SHOPIMPACT_EMAIL_ENABLED": "true"}), patch(
            "account_ui.email_settings", return_value={
                "SHOPIMPACT_EMAIL_ENABLED": True,
                "SHOPIMPACT_SMTP_PORT": "PRIVATE_INVALID_SETTING",
            }
        ):
            app = self.app()
            self.assertEqual(app.metric[0].value, "INR 0.00")
            self.assertEqual(len(app.warning), 1)
            self.assertNotIn("PRIVATE_INVALID_SETTING", app.warning[0].value)
            app.text_input(key="new_brand").set_value("Local shop")
            app.button(key="add").click().run()
            self.assertFalse(app.exception)
            self.assertEqual(len(app.session_state["account_data"]["purchases"]), 1)
            by_label(app.button, "Sign out").click().run()
            self.assertFalse(app.exception)
            self.assertTrue(by_label(app.button, "Send password-reset email").disabled)


    def test_history_filters_limit_edit_choices_and_keep_saved_data(self):
        """Verifies history filters limit edit choices and keep saved data."""
        app = self.app()
        app.text_input(key="new_brand").set_value("First shop")
        app.button(key="add").click().run()
        app.text_input(key="new_brand").set_value("Second shop")
        app.button(key="add").click().run()
        by_label(app.text_input, "Search purchases").set_value("Second shop").run()
        choices = by_label(app.selectbox, "Choose a purchase to edit").options
        self.assertEqual(len(choices), 1)
        self.assertIn("Second shop", choices[0])
        by_label(app.text_input, "Search purchases").set_value("No matches").run()
        self.assertFalse(app.exception)
        self.assertFalse(any(item.label == "Choose a purchase to edit" for item in app.selectbox))
        self.assertEqual(len(app.session_state["account_data"]["purchases"]), 2)

    def test_insights_follow_logged_month_and_saved_goal(self):
        """Verifies insights follow logged month and saved goal."""
        app = self.app()
        app.text_input(key="new_brand").set_value("Insight shop")
        app.button(key="add").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(by_label(app.metric, "Average purchase").value, "INR 500.00")
        self.assertEqual(by_label(app.metric, "Spending goal remaining").value, "INR 9,500.00")
        self.assertEqual(by_label(app.metric, "Change from previous month").value, "No prior entries")
        app.number_input(key="budget").set_value(100.0)
        by_label(app.button, "Save goals & appearance").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(by_label(app.metric, "Above spending goal").value, "INR 400.00")

    def test_wishlist_skip_and_buy_keep_goals_and_history_separate(self):
        """Verifies wishlist skip and buy keep goals and history separate."""
        app = self.app()
        for name in ["Headphones", "Jacket"]:
            by_label(app.text_input, "What is it?").set_value(name)
            by_label(app.button, "Add to wishlist").click().run()
            self.assertFalse(app.exception)
        wishlist = app.session_state["account_data"]["settings"]["wishlist"]
        self.assertEqual([w["name"] for w in wishlist], ["Headphones", "Jacket"])
        app.button(key=f"skip_{wishlist[0]['id']}").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["account_data"]["purchases"], [])
        self.assertEqual(by_label(app.metric, "Kept in your pocket").value, "INR 1,000.00")
        app.button(key=f"buy_{wishlist[1]['id']}").click().run()
        self.assertFalse(app.exception)
        saved = app.session_state["account_data"]
        self.assertEqual([p["brand"] for p in saved["purchases"]], ["Jacket"])
        self.assertEqual({w["status"] for w in saved["settings"]["wishlist"]}, {"skipped", "bought"})
        app.number_input(key="budget").set_value(2000.0)
        by_label(app.button, "Save goals & appearance").click().run()
        latest = self.db.load(self.db.login("alice", "Testing only password 123"))
        self.assertEqual(latest["settings"]["budget"], 2000.0)
        self.assertEqual(len(latest["settings"]["wishlist"]), 2)

    def test_incorrect_login_shows_message_without_crashing(self):
        """Verifies incorrect login shows message without crashing."""
        app = AppTest.from_file(str(APP), default_timeout=30).run()
        app.text_input(key="login_name").set_value("alice")
        app.text_input(key="login_password").set_value("incorrect password")
        by_label(app.button, "Sign in").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Email, username or password is incorrect" in item.value for item in app.error))
        self.assertEqual(len(app.metric), 0)

    def test_new_user_logs_twelve_varied_purchases_and_everything_updates_live(self):
        """Brief Stage 4: act as a new user, enter 12 expensive, cheap, eco and non-eco purchases through the
        real form, and check after every single entry that totals, badges and Turtle drawings are correct."""
        import re
        from decimal import Decimal
        import logic

        purchases = [  # (product type, price in INR, brand): a deliberate mix of cheap/expensive and eco/non-eco
            ("Second-hand clothing", 400, "Local thrift"), ("Repair services", 300, "Corner cobbler"),
            ("Reusable household goods", 650, "Zero-waste store"), ("Refurbished electronics", 1500, "Refurb hub"),
            ("New clothing", 2500, "Mall brand"), ("Single-use household goods", 120, "Supermarket"),
            ("Leather footwear", 7500, "Shoe store"), ("Second-hand clothing", 250, "Charity shop"),
            ("New electronics", 36000, "Electronics store"), ("Repair services", 800, "Phone repair"),
            ("Reusable household goods", 90, "Market stall"), ("New clothing", 12000, "Designer store")]
        app = self.app()
        logged = []
        for step, (category, price, brand) in enumerate(purchases, start=1):
            app.selectbox(key="new_category").select(category).run()
            app.number_input(key="new_price").set_value(float(price)).run()
            app.text_input(key="new_brand").set_value(brand).run()
            app.button(key="add").click().run()
            self.assertFalse(app.exception, f"step {step}")
            self.assertTrue(any("Eco tip:" in item.value for item in app.toast), f"step {step}")
            logged.append(logic.make_purchase(category, price, brand, app.session_state["account_data"]["purchases"][-1]["purchase_date"]))
            totals = logic.summary(logged)
            metrics = {m.label: m.value for m in app.metric}
            # Totals update immediately after each purchase.
            self.assertEqual(metrics["Monthly spend"], f"INR {totals['spend']:,.2f}", f"step {step}")
            self.assertEqual(metrics["Estimated CO₂e"], f"{totals['co2']:,.2f} kg", f"step {step}")
            self.assertEqual(metrics["Reuse & repair choices"], f"{totals['lower']} / {step}", f"step {step}")
            # Badges follow the fixed rules exactly, including losing Eco Saver once the month passes 50 kg.
            shown = sorted(s.value.replace("🏅 ", "") for s in app.success if s.value.startswith("🏅"))
            self.assertEqual(shown, sorted(logic.badges(logged)), f"step {step}")
            # Turtle drawings appear only when earned: a leaf for eco choices, a rosette for badges.
            markup = " ".join(item.value for item in app.markdown)
            self.assertEqual("reuse, repair or reusable choice" in markup, totals["lower"] > 0, f"step {step}")
            self.assertEqual(bool(re.search(r"\d+ badges? this month", markup)), bool(logic.badges(logged)), f"step {step}")
        self.assertEqual(len(app.session_state["account_data"]["purchases"]), 12)
        self.assertEqual(sum(Decimal(p["price"]) for p in logged), Decimal("62110"))
        # The month ends over 50 kg with 7 of 12 eco choices (58%), so only Repair Champion is still earned.
        self.assertEqual(logic.badges(logged), ["Repair Champion"])

    def test_blank_brand_rejected(self):
        """Verifies blank brand rejected."""
        app = self.app()
        app.button(key="add").click().run()
        self.assertEqual(len(app.error), 1)
        self.assertEqual(app.session_state["account_data"]["purchases"], [])

    def test_add_edit_delete(self):
        """Verifies add edit delete."""
        app = self.app()
        app.text_input(key="new_brand").set_value("Local repair shop")
        app.selectbox(key="new_category").select("Repair services")
        app.button(key="add").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value, "INR 500.00")
        self.assertTrue(any("Repair Champion" in item.value for item in app.success))
        by_label(app.number_input, "Edit price (INR)").set_value(800.0)
        by_label(app.button, "Save changes").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[0].value, "INR 800.00")
        by_label(app.checkbox, "Confirm deletion of this purchase").check().run()
        by_label(app.button, "Delete selected purchase").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["account_data"]["purchases"], [])

    def test_refresh_retains_purchases_and_settings(self):
        """Verifies refresh retains purchases and settings."""
        app = self.app()
        self.assertFalse(any(r.label == "Workspace" for r in app.radio))
        app.text_input(key="new_brand").set_value("Saved shop")
        app.button(key="add").click().run()
        app.checkbox(key="contrast").check()
        app.number_input(key="budget").set_value(15000.0)
        by_label(app.button, "Save goals & appearance").click().run()
        by_label(app.button, "Sign out").click().run()
        self.assertEqual(len(app.metric), 0)
        fresh = self.app()
        self.assertEqual(fresh.metric[0].value, "INR 500.00")
        self.assertEqual(fresh.number_input(key="budget").value, 15000.0)
        self.assertTrue(fresh.checkbox(key="contrast").value)

    def test_registration_then_login(self):
        """Verifies registration then login."""
        app = AppTest.from_file(str(APP), default_timeout=30).run()
        self.assertEqual([tab.label for tab in app.tabs], ["Sign in", "Create account", "Recover account"])
        by_label(app.text_input, "Choose a username").set_value("bob")
        by_label(app.text_input, "Email address").set_value("bob@example.test")
        by_label(app.text_input, "Choose a password").set_value("Testing only password 123")
        by_label(app.text_input, "Confirm password").set_value("Testing only password 123")
        by_label(app.button, "Create account").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.session_state["recovery_code"])
        self.assertEqual(app.metric[0].value, "INR 0.00")
        self.assertTrue(app.session_state["auth_token"])
        self.assertTrue(app.session_state["account_created"])
        self.assertTrue(any(item.label == "Save your account recovery code" for item in app.expander))
        by_label(app.button, "Sign out").click().run()
        app.text_input(key="login_name").set_value("BOB@example.test")
        app.text_input(key="login_password").set_value("Testing only password 123")
        by_label(app.button, "Sign in").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["account_data"]["username"], "bob")
        self.assertEqual(app.session_state["account_data"]["email"], "bob@example.test")

    def test_existing_account_can_link_email_then_sign_in(self):
        """Verifies existing account can link email then sign in."""
        app = self.app()
        by_label(app.text_input, "Sign-in email").set_value("alice@example.test")
        by_label(app.text_input, "Current password").set_value("Testing only password 123")
        by_label(app.button, "Save sign-in email").click().run()
        self.assertFalse(app.exception)
        by_label(app.button, "Sign out").click().run()
        app.text_input(key="login_name").set_value("alice@example.test")
        app.text_input(key="login_password").set_value("Testing only password 123")
        by_label(app.button, "Sign in").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["account_data"]["email"], "alice@example.test")

    def test_verification_link_is_removed_from_url_and_requires_confirmation(self):
        """Verifies verification link is removed from url and requires confirmation."""
        self.db.set_email(self.db.login("alice", "Testing only password 123"), "alice@example.test", "Testing only password 123")
        _, token = self.db.request_email_action("alice@example.test", "verify")
        app = AppTest.from_file(str(APP), default_timeout=30)
        app.query_params["email_action"] = "verify"
        app.query_params["email_token"] = token
        app.run()
        self.assertFalse(app.exception)
        self.assertNotIn("email_token", app.query_params)
        self.assertFalse(self.db.load(self.db.login("alice", "Testing only password 123"))["email_verified"])
        by_label(app.button, "Confirm email verification").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(self.db.load(self.db.login("alice", "Testing only password 123"))["email_verified"])
        self.assertFalse(any(token in item.value for item in app.code))

    def test_email_reset_screen_revokes_sessions(self):
        """Verifies email reset screen revokes sessions."""
        old = self.db.login("alice", "Testing only password 123")
        self.db.set_email(old, "alice@example.test", "Testing only password 123")
        _, verify = self.db.request_email_action("alice@example.test", "verify")
        self.db.consume_email_action(verify, "verify")
        with self.db.engine.begin() as db:
            db.execute(text("UPDATE email_requests SET next_allowed=0"))
        _, token = self.db.request_email_action("alice@example.test", "reset")
        app = AppTest.from_file(str(APP), default_timeout=30)
        app.query_params["email_action"] = "reset"
        app.query_params["email_token"] = token
        app.run()
        by_label(app.text_input, "New password").set_value("New temporary testing password 456")
        by_label(app.text_input, "Confirm new password").set_value("New temporary testing password 456")
        by_label(app.button, "Save new password").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.session_state["recovery_code"])
        with self.assertRaises(AccountError):
            self.db.load(old)
        self.assertTrue(self.db.login("alice@example.test", "New temporary testing password 456"))

    def test_email_enabled_registration_opens_home_before_verification(self):
        """Verifies email enabled registration opens home before verification."""
        with patch("account_ui.configured_mailer", return_value=object()), patch("account_ui.queue_email_action") as deliver:
            app = AppTest.from_file(str(APP), default_timeout=30).run()
            by_label(app.text_input, "Choose a username").set_value("bob")
            by_label(app.text_input, "Email address").set_value("bob@example.test")
            by_label(app.text_input, "Choose a password").set_value("Testing only password 123")
            by_label(app.text_input, "Confirm password").set_value("Testing only password 123")
            by_label(app.button, "Create account").click().run()
            deliver.assert_called_once()
            self.assertFalse(app.exception)
            self.assertEqual(app.metric[0].value, "INR 0.00")
            self.assertEqual(app.session_state["account_data"]["email"], "bob@example.test")
            self.assertFalse(app.session_state["account_data"]["email_verified"])
            self.assertTrue(app.session_state["auth_token"])


if __name__ == "__main__":
    unittest.main()
