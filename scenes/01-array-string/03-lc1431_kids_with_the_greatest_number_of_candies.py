"""
1431. Kids With the Greatest Number of Candies -- LeetCode 75, Batch 1.

Render a draft (720p) from the folder containing this file:
    manim -qm 03-lc1431_kids_with_the_greatest_number_of_candies.py KidsWithGreatestCandiesVideo

Render the final at 1080p30:
    manim -qh --frame_rate 30 03-lc1431_kids_with_the_greatest_number_of_candies.py KidsWithGreatestCandiesVideo

Self-contained: no LaTeX, Text only. English captions on every beat, so the
silent render still teaches; placeholder narration is muxed on afterwards
(see lc1431_narration_script.md).
"""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, DashedLine, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, Rectangle, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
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
RED = "#FF6B6B"

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"

CANDIES = [2, 3, 5, 1, 3]
EXTRA = 3
MOST = 5
UNIT = 0.34            # scene units per candy
BASE_Y = -1.85         # bar baseline
KID_X = [-4.4, -2.2, 0.0, 2.2, 4.4]


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=0.78):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    letter = txt(char, size=int(size * 48), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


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


def bool_chip(value, width=1.25):
    color = GREEN if value else RED
    box = RoundedRectangle(corner_radius=0.14, width=width, height=0.62,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.18)
    t = txt("True" if value else "False", size=27, color=color, weight=BOLD,
            font=MONO)
    t.move_to(box.get_center())
    return VGroup(box, t)


class KidsWithGreatestCandiesVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.bars_scene()
        self.code_scene()
        self.complexity_scene()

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

    # -- title / hook / problem in our own words -------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   ARRAYS", size=23,
                    color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("1431.", size=38, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Kids With the Greatest Number of Candies", size=44, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.scale_to_fit_width(12.6)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Give one kid a bonus. Can they catch the current leader?",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.6, 2.2).move_to([0, -0.05, 0])
        counts = VGroup(*[chip(str(c), BLUE, 0.66) for c in CANDIES]).arrange(RIGHT, buff=0.12)
        bonus = chip("+3", ORANGE, 0.78)
        arrow = Arrow(LEFT * 0.32, RIGHT * 0.32, color=YELLOW, buff=0, stroke_width=6)
        res = VGroup(*[bool_chip(v, 1.05) for v in [True, True, True, False, True]]
                     ).arrange(RIGHT, buff=0.1)
        example = VGroup(counts, bonus, arrow, res).arrange(RIGHT, buff=0.32)
        if example.width > 11.0:
            example.scale_to_fit_width(11.0)
        example.move_to(card.get_center() + UP * 0.3)
        labels = VGroup(
            txt("candies = [2,3,5,1,3]", size=23, color=BLUE, font=MONO),
            txt("extraCandies = 3", size=23, color=ORANGE, font=MONO),
            txt("return [T,T,T,F,T]", size=23, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=0.55)
        labels.scale_to_fit_width(10.6)
        labels.move_to(card.get_center() + DOWN * 0.65)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Each kid is tested with the same bonus candies.")
        self.wait(4.0)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in counts],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(bonus, shift=UP * 0.15), FadeIn(arrow))
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(labels, shift=UP * 0.1))
        self.say("Five kids, three extra candies — who reaches the top?")
        self.wait(4.2)
        problem = VGroup(
            txt("The task", size=30, color=YELLOW, weight=BOLD),
            txt("For each kid, say True if their candies plus the bonus", size=28),
            txt("reach the greatest count anyone has right now.", size=28),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.2, -2.05, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("That is the whole problem. Watch the bars.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- bars: find max, grow each kid, boolean chips, equality ----------
    def bars_scene(self):
        head = header("THE IDEA", "Beat or match the current maximum")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        baseline = Line(LEFT * 5.9, RIGHT * 5.9, color=PANEL_EDGE, stroke_width=3)
        baseline.move_to([0, BASE_Y, 0])
        bars, labels, kid_labels = VGroup(), VGroup(), VGroup()
        for k, c in enumerate(CANDIES):
            h = c * UNIT
            bar = Rectangle(width=1.05, height=h, stroke_color=BLUE, stroke_width=3,
                            fill_color=BLUE, fill_opacity=0.35)
            bar.move_to([KID_X[k], BASE_Y + h / 2, 0])
            bars.add(bar)
            lab = txt(str(c), size=30, color=BLUE, weight=BOLD, font=MONO)
            lab.move_to([KID_X[k], BASE_Y + h + 0.28, 0])
            labels.add(lab)
            kl = txt(f"kid {k + 1}", size=24, color=MUTED)
            kl.move_to([KID_X[k], BASE_Y - 0.32, 0])
            kid_labels.add(kl)
        self.play(FadeIn(baseline),
                  LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars],
                              lag_ratio=0.12, run_time=1.0),
                  FadeIn(labels), FadeIn(kid_labels))
        self.say("Counts: 2, 3, 5, 1, 3. First, find the target.")
        self.wait(3.4)

        max_y = BASE_Y + MOST * UNIT
        max_line = DashedLine(LEFT * 5.9, RIGHT * 5.9, color=YELLOW, stroke_width=4)
        max_line.move_to([0, max_y, 0])
        max_lab = txt("max = 5", size=28, color=YELLOW, weight=BOLD, font=MONO)
        max_lab.move_to([-5.85, max_y + 0.42, 0])
        ring = SurroundingRectangle(bars[2], color=YELLOW, buff=0.09,
                                    stroke_width=4, corner_radius=0.1)
        self.play(Create(ring), run_time=0.5)
        self.play(Create(max_line), FadeIn(max_lab, shift=LEFT * 0.12), run_time=0.8)
        self.say("Kid 3 leads with 5. That dashed line is the target.")
        self.wait(4.0)
        self.play(FadeOut(ring), run_time=0.4)

        self.say("Now add +3 to each kid and compare with the line.")
        self.wait(2.2)

        results = VGroup()
        result_slots_y = -2.72
        extras, total_labels, landed = VGroup(), VGroup(), VGroup()
        captions = [
            "Kid 1: 2 + 3 = 5 — exactly on the line. True.",
            "Kid 2: 3 + 3 = 6 — above the line. True.",
            "Kid 3: 5 + 3 = 8 — already leading. True.",
            "Kid 4: 1 + 3 = 4 — still below. False.",
            "Kid 5: 3 + 3 = 6 — above the line. True.",
        ]
        for k, c in enumerate(CANDIES):
            total = c + EXTRA
            ok = total >= MOST
            self.say(captions[k])
            ext_h = EXTRA * UNIT
            ext = Rectangle(width=1.05, height=0.02, stroke_color=ORANGE,
                            stroke_width=3, fill_color=ORANGE, fill_opacity=0.55)
            ext.move_to([KID_X[k], BASE_Y + c * UNIT + 0.01, 0])
            self.add(ext)
            grown = Rectangle(width=1.05, height=ext_h, stroke_color=ORANGE,
                              stroke_width=3, fill_color=ORANGE, fill_opacity=0.55)
            grown.move_to([KID_X[k], BASE_Y + c * UNIT + ext_h / 2, 0])
            plus_lab = txt("+3", size=25, color=ORANGE, weight=BOLD, font=MONO)
            plus_lab.move_to([KID_X[k] + 0.85, BASE_Y + c * UNIT + ext_h / 2, 0])
            self.play(FadeTransform(ext, grown), FadeIn(plus_lab, shift=LEFT * 0.1),
                      run_time=0.85)
            extras.add(grown)
            tot = txt(str(total), size=30, color=GREEN if ok else RED,
                      weight=BOLD, font=MONO)
            tot.move_to([KID_X[k], BASE_Y + total * UNIT + 0.3, 0])
            self.play(FadeIn(tot, shift=UP * 0.12), FadeOut(labels[k]),
                      run_time=0.45)
            total_labels.add(tot)
            # boolean chip flies from the bar top down to the result row
            bc = bool_chip(ok)
            bc.move_to([KID_X[k], BASE_Y + total * UNIT + 0.85, 0])
            self.add(bc)
            self.play(bc.animate.move_to([KID_X[k], result_slots_y, 0]),
                      FadeOut(plus_lab), run_time=0.75)
            landed.add(bc)
            self.wait(1.65 if k < 2 else 2.0)

        res_lab = txt("result =", size=26, color=GREEN, weight=BOLD, font=MONO)
        res_lab.move_to([-6.05, result_slots_y, 0])
        self.play(FadeIn(res_lab, shift=RIGHT * 0.12), run_time=0.5)
        self.say("Result: True, True, True, False, True.")
        self.wait(2.6)

        # equality edge case: spotlight kid 1 touching the line
        ring1 = SurroundingRectangle(VGroup(bars[0], extras[0]), color=YELLOW,
                                     buff=0.1, stroke_width=4.5, corner_radius=0.1)
        eq = txt("2 + 3 = 5  ≥  max  →  True", size=31, color=YELLOW,
                 weight=BOLD, font=MONO)
        eq.move_to([-2.6, 1.95, 0])
        self.play(Create(ring1), FadeIn(eq, shift=DOWN * 0.12), run_time=0.7)
        self.say("Edge case: exactly reaching the max still counts — use ≥.")
        self.wait(4.4)
        self.play(FadeOut(ring1), FadeOut(eq), run_time=0.4)
        self.wait(0.8)
        self.clear(head, baseline, bars, labels, kid_labels, max_line, max_lab,
                   extras, total_labels, landed, res_lab)

    # -- code --------------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Three lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 3.0).move_to([0, 0.25, 0])
        lines_spec = [
            ("def kidsWithCandies(candies, extraCandies):", YELLOW, 0),
            ("most = max(candies)", INK, 1),
            ("return [c + extraCandies >= most for c in candies]", GREEN, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 0.85
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.62, 0])
            line.shift(RIGHT * (-5.6 + indent * 0.55 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Compute the maximum once, before testing anyone.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.25, run_time=1.8))
        self.wait(0.8)
        ring = SurroundingRectangle(lines[1], color=YELLOW, buff=0.12,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring), run_time=0.55)
        self.say("One max() call — not a fresh search for every kid.")
        self.wait(1.5)
        ring2 = SurroundingRectangle(lines[2], color=GREEN, buff=0.12,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, ring2), run_time=0.55)
        self.say("Then one list comprehension: add the bonus, compare with ≥.")
        self.wait(1.7)
        self.play(FadeOut(ring2), run_time=0.4)
        self.wait(1.2)
        self.clear(head, card, lines)

    # -- complexity + recap ------------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=22, color=MUTED)).arrange(DOWN, buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n)", "one max pass + one test pass", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "the result list (O(1) besides it)", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("n kids, each visited a constant number of times.")
        self.wait(2.2)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(2.2)
        pattern = VGroup(*[bool_chip(v, 1.0) for v in [True, True, True, False, True]]
                         ).arrange(RIGHT, buff=0.1)
        recap = txt("Beat or match the current max after the bonus.",
                    size=28, color=GREEN, weight=BOLD)
        recap.next_to(pattern, DOWN, buff=0.35)
        VGroup(pattern, recap).move_to([0, -1.45, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(recap, shift=UP * 0.12))
        self.say("Beat or match the current max after the bonus.")
        self.wait(3.2)
        end = txt("1431. Kids With the Greatest Number of Candies — solved.",
                  size=28, color=MUTED)
        end.move_to([0, -2.6, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)
