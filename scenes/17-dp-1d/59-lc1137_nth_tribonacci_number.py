"""
1137. N-th Tribonacci Number, seq 59 -- LeetCode 75, Batch 6 (Binary Search / Backtracking / DP 1D).

Render a draft (720p) from the folder containing this file:
    manim -qm 59-lc1137_nth_tribonacci_number.py NthTribonacciVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 59-lc1137_nth_tribonacci_number.py NthTribonacciVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1137_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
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
RED = "#FF6B6B"
SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"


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


def chip(value, color, size=0.62):
    box = RoundedRectangle(corner_radius=0.12, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > size - 0.08:
        lab.scale_to_fit_width(size - 0.08)
    lab.move_to(box.get_center())
    return VGroup(box, lab)



def code_card(lines_spec, width=11.6, height=4.3, size=25):
    card = panel(width, height).move_to([0, -0.25, 0])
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
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=42, weight=BOLD),
                   note_t).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)


class BaseVideo(Scene):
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

    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=54, weight=BOLD)
        if title.width > 10.5:
            title.scale_to_fit_width(10.5)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=31, color=MUTED)
        if hook.width > 12.2:
            hook.scale_to_fit_width(12.2)
        hook.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        return badge, title_row, hook

    def wrap_up(self, end_text, recap_text, row_values, row_colors,
                time_big, time_note, space_big, space_note, caption):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", time_big, time_note, BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", space_big, space_note, ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say(caption)
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.4, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([2.7, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)



def tribonacci(n):
    """Each term is the sum of the previous three. Keep only a rolling
    window of three values instead of the whole table."""
    if n == 0:
        return 0
    a, b, c = 0, 1, 1
    for _ in range(n - 2):
        a, b, c = b, c, a + b + c
    return c


# Our own example: n = 6 -> 0, 1, 1, 2, 4, 7, 13.
SEQ = [0, 1, 1, 2, 4, 7, 13]
CELL_X = [-4.8, -3.2, -1.6, 0.0, 1.6, 3.2, 4.8]
CELL_Y = 0.55


def dp_cell(index, value, color, filled=True):
    box = RoundedRectangle(corner_radius=0.14, width=1.35, height=1.25,
                           stroke_color=color, stroke_width=3,
                           fill_color=color,
                           fill_opacity=0.16 if filled else 0.03)
    lab = txt(str(value) if filled else "?", size=40,
              color=INK if filled else MUTED, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    idx = txt(f"T{index}", size=24, color=MUTED, weight=BOLD, font=MONO)
    idx.move_to([0, -0.95, 0])
    return VGroup(box, lab, idx)


class NthTribonacciVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "1137. N-th Tribonacci Number — solved.",
            "Sum the last three;\nslide the window.",
            [0, 1, 1, 2, 4, 7, 13],
            [BLUE, BLUE, BLUE, ORANGE, ORANGE, ORANGE, GREEN],
            "O(n)", "one addition step per term up to n",
            "O(1)", "only the rolling window a, b, c is kept",
            "Linear time, constant space: three numbers are enough.")

    # -- (1)+(2) title / example -----------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   DP / 1D", "1137.",
            "N-th Tribonacci Number",
            "Like Fibonacci, but every term adds the previous three.")
        self.say("Three seeds are given. Every later term is the sum of "
                 "the three terms before it.")
        seeds = VGroup(*[chip(v, BLUE, 0.95) for v in (0, 1, 1)]
                       ).arrange(RIGHT, buff=0.35)
        seeds.move_to([0, -0.15, 0])
        seed_lab = txt("T0 = 0      T1 = 1      T2 = 1", size=30,
                       color=BLUE, weight=BOLD, font=MONO)
        seed_lab.move_to([0, -1.05, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in seeds],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(seed_lab))
        self.wait(3.6)
        self.mark("02")
        rule = txt("T(n)  =  T(n-1) + T(n-2) + T(n-3)", size=38,
                   color=YELLOW, weight=BOLD, font=MONO)
        rule.move_to([0, -1.95, 0])
        self.play(FadeIn(rule, shift=UP * 0.15), run_time=0.7)
        self.say("Find T of six. The sequence runs zero, one, one, two, "
                 "four, seven — so T of six is thirteen.")
        row = VGroup(*[chip(v, GREEN if i == 6 else MUTED, 0.72)
                       for i, v in enumerate(SEQ)]).arrange(RIGHT, buff=0.18)
        row.move_to([0, -2.75, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=1.1))
        self.wait(4.6)
        self.clear(badge, title_row, hook, seeds, seed_lab, rule, row)

    # -- (3)-(6) DP table, then rolling window ----------------------------
    def main_scene(self):
        head = header("THE IDEA", "Fill a table, left to right")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        state = txt("state:  dp[i] = the i-th term      "
                    "dp[i] = dp[i-1] + dp[i-2] + dp[i-3]",
                    size=29, color=YELLOW, weight=BOLD, font=MONO)
        if state.width > 12.4:
            state.scale_to_fit_width(12.4)
        state.move_to([0, 1.95, 0])
        self.play(FadeIn(state, shift=UP * 0.12), run_time=0.6)
        self.say("Plain recursion recomputes the same terms again and "
                 "again. Instead, store each term once in a table.")
        cells = []
        for i in range(7):
            filled = i < 3
            c = dp_cell(i, SEQ[i], BLUE if filled else PANEL_EDGE, filled)
            c.move_to([CELL_X[i], CELL_Y, 0])
            cells.append(c)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cells],
                              lag_ratio=0.08, run_time=1.0))
        seed_note = txt("seeds given", size=24, color=BLUE, weight=BOLD)
        seed_note.move_to([-3.2, CELL_Y + 0.88, 0])
        self.play(FadeIn(seed_note), run_time=0.5)
        self.wait(5.0)

        def fill(i, caption, wait_after=2.6):
            # Highlight the three sources, show the sum, fill cell i.
            rings = []
            for j in (i - 3, i - 2, i - 1):
                ring = SurroundingRectangle(cells[j][0], color=ORANGE,
                                            buff=0.08, stroke_width=4,
                                            corner_radius=0.16)
                rings.append(ring)
            target = SurroundingRectangle(cells[i][0], color=GREEN,
                                          buff=0.08, stroke_width=4,
                                          corner_radius=0.16)
            arrows = VGroup(*[
                Arrow([CELL_X[j], CELL_Y - 1.45, 0],
                      [CELL_X[i], CELL_Y - 1.45, 0], color=ORANGE,
                      stroke_width=4, buff=0.12,
                      max_tip_length_to_length_ratio=0.16)
                for j in (i - 3, i - 2, i - 1)])
            formula = txt(
                f"T{i} = {SEQ[i-1]} + {SEQ[i-2]} + {SEQ[i-3]} = {SEQ[i]}",
                size=36, color=GREEN, weight=BOLD, font=MONO)
            formula.move_to([0, -1.75, 0])
            self.play(*[Create(r) for r in rings], Create(target),
                      run_time=0.6)
            self.play(FadeIn(arrows), FadeIn(formula, shift=UP * 0.12),
                      run_time=0.6)
            self.say(caption)
            new_cell = dp_cell(i, SEQ[i], GREEN if i == 6 else ORANGE)
            new_cell.move_to([CELL_X[i], CELL_Y, 0])
            self.play(FadeTransform(cells[i], new_cell), run_time=0.6)
            cells[i] = new_cell
            self.wait(wait_after)
            self.play(FadeOut(VGroup(*rings, target, arrows, formula)),
                      run_time=0.5)

        self.mark("04")
        fill(3, "T three adds one, one and zero: two.")
        fill(4, "T four adds two, one and one: four. Each cell is "
                "computed exactly once.", wait_after=3.2)
        self.mark("05")
        fill(5, "T five adds four, two and one: seven.")
        fill(6, "T six adds seven, four and two: thirteen. That is "
                "the answer for n equals six.", wait_after=3.6)

        # Rolling window: only the last three cells ever matter.
        self.mark("06")
        self.say("Notice: each step only reads the last three cells. "
                 "So keep three variables and slide them forward.")
        window = SurroundingRectangle(
            VGroup(cells[4][0], cells[5][0], cells[6][0]), color=YELLOW,
            buff=0.16, stroke_width=4, corner_radius=0.18)
        win_lab = txt("the only values we still need", size=25,
                      color=YELLOW, weight=BOLD)
        win_lab.move_to([3.2, CELL_Y + 0.88, 0])
        self.play(Create(window), FadeIn(win_lab), run_time=0.7)
        self.wait(2.2)
        abc = txt("a, b, c  =  b, c, a + b + c", size=38, color=YELLOW,
                  weight=BOLD, font=MONO)
        abc.move_to([0, -1.85, 0])
        drop = txt("oldest value drops out each step", size=26, color=MUTED)
        drop.move_to([0, -2.5, 0])
        self.play(FadeIn(abc, shift=UP * 0.12), FadeIn(drop), run_time=0.7)
        self.wait(4.2)
        self.clear(head, state, VGroup(*cells), seed_note, window, win_lab,
                   abc, drop)

    # -- (7) edge cases ----------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASES", "Small n never enters the loop")
        self.mark("07")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cases = [("n = 0", "return 0", BLUE), ("n = 1", "return 1", BLUE),
                 ("n = 2", "return 1", BLUE), ("n = 3", "one step → 2", GREEN)]
        cards = []
        for k, (top, bottom, color) in enumerate(cases):
            card = panel(2.75, 2.1)
            inner = VGroup(txt(top, size=34, color=color, weight=BOLD,
                               font=MONO),
                           txt(bottom, size=27, weight=BOLD)).arrange(
                               DOWN, buff=0.3)
            inner.move_to(card.get_center())
            grp = VGroup(card, inner)
            grp.move_to([-4.65 + 3.1 * k, 0.75, 0])
            cards.append(grp)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards],
                              lag_ratio=0.15, run_time=1.0))
        self.say("Edge cases: n of zero, one or two is answered straight "
                 "from the seeds — the loop never runs.")
        note = txt("guard n = 0 first, or the seeds would wrongly return 1",
                   size=28, color=YELLOW, weight=BOLD)
        note.move_to([0, -1.35, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(5.2)
        self.clear(head, VGroup(*cards), note)

    # -- (8)+(9) code --------------------------------------------------------
    def code_scene(self):
        head = header("IN PYTHON", "Three variables, one loop")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        lines = [
            ("def tribonacci(n):", INK, 0),
            ("if n == 0:", BLUE, 1),
            ("return 0", GREEN, 2),
            ("a, b, c = 0, 1, 1", BLUE, 1),
            ("for _ in range(n - 2):", ORANGE, 1),
            ("a, b, c = b, c, a + b + c", ORANGE, 2),
            ("return c", GREEN, 1),
        ]
        card, code = code_card(lines, width=10.6, height=4.15, size=29)
        self.mark("08")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15)
                                for l in code[:4]],
                              lag_ratio=0.2, run_time=1.2))
        self.say("In code: guard n equals zero, then load the three seeds "
                 "into a, b and c.")
        self.wait(5.6)
        self.mark("09")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15)
                                for l in code[4:]],
                              lag_ratio=0.2, run_time=1.2))
        self.say("Each loop turn slides the window: the tuple update uses "
                 "the old values, so nothing is overwritten early.")
        check = txt("n = 6  →  c ends at 13  ✓", size=30, color=GREEN,
                    weight=BOLD, font=MONO)
        check.move_to([0, -2.72, 0])
        self.play(FadeIn(check, shift=UP * 0.12), run_time=0.6)
        self.wait(4.6)
        self.clear(head, card, code, check)
