"""
2390. Removing Stars From a String — LeetCode 75, Batch 3 (Stack), seq 24.

Render a draft (720p) from the folder containing this file:
    manim -qm 24-lc2390_removing_stars.py RemovingStarsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 24-lc2390_removing_stars.py RemovingStarsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2390_narration_script.md onto this render. It is not Megan's voice
and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    Circle, Cross, Dot, SurroundingRectangle, Text, Triangle, VGroup, Write,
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



class RemovingStarsVideo(Scene):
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
        badge = txt("LEETCODE 75   •   MEDIUM   •   STACK",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("2390.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Removing Stars From a String", size=46, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Every star deletes itself — and the letter before it.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.1, 0])
        src = VGroup(*[chip(c, ORANGE if c == "*" else BLUE, 0.62)
                       for c in "ab*cd**ef"]).arrange(RIGHT, buff=0.09)
        src.move_to([-3.25, 0.18, 0])
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0.35, 0.18, 0])
        dst = VGroup(*[chip(c, GREEN, 0.62)
                       for c in "aef"]).arrange(RIGHT, buff=0.09)
        dst.move_to([3.6, 0.18, 0])
        labels = VGroup(
            txt('s = "ab*cd**ef"', size=24, color=BLUE, font=MONO),
            txt('return "aef"', size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=2.2)
        labels.move_to([0.2, -0.72, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("A star erases itself and the closest surviving letter.")
        self.wait(2.8)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in src],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(arrow),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in dst],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(labels))
        self.say("Three stars remove b, d, and c. Only a, e, f survive.")
        self.wait(3.0)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Stars are guaranteed valid: one always has a letter to erase.",
                size=29),
            txt("Survivors keep their original order.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.2, -2.25, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Valid stars, stable order. A stack fits this perfectly.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, src, arrow, dst, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Letters push, stars pop")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        s = "ab*cd**ef"
        step = 1.02
        x0 = -(len(s) - 1) * step / 2
        top_y, bot_y = 1.15, -1.05
        top_pos = [[x0 + k * step, top_y, 0] for k in range(len(s))]
        bot_pos = [[x0 + k * step, bot_y, 0] for k in range(len(s))]
        chips = []
        for k, c in enumerate(s):
            ch = chip(c, ORANGE if c == "*" else BLUE, 0.82)
            ch.move_to(top_pos[k])
            chips.append(ch)
        slots = []
        for k in range(len(s)):
            sl = slot(0.82)
            sl.move_to(bot_pos[k])
            slots.append(sl)
        row_labels = VGroup(
            txt("scan s", size=23, color=ORANGE, weight=BOLD),
            txt("stack", size=23, color=GREEN, weight=BOLD),
        )
        row_labels[0].move_to([-5.55, top_y, 0])
        row_labels[1].move_to([-5.55, bot_y, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.08, run_time=0.9),
                  LaggedStart(*[FadeIn(sl) for sl in slots],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(row_labels))
        self.say("Scan left to right. The stack holds letters still alive.")
        self.wait(2.8)

        scan = pointer("scan", ORANGE, flip=True)
        scan.next_to(chips[0], UP, buff=0.26)
        state = txt('stack = ""', size=29, color=GREEN, weight=BOLD,
                    font=MONO)
        state.move_to([3.9, -2.3, 0])
        self.play(FadeIn(scan, shift=DOWN * 0.15), FadeIn(state),
                  run_time=0.6)
        self.say("A letter pushes on. A star pops the top letter off.")
        self.wait(2.8)

        stack = []          # list of (char, mobject)
        alive = []

        def set_state():
            nonlocal state
            cur = "".join(alive)
            new = txt(f'stack = "{cur}"', size=29, color=GREEN,
                      weight=BOLD, font=MONO)
            new.move_to(state.get_center())
            self.play(FadeTransform(state, new), run_time=0.35)
            state = new

        def move_scan(k):
            self.play(scan.animate.next_to(chips[k], UP, buff=0.26),
                      run_time=0.4)

        def push(k, caption):
            self.say(caption)
            r = ring(chips[k], BLUE)
            self.play(Create(r), run_time=0.3)
            flying = chip(s[k], GREEN, 0.82)
            flying.move_to(top_pos[k])
            self.add(flying)
            self.play(flying.animate.move_to(bot_pos[len(stack)]),
                      chips[k].animate.set_opacity(0.25), FadeOut(r),
                      run_time=0.85, path_arc=-0.3)
            stack.append(flying)
            alive.append(s[k])
            set_state()
            self.wait(0.85)

        def pop(k, caption):
            self.say(caption)
            r = ring(chips[k], ORANGE)
            self.play(Create(r), run_time=0.3)
            self.wait(0.5)
            top = stack.pop()
            gone = alive.pop()
            cross = Cross(top, stroke_color=ORANGE, stroke_width=6)
            self.play(Create(cross),
                      chips[k].animate.set_opacity(0.25), FadeOut(r),
                      run_time=0.55)
            self.play(FadeOut(top, shift=DOWN * 0.25), FadeOut(cross),
                      run_time=0.55)
            set_state()
            self.wait(0.85)
            return gone

        self.mark("04")
        push(0, "a is a letter — push it onto the stack.")
        move_scan(1)
        push(1, "b pushes on top of a.")
        move_scan(2)
        pop(2, "Star! It pops b, and the star itself vanishes.")
        move_scan(3)
        push(3, "c pushes. The stack reads a, c.")
        move_scan(4)
        push(4, "d pushes on top: a, c, d.")
        self.mark("05")
        move_scan(5)
        pop(5, "Star — d is popped straight back off.")
        move_scan(6)
        pop(6, "Another star. Now c is on top, so c is erased too.")
        move_scan(7)
        push(7, "e survives and pushes beside a.")
        move_scan(8)
        push(8, "f pushes last. No more stars are coming.")
        self.mark("06")
        self.say("Join the stack bottom to top: a, e, f. That is the answer.")
        done_ring = SurroundingRectangle(
            VGroup(*stack), color=GREEN, buff=0.14, stroke_width=4,
            corner_radius=0.18)
        self.play(Create(done_ring), FadeOut(scan), run_time=0.55)
        set_state()
        self.wait(3.2)
        self.clear(head, VGroup(*chips), VGroup(*slots), VGroup(*stack),
                   row_labels, state, done_ring)

    # -- (4) edge cases -----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Everything erased, or no stars")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def mini(text, y, label, color):
            group = VGroup(*[chip(c, ORANGE if c == "*" else BLUE, 0.72)
                             for c in text]).arrange(RIGHT, buff=0.11)
            group.move_to([-2.2, y, 0])
            lab = txt(label, size=27, color=color, weight=BOLD, font=MONO)
            lab.next_to(group, RIGHT, buff=0.55)
            return group, lab

        g1, l1 = mini("a*b*", 1.15, '→  ""  empty string', ORANGE)
        note1 = txt("each star pops the only letter; the stack ends empty.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g1],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l1))
        self.say("a star b star: both letters are erased. Return empty.")
        self.wait(2.8)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.9)

        g2, l2 = mini("abc", -0.75, '→  "abc"  unchanged', GREEN)
        note2 = txt("no stars means no pops — every letter simply pushes.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g2],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l2))
        self.say("No stars at all: the whole string passes through untouched.")
        self.wait(2.8)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Push letters, pop on stars")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def removeStars(s):", YELLOW, 0),
            ("stack = []", GREEN, 1),
            ("for ch in s:", ORANGE, 1),
            ('if ch == "*":', INK, 2),
            ("stack.pop()", ORANGE, 3),
            ("else:", INK, 2),
            ("stack.append(ch)", GREEN, 3),
            ('return "".join(stack)', BLUE, 1),
        ], height=3.9, size=26)
        self.play(FadeIn(card), run_time=0.5)
        self.say("One pass over s, with a list acting as the stack.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.4))
        self.wait(2.0)

        pop_box = SurroundingRectangle(VGroup(lines[3], lines[4]),
                                       color=ORANGE, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(Create(pop_box), run_time=0.55)
        self.say("A star pops the most recent survivor — exactly the victim.")
        self.wait(3.2)
        self.mark("09")
        push_box = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7]),
                                        color=GREEN, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(pop_box, push_box), run_time=0.55)
        self.say("Anything else is appended. Valid stars mean pop never fails.")
        self.wait(3.2)
        self.play(FadeOut(push_box), run_time=0.4)
        self.say("Joining the stack rebuilds the surviving string in order.")
        self.wait(3.0)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each character touched once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "the stack can hold every letter", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, and up to linear space for the stack.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)

        row = VGroup(*[chip(c, GREEN, 0.55)
                       for c in "aef"]).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Letters push. Stars pop.\nJoin what survives.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Letters push, stars pop, then join what survives.")
        self.wait(2.8)
        end = txt("2390. Removing Stars From a String — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
