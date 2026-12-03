"""Cinematic Altair charts for the Slate Studio theme.

Each chart layers a soft "glow" mark under the main mark (a wider, faint copy) so lines,
bars and points read as lit objects on the slate canvas. Every colour is paired with a
text label or tooltip, and every chart keeps its numbers readable.
"""
import altair as alt
import pandas as pd
from ui import CATEGORY_COLORS

FONT = "DM Sans"
SCALE = alt.Scale(domain=list(CATEGORY_COLORS), range=list(CATEGORY_COLORS.values()))
HEADROOM = 2.0  # tracks run twice as far as the longest bar, leaving room for the value label at the track's end
ACCENT, MIST, GOLD = "#9FD8B4", "#DCE6EA", "#E8C872"


def _style(chart, ink):
    """Apply shared transparent styling with soft dashed gridlines and readable labels."""
    grid = "rgba(127,140,148,.20)"
    return (chart.configure(background="transparent", font=FONT, padding={"left": 4, "right": 16, "top": 10, "bottom": 4})
            .configure_axis(labelColor=ink, titleColor=ink, gridColor=grid, gridDash=[2, 5], domain=False, ticks=False,
                            labelFontSize=12, titleFontSize=11, titleFontWeight=500, labelPadding=10, titlePadding=14,
                            labelOpacity=.85, titleOpacity=.65)
            .configure_legend(labelColor=ink, titleColor=ink, labelFontSize=12, titleFontSize=11, titleFontWeight=500,
                              symbolType="circle", symbolSize=110, labelOpacity=.85, titleOpacity=.65)
            .configure_view(strokeWidth=0))


def _frame(grouped):
    """Convert category totals into the labelled tabular data Altair expects."""
    return pd.DataFrame({"Category": list(grouped), "Value": [round(float(v), 2) for v in grouped.values()]})


def category_bars(grouped, unit, ink):
    """Sorted category bars on faint tracks, with a soft glow and value labels that never clip."""
    data = _frame(grouped)
    top = float(data["Value"].max()) or 1.0
    data["Track"] = top * HEADROOM
    x_scale = alt.Scale(domain=[0, top * HEADROOM], nice=False)
    base = alt.Chart(data).encode(
        y=alt.Y("Category:N", sort="-x", title=None, axis=alt.Axis(labelLimit=190)),
        tooltip=[alt.Tooltip("Category:N"), alt.Tooltip("Value:Q", title=unit, format=",.2f")])
    track = base.mark_bar(cornerRadius=12, size=24, color="rgba(255,255,255,.06)").encode(x=alt.X("Track:Q", scale=x_scale, title=unit))
    glow = base.mark_bar(cornerRadiusEnd=14, size=34, opacity=.16).encode(
        x=alt.X("Value:Q", scale=x_scale), color=alt.Color("Category:N", scale=SCALE, legend=None))
    bars = base.mark_bar(cornerRadiusEnd=12, size=24, opacity=.95).encode(
        x=alt.X("Value:Q", scale=x_scale), color=alt.Color("Category:N", scale=SCALE, legend=None))
    fmt = ",.0f" if unit == "INR" or top >= 100 else ",.2f"
    # Each value sits at the right end of its own track, so it stays inside the chart however narrow the column is.
    labels = base.mark_text(align="right", dx=-8, fontSize=13, fontWeight=600, color=ink).encode(
        x=alt.X("Track:Q", scale=x_scale), text=alt.Text("Value:Q", format=fmt))
    return _style((track + glow + bars + labels).properties(height=max(170, 58 * len(data))), ink)


def category_donut(grouped, unit, ink, legend=True):
    """A thick rounded donut with a glowing outer halo, a large centre total and a unit caption.

    Set legend=False when the donut sits beside the category bars, which already name each colour.
    """
    data = _frame(grouped)
    total = data["Value"].sum()
    data["Share"] = data["Value"] / total if total else 0
    theta = alt.Theta("Value:Q", stack=True)
    key = alt.Legend(orient="bottom", title=None, columns=2, values=list(data["Category"])) if legend else None
    color = alt.Color("Category:N", scale=SCALE, legend=key)
    halo = alt.Chart(data).mark_arc(innerRadius=112, outerRadius=124, cornerRadius=10, padAngle=0.03, opacity=.22).encode(theta=theta, color=color)
    arc = alt.Chart(data).mark_arc(innerRadius=72, outerRadius=106, cornerRadius=12, padAngle=0.03).encode(
        theta=theta, color=color,
        tooltip=[alt.Tooltip("Category:N"), alt.Tooltip("Value:Q", title=unit, format=",.2f"), alt.Tooltip("Share:Q", format=".0%")])
    centre = alt.Chart(pd.DataFrame({"t": [f"{total:,.0f}" if total >= 100 else f"{total:,.1f}"]})).mark_text(
        fontSize=30, fontWeight=600, color=ink, dy=-8).encode(text="t:N")
    caption = alt.Chart(pd.DataFrame({"t": [unit.split(" (")[0].upper()]})).mark_text(
        fontSize=10, fontWeight=600, color=ink, opacity=.6, dy=18).encode(text="t:N")
    return _style((halo + arc + centre + caption).properties(height=340), ink)


def trend_area(months, values, measure, ink, goal=None):
    """A glowing six-month line over a gradient wash, with lit points, value labels and an optional dashed goal line."""
    data = pd.DataFrame({"Month": months, "Value": values})
    top = max(values + ([goal] if goal else [])) or 1.0
    y = alt.Y("Value:Q", title=measure, scale=alt.Scale(domain=[0, top * 1.18], nice=False))
    base = alt.Chart(data).encode(x=alt.X("Month:N", title=None, axis=alt.Axis(labelAngle=0)))
    gradient = alt.Gradient(gradient="linear", x1=1, x2=1, y1=1, y2=0, stops=[
        alt.GradientStop(color="rgba(159,216,180,0.0)", offset=0),
        alt.GradientStop(color="rgba(159,216,180,0.14)", offset=0.55),
        alt.GradientStop(color="rgba(220,230,234,0.38)", offset=1)])
    area = base.mark_area(interpolate="monotone", color=gradient).encode(y=y)
    glow = base.mark_line(interpolate="monotone", color=ACCENT, strokeWidth=12, opacity=.12).encode(y=y)
    line = base.mark_line(interpolate="monotone", color=MIST, strokeWidth=2.6).encode(y=y)
    halo = base.mark_point(filled=True, size=380, color=ACCENT, opacity=.16).encode(y=y)
    dots = base.mark_point(filled=True, size=90, color=ACCENT, stroke="#3E4B53", strokeWidth=2, opacity=1).encode(
        y=y, tooltip=[alt.Tooltip("Month:N"), alt.Tooltip("Value:Q", title=measure, format=",.2f")])
    labels = base.mark_text(dy=-18, fontSize=11, fontWeight=600, color=ink, opacity=.85).encode(
        y=y, text=alt.Text("Value:Q", format=",.0f" if top >= 100 else ",.1f"))
    layers = area + glow + line + halo + dots + labels
    if goal:
        rule_data = pd.DataFrame({"Goal": [goal], "Label": [f"Goal {goal:,.0f}"]})
        rule = alt.Chart(rule_data).mark_rule(color=GOLD, strokeDash=[6, 6], strokeWidth=1.6, opacity=.9).encode(y="Goal:Q")
        tag = alt.Chart(rule_data).mark_text(align="right", baseline="bottom", dy=-6, fontSize=11, fontWeight=600, color=GOLD).encode(
            y="Goal:Q", x=alt.value("width"), text="Label:N")
        layers = layers + rule + tag
    return _style(layers.properties(height=340), ink)


def mood_history_bar(rows, ink):
    """Pip's six-month mood timeline: a glowing score line with mood-coloured orbs and fixed explanations."""
    import mascot
    data = pd.DataFrame(rows)
    labels = [mascot.MOOD_LABELS[key] for key in mascot.MOOD_KEYS]
    colors = [mascot.MOOD_COLORS[key] for key in mascot.MOOD_KEYS]
    color = alt.Color("Mood:N", scale=alt.Scale(domain=labels, range=colors), legend=alt.Legend(title="Pip's mood", orient="bottom", columns=6))
    y = alt.Y("Score:Q", title="Mood score", scale=alt.Scale(domain=[0, 112], nice=False), axis=alt.Axis(values=[0, 50, 100]))
    base = alt.Chart(data).encode(x=alt.X("Month:N", sort=None, title=None, axis=alt.Axis(labelAngle=0)))
    calm = alt.Chart(pd.DataFrame({"y": [50]})).mark_rule(color=ink, opacity=.18, strokeDash=[3, 5]).encode(y="y:Q")
    line = base.mark_line(interpolate="monotone", color=MIST, strokeWidth=2, opacity=.55).encode(y=y)
    halo = base.mark_circle(size=1300, opacity=.18).encode(y=y, color=color)
    orbs = base.mark_circle(size=520, opacity=.95, stroke="#3E4B53", strokeWidth=2).encode(
        y=y, color=color,
        tooltip=[alt.Tooltip("Month:N"), alt.Tooltip("Mood:N"), alt.Tooltip("Score:Q", title="Mood score (0–100)"),
                 alt.Tooltip("Comment:N", title="Why Pip feels this way")])
    score = base.mark_text(fontSize=11, fontWeight=700, color="#26323A").encode(y=y, text=alt.Text("Score:Q", format=".0f"))
    return _style((calm + line + halo + orbs + score).properties(height=230), ink)
