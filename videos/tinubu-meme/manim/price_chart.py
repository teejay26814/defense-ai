"""Price-rise cutaway for the Tinubu meme, drawn with Manim.

Render (from videos/tinubu-meme):
  /root/.venvs/manim/bin/manim render -r 1080,1920 --fps 30 -o price_chart --media_dir manim/media manim/price_chart.py PriceChart
The price steps follow assets/rise.json, so each jump lands on a tick sound in the video.
"""
import json
from manim import *

RISE = json.load(open("assets/rise.json"))
TIMES, VALS = RISE["times"], RISE["vals"]
WINDOW = (0.35, 1.72)          # the part of the rise this cutaway covers (seconds after the rise starts)

config.frame_height = 16
config.frame_width = 9
config.background_color = "#0f1b3d"

NAVY_LINE = "#2c3e66"
GREEN = "#7bd88f"
RED = "#ff5a5a"
WHITE_ = "#f5f7fb"


def price_at(s):
    k = 0
    while k + 1 < len(TIMES) and s >= TIMES[k + 1]:
        k += 1
    return VALS[k]


class PriceChart(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 2.1, 0.5], y_range=[0, 110000, 25000],
            x_length=6.4, y_length=6.2, tips=False,
            axis_config={"color": WHITE_, "stroke_width": 4, "include_ticks": False},
        ).move_to([0.05, -0.2, 0])
        grid = VGroup(*[
            axes.get_horizontal_line(axes.c2p(2.1, v), color=NAVY_LINE, stroke_width=2, line_func=Line)
            for v in (25000, 50000, 75000, 100000)
        ])
        ylabels = VGroup(*[
            Text(f"{v // 1000}k", font="DejaVu Sans", weight=BOLD, color="#8f9bbd").scale(0.42).next_to(axes.c2p(0, v), LEFT, buff=0.18)
            for v in (25000, 50000, 75000, 100000)
        ])
        head = Text("RICE 50KG", font="DejaVu Sans", weight=BOLD, color=WHITE_).scale(0.62).next_to(axes.c2p(0, 110000), UP, buff=0.3).align_to(axes, LEFT)

        # his budget: flat, green, dashed
        budget = DashedLine(axes.c2p(0, 28000), axes.c2p(2.1, 28000), color=GREEN, stroke_width=7, dash_length=0.22)
        blabel = Text("your budget: N28,000", font="DejaVu Sans", weight=BOLD, color=GREEN).scale(0.42).next_to(axes.c2p(2.1, 28000), DOWN, buff=0.18).align_to(axes, RIGHT)

        self.add(grid, axes, ylabels, head, budget, blabel)

        clock = ValueTracker(WINDOW[0])

        def price_path():
            s = clock.get_value()
            pts = [axes.c2p(0, VALS[0])]
            for i in range(1, len(TIMES)):
                if TIMES[i] > s:
                    break
                pts.append(axes.c2p(TIMES[i], VALS[i - 1]))      # flat until the tick...
                pts.append(axes.c2p(TIMES[i], VALS[i]))          # ...then the jump
            pts.append(axes.c2p(s, price_at(s)))
            line = VMobject(color=RED, stroke_width=10)
            line.set_points_as_corners(pts)
            return line

        line = always_redraw(price_path)
        dot = always_redraw(lambda: Dot(axes.c2p(clock.get_value(), price_at(clock.get_value())), radius=0.14, color=RED))
        label = always_redraw(lambda: Text("N" + f"{price_at(clock.get_value()):,}", font="DejaVu Sans", weight=BOLD, color=RED)
                              .scale(0.7).next_to(dot, UL, buff=0.12))
        self.add(line, dot, label)

        span = WINDOW[1] - WINDOW[0]
        self.play(clock.animate.set_value(WINDOW[1] - 0.12), run_time=span - 0.12, rate_func=linear)
        # the last jump breaks out of the top of the chart
        shoot = Arrow(axes.c2p(WINDOW[1] - 0.12, price_at(WINDOW[1] - 0.12)), axes.c2p(WINDOW[1] + 0.05, 160000),
                      color=RED, stroke_width=12, buff=0, max_tip_length_to_length_ratio=0.12)
        self.play(GrowArrow(shoot), run_time=0.12, rate_func=rush_into)
