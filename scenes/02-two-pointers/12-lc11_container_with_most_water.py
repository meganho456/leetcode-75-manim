"""
11. Container With Most Water -- LeetCode 75, Batch 2 (Two Pointers), seq 12.

Render a draft (720p) from the folder containing this file:
    manim -qm 12-lc11_container_with_most_water.py ContainerWithMostWaterVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 12-lc11_container_with_most_water.py ContainerWithMostWaterVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration segments listed in
lc11_narration_script.md onto this render.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, Triangle, VGroup, Write,
)

BG = "#0B1020"
PANEL = "#151D33"
PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"
MUTED = "#9AA7C7"
BLUE = "#4DA3FF"
ORANGE = "#FF9F43"
GREEN = "#3DDC84"
YELLOW = "#FFD166"
SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.92
STEP = 1.12


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def panel(width, height):
    return RoundedRectangle(corner_radius=0.18, width=width, height=height,
                            stroke_color=PANEL_EDGE, stroke_width=2,
                            fill_color=PANEL, fill_opacity=0.92)


def caption_bar(text):
    bar = RoundedRectangle(corner_radius=0.16, width=12.4, height=0.66,
                           stroke_color=PANEL_EDGE, stroke_width=1.5,
                           fill_color="#0E1528", fill_opacity=0.95)
    bar.move_to([0, -3.42, 0])
    t = txt(text, size=27)
    if t.width > 11.9:
        t.scale_to_fit_width(11.9)
    t.move_to(bar.get_center())
    return VGroup(bar, t)


def header(kicker, title):
    k = txt(kicker, size=22, color=YELLOW, weight=BOLD)
    k.to_edge(LEFT, buff=0.65).shift(UP * 3.32)
    t = txt(title, size=40, weight=BOLD)
    t.next_to(k, DOWN, buff=0.12, aligned_edge=LEFT)
    rule = Line(LEFT * 6.45, RIGHT * 6.45, color=PANEL_EDGE, stroke_width=2)
    rule.next_to(t, DOWN, buff=0.22)
    return VGroup(k, t, rule)


def chip(value, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=40, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def slot(size=CHIP):
    return RoundedRectangle(corner_radius=0.13, width=size, height=size,
                            stroke_color=PANEL_EDGE, stroke_width=2.5,
                            fill_color=PANEL, fill_opacity=0.55)


def pointer(label, color, flip=False):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    if flip:
        tri.rotate(3.14159)
    lab = txt(label, size=25, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


def ring(obj, color):
    return SurroundingRectangle(obj, color=color, buff=0.07, stroke_width=5,
                                corner_radius=0.16)


def code_card(lines_spec, width=11.6, height=3.9, size=24):
    card = panel(width, height).move_to([0, -0.2, 0])
    lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.45
    step = (height - 0.8) / max(len(lines_spec) - 1, 1)
    for k, (s, color, indent) in enumerate(lines_spec):
        line = txt(s, size=size, color=color, font=MONO)
        if line.width > width - 1.0:
            line.scale_to_fit_width(width - 1.0)
        line.move_to([0, top_y - k * step, 0])
        line.shift(RIGHT * (-(width / 2 - 0.45) + indent * 0.45
                            + line.width / 2))
        lines.add(line)
    return card, lines


def cost_card(title, big, note, color):
    card = panel(5.55, 2.25)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD),
                   txt(note, size=23, color=MUTED)).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)


BASE_Y = -1.35
SCALE = 0.30
BAR_STEP = 1.25


def bar(x, h, color=BLUE):
    rect = RoundedRectangle(corner_radius=0.04, width=0.55,
                            height=h * SCALE, stroke_color=color,
                            stroke_width=3, fill_color=color,
                            fill_opacity=0.45)
    rect.move_to([x, BASE_Y + h * SCALE / 2, 0])
    return rect


def water(x_left, x_right, h):
    rect = RoundedRectangle(corner_radius=0.03,
                            width=max(x_right - x_left, 0.05),
                            height=h * SCALE, stroke_color=BLUE,
                            stroke_width=2, fill_color=BLUE,
                            fill_opacity=0.30)
    rect.move_to([(x_left + x_right) / 2, BASE_Y + h * SCALE / 2, 0])
    return rect


class ContainerWithMostWaterVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

    def mark(self, label):
        if os.environ.get("LC_MARK"):
            print(f"MARK {label} {self.time:.2f}", flush=True)

    def say(self, text, run_time=0.45):
        new = caption_bar(text)
        if self.caption is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self.caption, new), run_time=run_time)
        self.caption = new

    def clear(self, *groups, run_time=0.6):
        anims = [FadeOut(g, shift=UP * 0.2) for g in groups if g is not None]
        if self.caption is not None:
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        self.mark("01")
        badge = txt("LEETCODE 75   •   MEDIUM   •   TWO POINTERS",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("11.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Container With Most Water", size=50, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Two walls and the water between them. Hold as much as "
                   "you can.", size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.5).move_to([0, -0.2, 0])
        heights = [3, 1, 6, 2, 8, 4, 7]
        mini = VGroup()
        for k, h in enumerate(heights):
            x = -4.9 + k * 0.8
            r = RoundedRectangle(corner_radius=0.03, width=0.42,
                                 height=h * 0.16, stroke_color=BLUE,
                                 stroke_width=2.5, fill_color=BLUE,
                                 fill_opacity=0.45)
            r.move_to([x, -0.85 + h * 0.08, 0])
            lab = txt(str(h), size=20, color=MUTED, font=MONO)
            lab.move_to([x, -1.12, 0])
            mini.add(r, lab)
        fill = RoundedRectangle(corner_radius=0.03, width=4 * 0.8,
                                height=6 * 0.16, stroke_color=GREEN,
                                stroke_width=2, fill_color=GREEN,
                                fill_opacity=0.28)
        fill.move_to([-4.9 + 4 * 0.8, -0.85 + 3 * 0.16, 0])
        answer = VGroup(
            txt("height = [3, 1, 6, 2, 8, 4, 7]", size=26, color=BLUE,
                font=MONO),
            txt("best pair: 6 and 7", size=26, color=INK, font=MONO),
            txt("return 24", size=30, color=GREEN, weight=BOLD, font=MONO),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        answer.move_to([3.55, 0.0, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Pick two vertical lines to hold the most water between them.")
        self.wait(2.6)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(FadeIn(fill), LaggedStart(
            *[FadeIn(m, shift=UP * 0.1) for m in mini],
            lag_ratio=0.07, run_time=0.9), FadeIn(answer))
        self.say("Here the six and the seven hold twenty-four units of water.")
        self.wait(2.8)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Water height is capped by the shorter of the two lines.",
                size=29),
            txt("Area = distance between them × that shorter height.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.3, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Width times the shorter height. Find the pair that maxes it.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, mini, fill, answer, problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Start widest, move the shorter wall")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        heights = [3, 1, 6, 2, 8, 4, 7]
        xs = [-(len(heights) - 1) * BAR_STEP / 2 + k * BAR_STEP
              for k in range(len(heights))]
        bars, labels, idx = [], VGroup(), VGroup()
        for k, h in enumerate(heights):
            bars.append(bar(xs[k], h))
            lab = txt(str(h), size=27, weight=BOLD, font=MONO)
            lab.move_to([xs[k], BASE_Y + h * SCALE + 0.28, 0])
            labels.add(lab)
            t = txt(str(k), size=20, color=MUTED, font=MONO)
            t.move_to([xs[k], BASE_Y - 0.32, 0])
            idx.add(t)
        ground = Line([xs[0] - 0.7, BASE_Y, 0], [xs[-1] + 0.7, BASE_Y, 0],
                      color=PANEL_EDGE, stroke_width=3)
        self.play(Create(ground),
                  LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(labels), FadeIn(idx))
        self.say("Trying every pair is too slow. Start with the widest pair.")
        self.wait(2.6)

        left_ptr = pointer("left", GREEN)
        left_ptr.move_to([xs[0] + 0.25, BASE_Y - 0.78, 0])
        right_ptr = pointer("right", YELLOW)
        right_ptr.move_to([xs[6] + 0.35, BASE_Y - 0.78, 0])
        self.play(FadeIn(left_ptr, shift=UP * 0.15),
                  FadeIn(right_ptr, shift=UP * 0.15), run_time=0.6)
        self.say("left and right start at the two ends: maximum width.")
        self.wait(2.4)

        self.state = {"water": None, "eq": None, "best": 0}

        def evaluate(l, r, caption, note):
            w = r - l
            h = min(heights[l], heights[r])
            area = w * h
            self.state["best"] = max(self.state["best"], area)
            new_water = water(xs[l], xs[r], h)
            eq = txt(f"width {w}  ×  shorter {h}  =  {area}"
                     f"      best = {self.state['best']}",
                     size=31, color=GREEN if area == self.state["best"]
                     else INK, weight=BOLD, font=MONO)
            eq.move_to([0, 1.92, 0])
            self.say(caption)
            anims = []
            if self.state["water"] is None:
                anims.append(FadeIn(new_water))
            else:
                anims.append(FadeTransform(self.state["water"], new_water))
            if self.state["eq"] is None:
                anims.append(FadeIn(eq, shift=DOWN * 0.12))
            else:
                anims.append(FadeTransform(self.state["eq"], eq))
            # highlight the two walls
            anims.append(bars[l].animate.set_stroke(ORANGE, width=5))
            anims.append(bars[r].animate.set_stroke(ORANGE, width=5))
            self.play(*anims, run_time=0.85)
            self.state["water"] = new_water
            self.state["eq"] = eq
            self.wait(1.5)
            self.say(note)
            self.wait(1.9)
            self.play(bars[l].animate.set_stroke(BLUE, width=3),
                      bars[r].animate.set_stroke(BLUE, width=3),
                      run_time=0.35)

        def move_left(l):
            self.play(left_ptr.animate.move_to(
                [xs[l] + 0.25, BASE_Y - 0.78, 0]),
                bars[l - 1].animate.set_opacity(0.35), run_time=0.55)

        def move_right(r):
            self.play(right_ptr.animate.move_to(
                [xs[r] + 0.35, BASE_Y - 0.78, 0]),
                bars[r + 1].animate.set_opacity(0.35), run_time=0.55)

        self.mark("04")
        evaluate(0, 6, "Width six, shorter height three: area eighteen.",
                 "The three is the bottleneck, so left moves inward.")
        move_left(1)
        evaluate(1, 6, "Now width five, but the wall is only one tall.",
                 "Area five. The one can never help — move left again.")
        move_left(2)
        self.mark("05")
        evaluate(2, 6, "Six against seven: width four times six is "
                       "twenty-four.",
                 "New best, twenty-four. Six is shorter, so left moves.")
        move_left(3)
        evaluate(3, 6, "Width three, height two: only six.",
                 "Discard the two and keep walking left inward.")
        move_left(4)
        self.mark("06")
        evaluate(4, 6, "Eight against seven: width two, shorter seven, "
                       "fourteen.",
                 "Now right is shorter, so right moves inward instead.")
        move_right(5)
        evaluate(4, 5, "Last pair: width one, shorter four, area four.",
                 "Pointers meet next. Best stays twenty-four.")
        self.play(FadeOut(left_ptr), FadeOut(right_ptr), run_time=0.45)
        proof = txt("Moving the taller wall only shrinks the width —\n"
                    "the shorter wall still caps the height.",
                    size=27, color=YELLOW, weight=BOLD)
        proof.move_to([0, -2.45, 0])
        self.play(FadeIn(proof, shift=UP * 0.12), run_time=0.55)
        self.say("That is why moving the shorter wall is always the safe move.")
        self.wait(3.0)
        self.clear(head, VGroup(*bars), labels, idx, ground,
                   self.state["water"], self.state["eq"], proof)

    # -- (4) edge case ------------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASE", "Only two lines")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        heights = [4, 3]
        xs = [-1.4, 1.4]
        bars = [bar(xs[k], h) for k, h in enumerate(heights)]
        labels = VGroup()
        for k, h in enumerate(heights):
            lab = txt(str(h), size=30, weight=BOLD, font=MONO)
            lab.move_to([xs[k], BASE_Y + h * SCALE + 0.3, 0])
            labels.add(lab)
        ground = Line([xs[0] - 0.8, BASE_Y, 0], [xs[1] + 0.8, BASE_Y, 0],
                      color=PANEL_EDGE, stroke_width=3)
        fill = water(xs[0], xs[1], 3)
        eq = txt("width 1  ×  shorter 3  =  3", size=34, color=GREEN,
                 weight=BOLD, font=MONO)
        eq.move_to([0, 1.7, 0])
        self.play(Create(ground), FadeIn(fill),
                  LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars],
                              lag_ratio=0.2, run_time=0.8),
                  FadeIn(labels), FadeIn(eq))
        self.say("With just two lines there is one pair: width one, height "
                 "three.")
        self.wait(2.8)
        note = txt("Area three, pointers meet, loop ends. No special case "
                   "needed.", size=28, color=YELLOW, weight=BOLD)
        note.move_to([0, -2.25, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.55)
        self.say("The same loop handles it — no special case required.")
        self.wait(2.8)
        self.clear(head, VGroup(*bars), labels, ground, fill, eq, note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Move the shorter wall")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def maxArea(height):", YELLOW, 0),
            ("left, right = 0, len(height) - 1", INK, 1),
            ("best = 0", GREEN, 1),
            ("while left < right:", INK, 1),
            ("area = (right - left) * min(height[left], height[right])",
             BLUE, 2),
            ("best = max(best, area)", GREEN, 2),
            ("if height[left] < height[right]:", ORANGE, 2),
            ("left += 1", ORANGE, 3),
            ("else:", ORANGE, 2),
            ("right -= 1", ORANGE, 3),
            ("return best", GREEN, 1),
        ], height=4.25, size=23)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Start at both ends, best at zero, and walk inward.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.8)

        area_box = SurroundingRectangle(VGroup(lines[4], lines[5]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(area_box), run_time=0.55)
        self.say("Each step scores the current pair and keeps the best.")
        self.wait(3.0)
        self.mark("09")
        move_box = SurroundingRectangle(
            VGroup(lines[6], lines[7], lines[8], lines[9]),
            color=ORANGE, buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(area_box, move_box), run_time=0.55)
        self.say("Then move whichever wall is shorter; ties can go either way.")
        self.wait(3.0)
        self.play(FadeOut(move_box), run_time=0.4)
        self.say("When the pointers meet, every discarded wall was hopeless.")
        self.wait(2.8)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each pointer moves at most n steps", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "two indices and the best area", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, constant space — versus every pair, n squared.")
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)

        row = VGroup(*[chip(v, GREEN, 0.55) for v in [6, 7]]).arrange(
            RIGHT, buff=0.12)
        row.move_to([-3.8, -1.35, 0])
        recap = txt("Start widest; always move\nthe shorter wall inward.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([2.4, -1.35, 0])
        best = txt("best = 24", size=28, color=YELLOW, weight=BOLD,
                   font=MONO)
        best.move_to([-3.8, -2.15, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.15, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15), FadeIn(best))
        self.say("Start widest; always move the shorter wall inward.")
        self.wait(2.6)
        end = txt("11. Container With Most Water — solved.", size=30,
                  color=MUTED)
        end.move_to([0, -2.55, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, best, end,
                   run_time=0.9)
        self.wait(0.4)
