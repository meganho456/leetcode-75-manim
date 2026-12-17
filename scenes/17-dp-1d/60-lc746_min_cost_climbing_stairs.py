"""
746. Min Cost Climbing Stairs, seq 60 -- LeetCode 75, Batch 6 (Binary Search / Backtracking / DP 1D).

Render a draft (720p) from the folder containing this file:
    manim -qm 60-lc746_min_cost_climbing_stairs.py MinCostClimbingStairsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 60-lc746_min_cost_climbing_stairs.py MinCostClimbingStairsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc746_narration_script.md onto this render. That voice is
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



def min_cost_climbing_stairs(cost):
    """dp[i] = cheapest total to stand on step i (its cost paid).
    Only the last two dp values matter, so keep them as prev2, prev1."""
    prev2, prev1 = cost[0], cost[1]  # may start on step 0 or step 1
    for i in range(2, len(cost)):
        cur = cost[i] + min(prev2, prev1)
        prev2, prev1 = prev1, cur
    return min(prev2, prev1)  # top is one jump past either last step


# Our own example: costs [3, 2, 4, 1], cheapest route 1 -> 3 -> top = 3.
COST = [3, 2, 4, 1]
DP = [3, 2, 6, 3]
STEP_X = [-4.5, -1.5, 1.5, 4.5]
STEP_Y = [-0.95, -0.15, 0.65, 1.45]


def step_block(index, cost, color):
    box = RoundedRectangle(corner_radius=0.14, width=2.3, height=0.95,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(f"step {index}: pay {cost}", size=27, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


class MinCostClimbingStairsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "746. Min Cost Climbing Stairs — solved.",
            "Cheapest way here,\nplus this step's cost.",
            [3, 2, 6, 3], [BLUE, GREEN, ORANGE, GREEN],
            "O(n)", "each step is priced exactly once",
            "O(1)", "only prev2 and prev1 are kept",
            "Linear time, constant space: two numbers carry the climb.")

    # -- (1)+(2) title / example -----------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   DP / 1D", "746.",
            "Min Cost Climbing Stairs",
            "Pay each step you stand on; climb one or two at a time.")
        self.say("Each step has a price. Start free on step zero or one, "
                 "then jump one or two steps to reach the top.")
        steps = []
        for i in range(4):
            s = step_block(i, COST[i], BLUE)
            s.move_to([STEP_X[i], STEP_Y[i] - 0.55, 0])
            steps.append(s)
        top = txt("TOP", size=30, color=GREEN, weight=BOLD)
        top.move_to([6.15, 0.9, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in steps],
                              lag_ratio=0.15, run_time=1.0), FadeIn(top))
        self.wait(5.0)
        self.mark("02")
        # Cheapest route: start on step 1 (pay 2), jump to step 3 (pay 1),
        # then to the top. Step 2 (pay 4) is skipped entirely.
        rings = []
        for i in (1, 3):
            ring = SurroundingRectangle(steps[i][0], color=GREEN, buff=0.09,
                                        stroke_width=4, corner_radius=0.16)
            rings.append(ring)
        skip = txt("skip the pricey step 2", size=25, color=ORANGE,
                   weight=BOLD)
        skip.move_to([1.5, -0.78, 0])
        formula = txt("pay 2 + 1  →  cheapest total = 3", size=34,
                      color=GREEN, weight=BOLD, font=MONO)
        formula.move_to([0, -2.35, 0])
        self.play(*[Create(r) for r in rings], FadeIn(skip), run_time=0.7)
        self.say("Costs three, two, four, one. Start on step one, jump "
                 "to step three, then the top: total three.")
        self.play(FadeIn(formula, shift=UP * 0.12), run_time=0.7)
        self.wait(5.6)
        self.clear(badge, title_row, hook, VGroup(*steps), top,
                   VGroup(*rings), skip, formula)

    # -- (3)-(6) DP table, then rolling pair ------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Price every step, cheapest way here")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        state = txt("state:  dp[i] = cheapest total to stand on step i",
                    size=30, color=YELLOW, weight=BOLD, font=MONO)
        state.move_to([0, 2.0, 0])
        trans = txt("dp[i] = cost[i] + min(dp[i-1], dp[i-2])", size=32,
                    color=YELLOW, weight=BOLD, font=MONO)
        trans.move_to([0, 1.35, 0])
        self.play(FadeIn(state, shift=UP * 0.12), run_time=0.6)
        self.say("You arrive at a step from one below or two below, "
                 "whichever was cheaper — then you pay this step.")
        self.play(FadeIn(trans, shift=UP * 0.12), run_time=0.6)
        # Table: cost row over dp row.
        cost_cells, dp_cells = [], []
        for i in range(4):
            cc = chip(COST[i], BLUE, 1.0)
            cc.move_to([STEP_X[i], 0.35, 0])
            cost_cells.append(cc)
            dc = chip("?", PANEL_EDGE, 1.0)
            dc.move_to([STEP_X[i], -1.15, 0])
            dp_cells.append(dc)
        cost_lab = txt("cost", size=25, color=BLUE, weight=BOLD, font=MONO)
        cost_lab.move_to([-6.25, 0.35, 0])
        dp_lab = txt("dp", size=25, color=ORANGE, weight=BOLD, font=MONO)
        dp_lab.move_to([-6.25, -1.15, 0])
        idx_labs = VGroup(*[
            txt(f"i={i}", size=23, color=MUTED, font=MONO).move_to(
                [STEP_X[i], -2.0, 0]) for i in range(4)])
        self.play(LaggedStart(
            *[FadeIn(c, shift=UP * 0.12) for c in cost_cells + dp_cells],
            lag_ratio=0.07, run_time=1.0),
            FadeIn(cost_lab), FadeIn(dp_lab), FadeIn(idx_labs))
        self.wait(4.4)

        def set_dp(i, color):
            new = chip(DP[i], color, 1.0)
            new.move_to([STEP_X[i], -1.15, 0])
            self.play(FadeTransform(dp_cells[i], new), run_time=0.55)
            dp_cells[i] = new

        self.mark("04")
        self.say("Starting steps: dp zero is three, dp one is two — "
                 "you may begin on either, paying just that step.")
        set_dp(0, BLUE)
        set_dp(1, GREEN)
        start_note = txt("free choice of start", size=24, color=GREEN,
                         weight=BOLD)
        start_note.move_to([-4.6, -2.55, 0])
        self.play(FadeIn(start_note), run_time=0.5)
        self.wait(3.0)
        # dp[2] = 4 + min(3, 2) = 6, arrows from dp0/dp1.
        arrows = VGroup(*[
            Arrow([STEP_X[j], -1.76, 0], [STEP_X[2], -1.76, 0],
                  color=ORANGE, stroke_width=4, buff=0.15,
                  max_tip_length_to_length_ratio=0.14) for j in (0, 1)])
        formula = txt("dp[2] = 4 + min(3, 2) = 6", size=34, color=ORANGE,
                      weight=BOLD, font=MONO)
        formula.move_to([0.8, -2.55, 0])
        self.play(FadeIn(arrows), FadeIn(formula, shift=UP * 0.12),
                  run_time=0.7)
        set_dp(2, ORANGE)
        self.wait(3.4)
        self.play(FadeOut(arrows), FadeOut(formula), FadeOut(start_note),
                  run_time=0.5)

        self.mark("05")
        self.say("Step three: one plus the cheaper of two and six is "
                 "three. The top is one jump past either last step.")
        arrows2 = VGroup(*[
            Arrow([STEP_X[j], -1.76, 0], [STEP_X[3], -1.76, 0],
                  color=GREEN, stroke_width=4, buff=0.15,
                  max_tip_length_to_length_ratio=0.14) for j in (1, 2)])
        formula2 = txt("dp[3] = 1 + min(2, 6) = 3", size=34, color=GREEN,
                       weight=BOLD, font=MONO)
        formula2.move_to([0.8, -2.55, 0])
        self.play(FadeIn(arrows2), FadeIn(formula2, shift=UP * 0.12),
                  run_time=0.7)
        set_dp(3, GREEN)
        self.wait(2.6)
        answer = txt("answer = min(dp[2], dp[3]) = min(6, 3) = 3",
                     size=34, color=GREEN, weight=BOLD, font=MONO)
        answer.move_to([0, -2.55, 0])
        self.play(FadeOut(formula2), run_time=0.4)
        self.play(FadeIn(answer, shift=UP * 0.12), run_time=0.7)
        self.wait(3.8)
        self.play(FadeOut(arrows2), FadeOut(answer), run_time=0.5)

        # Rolling pair.
        self.mark("06")
        self.say("Each new price only reads the previous two dp values, "
                 "so two rolling variables replace the whole table.")
        window = SurroundingRectangle(
            VGroup(dp_cells[2][0], dp_cells[3][0]), color=YELLOW,
            buff=0.16, stroke_width=4, corner_radius=0.18)
        win_lab = txt("prev2, prev1 — all we keep", size=25, color=YELLOW,
                      weight=BOLD)
        win_lab.move_to([-0.4, -0.38, 0])
        self.play(Create(window), FadeIn(win_lab), run_time=0.7)
        roll = txt("cur = cost[i] + min(prev2, prev1)", size=34,
                   color=YELLOW, weight=BOLD, font=MONO)
        roll.move_to([0, -2.5, 0])
        self.play(FadeIn(roll, shift=UP * 0.12), run_time=0.6)
        self.wait(5.4)
        self.clear(head, state, trans, VGroup(*cost_cells), VGroup(*dp_cells),
                   cost_lab, dp_lab, idx_labs, window, win_lab, roll)

    # -- (7) edge cases ----------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASES", "Two steps, and skipping the last one")
        self.mark("07")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cards = []
        specs = [("cost = [5, 9]", "start on 5, jump\nstraight to the top\nanswer = 5", GREEN),
                 ("pricey last step", "jump over it from\nthe step before —\nit is never paid", ORANGE),
                 ("never pay the top", "the top itself\nhas no cost;\nonly steps do", BLUE)]
        for k, (top, bottom, color) in enumerate(specs):
            card = panel(3.7, 2.6)
            inner = VGroup(txt(top, size=26, color=color, weight=BOLD,
                               font=MONO),
                           txt(bottom, size=26)).arrange(DOWN, buff=0.3)
            inner.move_to(card.get_center())
            grp = VGroup(card, inner)
            grp.move_to([-4.15 + 4.15 * k, 0.55, 0])
            cards.append(grp)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards],
                              lag_ratio=0.15, run_time=1.0))
        self.say("Edge case: with only two steps, take the cheaper start "
                 "and jump straight to the top. The loop never runs.")
        note = txt("that is why the answer is min(prev2, prev1), "
                   "not just the last dp", size=28, color=YELLOW,
                   weight=BOLD)
        if note.width > 12.2:
            note.scale_to_fit_width(12.2)
        note.move_to([0, -1.55, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(6.4)
        self.clear(head, VGroup(*cards), note)

    # -- (8)+(9) code --------------------------------------------------------
    def code_scene(self):
        head = header("IN PYTHON", "Two variables carry the climb")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        lines = [
            ("def min_cost_climbing_stairs(cost):", INK, 0),
            ("prev2, prev1 = cost[0], cost[1]", BLUE, 1),
            ("for i in range(2, len(cost)):", ORANGE, 1),
            ("cur = cost[i] + min(prev2, prev1)", ORANGE, 2),
            ("prev2, prev1 = prev1, cur", ORANGE, 2),
            ("return min(prev2, prev1)", GREEN, 1),
        ]
        card, code = code_card(lines, width=11.2, height=3.9, size=29)
        self.mark("08")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15)
                                for l in code[:2]],
                              lag_ratio=0.2, run_time=1.0))
        self.say("In code: prev two and prev one start as the first two "
                 "step costs — the two free starting choices.")
        self.wait(4.6)
        self.mark("09")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15)
                                for l in code[2:]],
                              lag_ratio=0.2, run_time=1.3))
        self.say("Each step prices itself from the cheaper predecessor, "
                 "the pair slides forward, and the cheaper ending wins.")
        check = txt("cost [3, 2, 4, 1]  →  returns 3  ✓", size=30,
                    color=GREEN, weight=BOLD, font=MONO)
        check.move_to([0, -2.72, 0])
        self.play(FadeIn(check, shift=UP * 0.12), run_time=0.6)
        self.wait(5.8)
        self.clear(head, card, code, check)
