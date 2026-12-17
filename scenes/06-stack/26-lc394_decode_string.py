"""
394. Decode String — LeetCode 75, Batch 3 (Stack), seq 26.

Render a draft (720p) from the folder containing this file:
    manim -qm 26-lc394_decode_string.py DecodeStringVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 26-lc394_decode_string.py DecodeStringVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc394_narration_script.md onto this render. It is not Megan's voice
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



class DecodeStringVideo(Scene):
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
        num = txt("394.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Decode String", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("A number and brackets mean: repeat what is inside.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.1, 0])
        src = VGroup(*[chip(c, YELLOW if c.isdigit() else
                             ORANGE if c in "[]" else BLUE, 0.62)
                       for c in "3[a2[c]]"]).arrange(RIGHT, buff=0.09)
        src.move_to([-3.35, 0.18, 0])
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0.55, 0.18, 0])
        dst = VGroup(*[chip(c, GREEN, 0.62)
                       for c in "accaccacc"]).arrange(RIGHT, buff=0.07)
        dst.move_to([3.95, 0.18, 0])
        labels = VGroup(
            txt('s = "3[a2[c]]"', size=24, color=BLUE, font=MONO),
            txt('return "accaccacc"', size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.9)
        labels.move_to([0.2, -0.72, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Encoded repeats, possibly nested. Expand them all.")
        self.wait(2.8)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in src],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(arrow),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in dst],
                              lag_ratio=0.07, run_time=0.9),
                  FadeIn(labels))
        self.say("Inside: a plus two c's. That whole block repeats three times.")
        self.wait(3.0)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("k[ ... ] repeats the bracketed part exactly k times.",
                size=29),
            txt("Counts can have several digits; brackets can nest.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.2, -2.25, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Nesting means pausing outer work — a stack of frames.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, src, arrow, dst, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Pause outer work on a stack")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        s = "3[a2[c]]"
        step = 1.02
        x0 = -(len(s) - 1) * step / 2
        top_y = 1.3
        top_pos = [[x0 + k * step, top_y, 0] for k in range(len(s))]
        chips = []
        for k, c in enumerate(s):
            col = YELLOW if c.isdigit() else ORANGE if c in "[]" else BLUE
            ch = chip(c, col, 0.82)
            ch.move_to(top_pos[k])
            chips.append(ch)
        scan_label = txt("scan s", size=23, color=ORANGE, weight=BOLD)
        scan_label.move_to([-5.55, top_y, 0])

        # current-string and count panels (right), frame stack (left)
        cur_card = panel(5.6, 1.15).move_to([2.9, -0.15, 0])
        num_card = panel(5.6, 1.15).move_to([2.9, -1.55, 0])
        stack_label = txt("stack of frames  (saved text, count)",
                          size=23, color=GREEN, weight=BOLD)
        stack_label.move_to([-3.3, 0.42, 0])
        base = Line(LEFT * 2.6, RIGHT * 2.6, color=PANEL_EDGE,
                    stroke_width=3)
        base.move_to([-3.3, -2.05, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(scan_label), FadeIn(cur_card), FadeIn(num_card),
                  FadeIn(stack_label), FadeIn(base))
        self.say("Keep the text built so far, plus the count being read.")
        self.wait(2.8)

        scan = pointer("scan", ORANGE, flip=True)
        scan.next_to(chips[0], UP, buff=0.26)
        cur_text = txt('cur = ""', size=30, color=GREEN, weight=BOLD,
                       font=MONO)
        cur_text.move_to(cur_card.get_center())
        num_text = txt("num = 0", size=30, color=YELLOW, weight=BOLD,
                       font=MONO)
        num_text.move_to(num_card.get_center())
        self.play(FadeIn(scan, shift=DOWN * 0.15), FadeIn(cur_text),
                  FadeIn(num_text), run_time=0.6)
        self.say("An open bracket pushes both; a close bracket expands.")
        self.wait(2.8)

        frames = []         # frame card mobjects, bottom first

        def set_cur(value):
            nonlocal cur_text
            new = txt(f'cur = "{value}"', size=30, color=GREEN,
                      weight=BOLD, font=MONO)
            if new.width > 5.2:
                new.scale_to_fit_width(5.2)
            new.move_to(cur_card.get_center())
            self.play(FadeTransform(cur_text, new), run_time=0.35)
            cur_text = new

        def set_num(value):
            nonlocal num_text
            new = txt(f"num = {value}", size=30, color=YELLOW,
                      weight=BOLD, font=MONO)
            new.move_to(num_card.get_center())
            self.play(FadeTransform(num_text, new), run_time=0.35)
            num_text = new

        def move_scan(k):
            self.play(scan.animate.next_to(chips[k], UP, buff=0.26),
                      run_time=0.4)

        def visit(k, caption, color):
            self.say(caption)
            r = ring(chips[k], color)
            self.play(Create(r), run_time=0.3)
            self.wait(0.55)
            self.play(chips[k].animate.set_opacity(0.3), FadeOut(r),
                      run_time=0.4)
            return r

        def push_frame(saved, count):
            card = panel(4.6, 0.78)
            lab = txt(f'("{saved}", {count})', size=27, color=GREEN,
                      weight=BOLD, font=MONO)
            lab.move_to(card.get_center())
            frame = VGroup(card, lab)
            frame.move_to([-3.3, -1.62 + len(frames) * 0.92, 0])
            self.play(FadeIn(frame, shift=DOWN * 0.3), run_time=0.6)
            frames.append(frame)

        def pop_frame():
            frame = frames.pop()
            self.play(FadeOut(frame, shift=UP * 0.35), run_time=0.55)

        self.mark("04")
        visit(0, "Digit three: the repeat count becomes num = 3.", YELLOW)
        set_num(3)
        self.wait(0.7)
        move_scan(1)
        visit(1, "Open bracket: pause. Push (empty text, 3) as a frame.",
              ORANGE)
        push_frame("", 3)
        set_cur("")
        set_num(0)
        self.wait(0.7)
        move_scan(2)
        visit(2, "Letter a simply joins the current text.", BLUE)
        set_cur("a")
        self.wait(0.9)
        self.mark("05")
        move_scan(3)
        visit(3, "Digit two: a new inner count, num = 2.", YELLOW)
        set_num(2)
        self.wait(0.7)
        move_scan(4)
        visit(4, "Open bracket again: push (\"a\", 2) on top of the stack.",
              ORANGE)
        push_frame("a", 2)
        set_cur("")
        set_num(0)
        self.wait(0.7)
        move_scan(5)
        visit(5, "Letter c starts the innermost text.", BLUE)
        set_cur("c")
        self.wait(0.9)
        move_scan(6)
        visit(6, "Close bracket: pop (\"a\", 2). cur = a + c repeated twice.",
              ORANGE)
        pop_frame()
        set_cur("acc")
        self.wait(1.1)
        self.mark("06")
        move_scan(7)
        visit(7, "Last close bracket: pop (empty, 3) and repeat acc thrice.",
              ORANGE)
        pop_frame()
        set_cur("accaccacc")
        self.wait(1.0)
        self.say("Stack empty, scan done: accaccacc is the decoded string.")
        done_ring = SurroundingRectangle(cur_card, color=GREEN, buff=0.12,
                                         stroke_width=4, corner_radius=0.18)
        self.play(Create(done_ring), FadeOut(scan), run_time=0.55)
        self.wait(3.0)
        self.clear(head, VGroup(*chips), scan_label, cur_card, num_card,
                   cur_text, num_text, stack_label, base, done_ring)

    # -- (4) edge cases -----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Multi-digit counts, plain letters")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def mini(text, y, label, color):
            group = VGroup(*[chip(c, YELLOW if c.isdigit() else
                                  ORANGE if c in "[]" else BLUE, 0.66)
                             for c in text]).arrange(RIGHT, buff=0.09)
            group.move_to([-2.9, y, 0])
            lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
            lab.next_to(group, RIGHT, buff=0.5)
            return group, lab

        g1, l1 = mini("12[a]", 1.15, '→  "aaaaaaaaaaaa"', ORANGE)
        note1 = txt("digits accumulate: num = 1, then 1×10 + 2 = 12.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g1],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l1))
        self.say("Twelve a: the count is twelve, not one then two repeats.")
        self.wait(2.8)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.9)

        g2, l2 = mini("2[ab]c", -0.75, '→  "ababc"', GREEN)
        note2 = txt("letters outside brackets just append to cur.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g2],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l2))
        self.say("Plain letters outside brackets pass straight into the output.")
        self.wait(2.8)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Digits, push, expand, append")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def decodeString(s):", YELLOW, 0),
            ('stack, cur, num = [], "", 0', GREEN, 1),
            ("for ch in s:", ORANGE, 1),
            ("if ch.isdigit():", INK, 2),
            ("num = num * 10 + int(ch)", YELLOW, 3),
            ('elif ch == "[":', INK, 2),
            ("stack.append((cur, num))", GREEN, 3),
            ('cur, num = "", 0', GREEN, 3),
            ('elif ch == "]":', INK, 2),
            ("prev, k = stack.pop()", ORANGE, 3),
            ("cur = prev + cur * k", ORANGE, 3),
            ("else: cur += ch", BLUE, 2),
            ("return cur", BLUE, 1),
        ], height=4.35, size=22)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Four cases per character: digit, open, close, or letter.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.4))
        self.wait(2.0)

        push_box = SurroundingRectangle(
            VGroup(lines[3], lines[4], lines[5], lines[6], lines[7]),
            color=GREEN, buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(push_box), run_time=0.55)
        self.say("Digits build the count; open bracket saves cur and num.")
        self.wait(3.2)
        self.mark("09")
        pop_box = SurroundingRectangle(
            VGroup(lines[8], lines[9], lines[10], lines[11]),
            color=ORANGE, buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(push_box, pop_box), run_time=0.55)
        self.say("Close bracket restores the saved text, plus cur repeated k times.")
        self.wait(3.2)
        self.play(FadeOut(pop_box), run_time=0.4)
        self.say("Letters append directly. At the end, cur is the answer.")
        self.wait(3.0)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "n = length of the decoded output", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "output + one frame per level",
                               ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Time and space scale with the decoded output length.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)

        row = VGroup(*[chip(c, GREEN, 0.5)
                       for c in "accaccacc"]).arrange(RIGHT, buff=0.07)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Open pushes a frame;\nclose expands it.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.07, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Open bracket pushes a frame; close bracket expands it.")
        self.wait(2.8)
        end = txt("394. Decode String — solved.", size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
