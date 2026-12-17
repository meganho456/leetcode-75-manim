"""
392. Is Subsequence -- LeetCode 75, Batch 2 (Two Pointers), seq 11.

Render a draft (720p) from the folder containing this file:
    manim -qm 11-lc392_is_subsequence.py IsSubsequenceVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 11-lc392_is_subsequence.py IsSubsequenceVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration segments listed in
lc392_narration_script.md onto this render.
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


class IsSubsequenceVideo(Scene):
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
        badge = txt("LEETCODE 75   •   EASY   •   TWO POINTERS",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("392.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Is Subsequence", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Can you find one word hiding inside another, in order?",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.5).move_to([0, -0.2, 0])
        s_row = VGroup(*[chip(c, ORANGE, 0.6) for c in "cat"]).arrange(
            RIGHT, buff=0.1)
        s_row.move_to([-3.2, 0.35, 0])
        t_row = VGroup(*[chip(c, GREEN if c in "cat" and k in (0, 2, 5)
                               else BLUE, 0.6)
                         for k, c in enumerate("crabat")]).arrange(
            RIGHT, buff=0.1)
        t_row.move_to([2.4, 0.35, 0])
        labels = VGroup(
            txt('s = "cat"', size=25, color=ORANGE, font=MONO),
            txt('t = "crabat"', size=25, color=BLUE, font=MONO),
            txt("return True", size=25, color=GREEN, weight=BOLD,
                font=MONO),
        ).arrange(RIGHT, buff=1.1)
        labels.move_to([0, -0.62, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Is s a subsequence of t — its letters, in order, inside t?")
        self.wait(2.6)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in s_row],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in t_row],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(labels))
        self.say('"cat" hides in "crabat": c, then a, then t. True.')
        self.wait(2.8)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Letters need not be neighbours — gaps are fine.", size=29),
            txt("But the order can never change or go backwards.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.3, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Gaps allowed, order fixed. That is the whole problem.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, s_row, t_row, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "One pointer waits, one scans")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        s, t = "cat", "crabat"
        s_y, t_y = 1.2, -0.95
        s_pos = [[-(len(s) - 1) * STEP / 2 + k * STEP, s_y, 0]
                 for k in range(len(s))]
        t_pos = [[-(len(t) - 1) * STEP / 2 + k * STEP, t_y, 0]
                 for k in range(len(t))]
        s_chips, t_chips = [], []
        for k, c in enumerate(s):
            ch = chip(c, ORANGE)
            ch.move_to(s_pos[k])
            s_chips.append(ch)
        for k, c in enumerate(t):
            ch = chip(c, BLUE)
            ch.move_to(t_pos[k])
            t_chips.append(ch)
        row_labels = VGroup(
            txt('s = "cat"', size=25, color=ORANGE, weight=BOLD, font=MONO),
            txt('t = "crabat"', size=25, color=BLUE, weight=BOLD, font=MONO),
        )
        row_labels[0].move_to([-4.35, s_y, 0])
        row_labels[1].move_to([-4.35, t_y, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in s_chips],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in t_chips],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(row_labels))
        self.say("i waits on the letter we need. j scans t, left to right.")
        self.wait(2.6)

        i_ptr = pointer("i", ORANGE, flip=True)
        i_ptr.next_to(s_chips[0], UP, buff=0.28)
        j_ptr = pointer("j", YELLOW)
        j_ptr.next_to(t_chips[0], DOWN, buff=0.28)
        self.play(FadeIn(i_ptr, shift=DOWN * 0.15),
                  FadeIn(j_ptr, shift=UP * 0.15), run_time=0.6)
        self.say("i only moves on a match. j moves no matter what.")
        self.wait(2.4)

        progress = txt("matched: _ _ _", size=30, color=GREEN, weight=BOLD,
                       font=MONO)
        progress.move_to([4.35, -2.35, 0])
        self.play(FadeIn(progress), run_time=0.45)

        def set_progress(text):
            nonlocal progress
            new = txt(text, size=30, color=GREEN, weight=BOLD, font=MONO)
            new.move_to(progress.get_center())
            self.play(FadeTransform(progress, new), run_time=0.4)
            progress = new

        links = []

        def match(i, j, caption, prog):
            ri, rj = ring(s_chips[i], GREEN), ring(t_chips[j], GREEN)
            self.say(caption)
            self.play(Create(ri), Create(rj), run_time=0.4)
            self.wait(0.8)
            link = Line([s_pos[i][0], s_y - 0.5, 0],
                        [t_pos[j][0], t_y + 0.5, 0],
                        color=GREEN, stroke_width=5)
            links.append(link)
            self.play(Create(link),
                      s_chips[i][0].animate.set_fill(GREEN, opacity=0.35),
                      t_chips[j][0].animate.set_fill(GREEN, opacity=0.35),
                      FadeOut(ri), FadeOut(rj), run_time=0.7)
            set_progress(prog)
            self.wait(1.1)

        def miss(j, need, caption):
            r = ring(t_chips[j], MUTED)
            self.say(caption)
            self.play(Create(r), run_time=0.35)
            self.wait(0.8)
            self.play(t_chips[j].animate.set_opacity(0.3), FadeOut(r),
                      run_time=0.5)
            self.wait(0.9)

        def move_i(i):
            self.play(i_ptr.animate.next_to(s_chips[i], UP, buff=0.28),
                      run_time=0.45)

        def move_j(j):
            self.play(j_ptr.animate.next_to(t_chips[j], DOWN, buff=0.28),
                      run_time=0.45)

        self.mark("04")
        match(0, 0, "j finds 'c' at once — it matches what i needs.",
              "matched: c _ _")
        move_i(1)
        move_j(1)
        miss(1, "a", "Now we need 'a'. 'r' is not it, so j keeps scanning.")
        move_j(2)
        match(1, 2, "There is the 'a'. Link it, and i steps to 't'.",
              "matched: c a _")
        self.mark("05")
        move_i(2)
        move_j(3)
        miss(3, "t", "'b' is not 't'. Skip it — i stays put.")
        move_j(4)
        miss(4, "t", "Another 'a', but we need 't' now. Order matters.")
        move_j(5)
        match(2, 5, "Final letter: 't' matches. Every letter of s found.",
              "matched: c a t")
        self.mark("06")
        self.play(FadeOut(i_ptr), FadeOut(j_ptr), run_time=0.45)
        verdict = txt("i reached the end of s  →  True", size=33,
                      color=GREEN, weight=BOLD, font=MONO)
        verdict.move_to([-2.4, -2.35, 0])
        self.play(FadeIn(verdict, shift=UP * 0.15), FadeOut(progress),
                  run_time=0.55)
        self.say("i walked off the end of s, so the answer is True.")
        self.wait(2.8)
        note = txt("Greedy works: taking the earliest match never hurts.",
                   size=27, color=YELLOW, weight=BOLD)
        note.move_to([0, 2.25, 0])
        self.play(FadeIn(note, shift=DOWN * 0.12), run_time=0.55)
        self.say("Earliest match is always safe — it leaves the most room.")
        self.wait(2.8)
        self.clear(head, VGroup(*s_chips), VGroup(*t_chips), VGroup(*links),
                   row_labels, progress, verdict, note)

    # -- (4) edge cases -----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Empty s, and s that is not there")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        empty = txt('s = ""', size=32, color=ORANGE, weight=BOLD, font=MONO)
        empty.move_to([-3.6, 1.25, 0])
        t_row = VGroup(*[chip(c, BLUE, 0.68) for c in "crabat"]).arrange(
            RIGHT, buff=0.1)
        t_row.move_to([1.5, 1.25, 0])
        true_lab = txt("→  True", size=32, color=GREEN, weight=BOLD,
                       font=MONO)
        true_lab.move_to([4.9, 1.25, 0])
        self.play(FadeIn(empty), FadeIn(t_row), FadeIn(true_lab),
                  run_time=0.7)
        self.say("Empty s needs no letters at all, so it is always True.")
        self.wait(2.8)

        s_row = VGroup(*[chip(c, ORANGE, 0.68) for c in "dog"]).arrange(
            RIGHT, buff=0.1)
        s_row.move_to([-3.4, -0.55, 0])
        g_row = VGroup(*[chip(c, BLUE, 0.68) for c in "god"]).arrange(
            RIGHT, buff=0.1)
        g_row.move_to([0.6, -0.55, 0])
        false_lab = txt("→  False", size=32, color=ORANGE, weight=BOLD,
                        font=MONO)
        false_lab.move_to([3.6, -0.55, 0])
        vs = txt('s = "dog"   in   t = "god"', size=26, color=MUTED,
                 font=MONO)
        vs.move_to([-1.4, 0.35, 0])
        self.play(FadeIn(vs), FadeIn(s_row), FadeIn(g_row),
                  FadeIn(false_lab), run_time=0.7)
        self.say('"dog" in "god"? The d matches last — then no o follows.')
        self.wait(2.8)
        note = txt("Same letters, wrong order: i never finishes, so False.",
                   size=28, color=YELLOW, weight=BOLD)
        note.move_to([0, -1.7, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.55)
        self.say("If t runs out before i finishes, the answer is False.")
        self.wait(2.8)
        self.clear(head, empty, t_row, true_lab, s_row, g_row, false_lab,
                   vs, note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "One scan through t")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def isSubsequence(s, t):", YELLOW, 0),
            ("i = 0", ORANGE, 1),
            ("for ch in t:", BLUE, 1),
            ("if i < len(s) and s[i] == ch:", INK, 2),
            ("i += 1", GREEN, 3),
            ("return i == len(s)", GREEN, 1),
        ], height=3.6, size=26)
        self.play(FadeIn(card), run_time=0.5)
        self.say("i counts how much of s we have matched so far.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.2, run_time=2.2))
        self.wait(1.8)

        scan_box = SurroundingRectangle(VGroup(lines[2], lines[3], lines[4]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(scan_box), run_time=0.55)
        self.say("Every character of t gets one look; matches advance i.")
        self.wait(3.0)
        self.mark("09")
        guard_box = SurroundingRectangle(lines[3], color=ORANGE, buff=0.1,
                                         stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(scan_box, guard_box), run_time=0.55)
        self.say("The i < len(s) guard stops us reading past the end of s.")
        self.wait(3.0)
        self.play(FadeOut(guard_box), run_time=0.4)
        self.say("At the end, i equals len(s) exactly when s was found.")
        self.wait(2.8)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(|t|)",
                              "each character of t checked once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "a single index, i", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass over t, and just one index of extra space.")
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)

        row = VGroup(*[chip(c, GREEN, 0.55) for c in "cat"]).arrange(
            RIGHT, buff=0.1)
        row.move_to([-3.6, -1.35, 0])
        recap = txt("Wait for the letter you need;\nscan t exactly once.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([2.6, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Wait for the letter you need; scan t exactly once.")
        self.wait(2.6)
        end = txt("392. Is Subsequence — solved.", size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
