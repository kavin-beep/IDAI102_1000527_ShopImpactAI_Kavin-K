"""Generate ShopImpact's reward art with Python turtle: a leaf, a footprint and a badge.

Default SVG export uses turtle.TNavigator for genuine forward/turn/circle geometry
without creating a Tk window. --preview runs the same commands on turtle.Turtle.
The app displays the committed SVGs and replays each pen stroke in order, so the
browser shows the Turtle drawing itself; the cloud server does not need Tk.
"""
import argparse
from pathlib import Path
import turtle


class SvgTurtle(turtle.TNavigator):
    """Small SVG pen adapter around the standard-library navigation engine."""

    def __init__(self):
        """Start a Turtle navigator that stores strokes for later SVG export."""
        super().__init__()
        self.drawing = True
        self.paths = []
        self.current = []
        self.colour = "#5EF2B0"
        self.width = 3

    def _goto(self, end):
        """Record drawn coordinates before delegating movement to Turtle navigation."""
        if self.drawing:
            if not self.current:
                self.current.append(tuple(self._position))
            self.current.append(tuple(end))
        super()._goto(end)

    def flush(self):
        """Save the current stroke with its color and width, if it has points."""
        if self.current:
            self.paths.append((self.current, self.colour, self.width))
            self.current = []

    def penup(self):
        """Finish the current stroke and stop recording movement."""
        self.flush()
        self.drawing = False

    def pendown(self):
        """Start recording subsequent Turtle movement as a visible stroke."""
        self.drawing = True

    def pencolor(self, colour):
        """Start a new stroke using the requested color."""
        self.flush()
        self.colour = colour

    def pensize(self, width):
        """Start a new stroke using the requested line width."""
        self.flush()
        self.width = width

    def svg(self, title, pad=22):
        """Serialize saved strokes as accessible SVG markup sized to the drawing."""
        self.flush()
        xs = [x for points, _, _ in self.paths for x, _ in points]
        ys = [-y for points, _, _ in self.paths for _, y in points]
        left, top = min(xs) - pad, min(ys) - pad
        width, height = max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left:.0f} {top:.0f} {width:.0f} {height:.0f}" role="img" aria-label="{title}">',
                 f'<title>{title}</title>']
        for points, colour, width_ in self.paths:
            coordinates = " ".join(f"{x:.2f},{-y:.2f}" for x, y in points)
            parts.append(f'<polyline points="{coordinates}" fill="none" stroke="{colour}" stroke-width="{width_}" stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append('</svg>')
        return chr(10).join(parts)


def draw_leaf(pen):
    """A leaf: two curved sides from repeated forward steps and left turns, then veins."""
    pen.pencolor("#5EF2B0")
    pen.pensize(5)
    pen.penup()
    pen.goto(-70, -40)
    pen.setheading(0)
    pen.pendown()
    for _ in range(2):
        for _ in range(60):
            pen.forward(3)
            pen.left(1.5)
        pen.left(90)
    pen.pencolor("#9BE38B")
    pen.penup()
    pen.goto(-85, -55)
    pen.setheading(45)
    pen.pendown()
    pen.forward(180)
    pen.pensize(3)
    for offset in [25, 50, 75, 100]:
        for direction in [-1, 1]:
            pen.penup()
            pen.goto(-70 + offset * 0.7071, -40 + offset * 0.7071)
            pen.setheading(45 + direction * 45)
            pen.pendown()
            pen.forward(22)


def draw_footprint(pen):
    """A light footprint: an egg-shaped sole traced point by point, five toes and a sprout."""
    import math
    pen.pencolor("#6FA8FF")
    pen.pensize(5)
    pen.penup()
    for step in range(0, 361, 6):        # sole: an ellipse that is wider at the ball of the foot
        t = math.radians(step)
        x = 40 * math.cos(t) * (0.82 + 0.18 * math.sin(t))
        y = 66 * math.sin(t)
        pen.goto(x, y)
        pen.pendown()
    pen.pencolor("#5EF2B0")
    pen.pensize(4)
    for angle, radius in [(124, 14), (100, 11), (80, 9.5), (62, 8.5), (45, 7.5)]:
        t = math.radians(angle)
        x, y = 54 * math.cos(t), 90 * math.sin(t)
        pen.penup()
        pen.goto(x, y - radius)
        pen.setheading(0)
        pen.pendown()
        pen.circle(radius)
    pen.pencolor("#9BE38B")              # a small sprout growing inside the footprint
    pen.pensize(3)
    pen.penup()
    pen.goto(0, -42)
    pen.setheading(90)
    pen.pendown()
    pen.forward(58)
    for heading, bend in ((150, -1), (30, 1)):
        pen.penup()
        pen.goto(0, -2)
        pen.setheading(heading)
        pen.pendown()
        pen.circle(bend * 16, 120)
        pen.left(bend * 60)
        pen.circle(bend * 16, 120)


def draw_badge(pen):
    """An eco rosette: a scalloped ring, a five-point star and two ribbon tails."""
    import math
    pen.pencolor("#F5C76B")
    pen.pensize(4)
    ring, bumps = 62, 18
    chord = 2 * ring * math.sin(math.pi / bumps)
    pen.penup()
    pen.goto(ring, 0)
    pen.pendown()
    for index in range(bumps):     # scalloped edge: a half-circle bulging outward on every chord
        angle = index * 360 / bumps
        pen.setheading(angle + 180 / bumps)   # start pointing outward; the arc ends on the next ring point
        pen.circle(chord / 2, 180)
        pen.goto(ring * math.cos(math.radians(angle + 360 / bumps)), ring * math.sin(math.radians(angle + 360 / bumps)))
    pen.pencolor("#5EF2B0")
    pen.penup()
    pen.goto(0, -50)
    pen.setheading(0)
    pen.pendown()
    pen.circle(50)
    pen.pencolor("#E9DCC0")
    pen.pensize(5)
    pen.penup()
    pen.goto(-34, 10)
    pen.setheading(0)
    pen.pendown()
    for _ in range(5):           # star: forward and 144-degree turns
        pen.forward(68)
        pen.right(144)
    pen.pencolor("#6FA8FF")
    pen.pensize(5)
    for side in (-1, 1):
        pen.penup()
        pen.goto(side * 22, -66)
        pen.setheading(-90 + side * 18)
        pen.pendown()
        pen.forward(58)
        pen.setheading(90 + side * 40)
        pen.forward(22)
        pen.setheading(-90 - side * 40)
        pen.forward(22)


DRAWINGS = {
    "leaf": (draw_leaf, "Turtle leaf reward for a reuse, repair or reusable shopping choice"),
    "footprint": (draw_footprint, "Turtle footprint for a month within the estimated CO2e goal"),
    "badge": (draw_badge, "Turtle rosette for an earned ShopImpact badge"),
}


def main():
    """Generate every reward SVG and optionally preview them with Tk Turtle."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true", help="Draw using desktop turtle.Turtle (requires Tk)")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parents[1] / "assets/turtle"
    folder.mkdir(parents=True, exist_ok=True)
    for name, (recipe, title) in DRAWINGS.items():
        pen = SvgTurtle()
        recipe(pen)
        target = folder / f"{name}.svg"
        target.write_text(pen.svg(title), encoding="utf-8")
        print(f"Generated {target}")
    if args.preview:
        screen = turtle.Screen()
        screen.title("ShopImpact Turtle rewards")
        screen.bgcolor("#0B1512")
        artist = turtle.Turtle()
        artist.speed(6)
        for recipe, _ in DRAWINGS.values():
            artist.clear()
            recipe(artist)
        artist.hideturtle()
        screen.mainloop()


if __name__ == "__main__":
    main()
