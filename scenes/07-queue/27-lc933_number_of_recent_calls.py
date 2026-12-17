"""933. Number of Recent Calls -- LeetCode 75, Batch 3 (Queue), seq 27.

Render a draft (720p) from the folder containing this file:
    manim -qm 27-lc933_number_of_recent_calls.py NumberOfRecentCallsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 27-lc933_number_of_recent_calls.py NumberOfRecentCallsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in the narration script manifest onto this render.
Problem wording and examples are paraphrased/original.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn,
    FadeOut, FadeTransform, LaggedStart, Line, Rectangle,
    RoundedRectangle, Scene, SurroundingRectangle, Text, Triangle, VGroup,
    Write,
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
CHIP = 0.92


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


def chip(value, color, size=CHIP, width=None, font_size=38):
    w = width if width else size
    box = RoundedRectangle(corner_radius=0.13, width=w, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=font_size, weight=BOLD, font=MONO)
    if lab.width > w - 0.12:
        lab.scale_to_fit_width(w - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def slot(size=CHIP, width=None):
    return RoundedRectangle(corner_radius=0.13, width=width or size,
                            height=size, stroke_color=PANEL_EDGE,
                            stroke_width=2.5, fill_color=PANEL,
                            fill_opacity=0.55)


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


class BaseScene(Scene):
    def setup_scene(self):
        self.camera.background_color = BG
        self.caption = None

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

    def title_block(self, badge_text, num, title, hook):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        n = txt(num, size=40, color=YELLOW, weight=BOLD, font=MONO)
        t = txt(title, size=54, weight=BOLD)
        if t.width > 10.5:
            t.scale_to_fit_width(10.5)
        row = VGroup(n, t).arrange(RIGHT, buff=0.35)
        row.move_to([0, 2.15, 0])
        h = txt(hook, size=31, color=MUTED)
        if h.width > 12.2:
            h.scale_to_fit_width(12.2)
        h.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(row), run_time=1.1)
        self.play(FadeIn(h, shift=UP * 0.15), run_time=0.6)
        return badge, row, h



class NumberOfRecentCallsVideo(BaseScene):
    def construct(self):
        self.setup_scene()
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

    def title_scene(self):
        self.mark("01")
        badge, row, hook = self.title_block(
            "LEETCODE 75   •   EASY   •   QUEUE", "933.",
            "Number of Recent Calls",
            "Every ping asks: how many calls in the last 3000 milliseconds?")
        self.say("Each ping counts itself plus every call in the last 3000 ms.")
        self.wait(5.2)
        self.mark("02")
        card = panel(11.6, 2.15).move_to([0, -0.05, 0])
        pings = [500, 1500, 3000, 3501, 6501]
        answers = [1, 2, 3, 3, 2]
        cells = VGroup()
        for p, a in zip(pings, answers):
            top = txt(f"ping({p})", size=25, color=BLUE, weight=BOLD,
                      font=MONO)
            bot = txt(f"→ {a}", size=27, color=GREEN, weight=BOLD, font=MONO)
            cells.add(VGroup(top, bot).arrange(DOWN, buff=0.22))
        cells.arrange(RIGHT, buff=0.85).move_to([0, 0.05, 0])
        note = txt("Times only move forward. Old calls quietly expire.",
                   size=26, color=MUTED)
        note.move_to([0, -0.78, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cells],
                              lag_ratio=0.15, run_time=1.2), FadeIn(note))
        self.say("Five pings, five answers: 1, 2, 3, 3, 2. Watch the window.")
        self.wait(3.2)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Count pings in the closed window [t − 3000, t].", size=29),
            txt("Both endpoints count — exactly 3000 ms ago still counts.",
                size=29),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.3, -2.2, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("A queue holds the window: new pings join the back.")
        self.wait(3.0)
        self.clear(badge, row, hook, card, cells, note, problem)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "A queue is the sliding window")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        # Timeline 0..7000 mapped to x -5.6..5.6
        def tx(t):
            return -5.6 + 11.2 * t / 7000.0

        axis = Line([tx(0), 1.55, 0], [tx(7000), 1.55, 0], color=MUTED,
                    stroke_width=3)
        ticks = VGroup()
        for t in (0, 1000, 2000, 3000, 4000, 5000, 6000, 7000):
            ticks.add(Line([tx(t), 1.45, 0], [tx(t), 1.65, 0], color=MUTED,
                           stroke_width=2))
            lab = txt(str(t), size=18, color=MUTED, font=MONO)
            lab.move_to([tx(t), 1.88, 0])
            ticks.add(lab)
        axis_lab = txt("time (ms)", size=21, color=MUTED)
        axis_lab.move_to([5.85, 1.02, 0])
        window = Rectangle(width=tx(3000) - tx(0), height=0.62,
                           stroke_color=YELLOW, stroke_width=3,
                           fill_color=YELLOW, fill_opacity=0.13)
        window.move_to([(tx(0) + tx(3000)) / 2, 1.55, 0])
        window_lab = txt("window [t − 3000, t]", size=24, color=YELLOW,
                         weight=BOLD, font=MONO)
        window_lab.move_to([0, 1.02, 0])

        q_lab = txt("queue  (front → back)", size=24, color=BLUE, weight=BOLD)
        q_lab.move_to([-3.9, -0.15, 0])
        count = txt("return 0", size=34, color=GREEN, weight=BOLD, font=MONO)
        count.move_to([4.6, -0.15, 0])
        slots = VGroup(*[slot(0.85, width=1.55) for _ in range(4)])
        slots.arrange(RIGHT, buff=0.22).move_to([-1.4, -1.15, 0])
        slot_x = [s.get_center()[0] for s in slots]
        front_lab = txt("front: oldest", size=21, color=ORANGE, weight=BOLD)
        front_lab.move_to([slot_x[0], -1.95, 0])
        back_lab = txt("back: newest", size=21, color=GREEN, weight=BOLD)
        back_lab.move_to([slot_x[3], -1.95, 0])

        self.play(Create(axis), FadeIn(ticks), FadeIn(axis_lab),
                  FadeIn(window), FadeIn(window_lab), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.1,
                              run_time=0.7),
                  FadeIn(q_lab), FadeIn(count), FadeIn(front_lab),
                  FadeIn(back_lab))
        self.say("The queue stores exactly the pings still inside the window.")
        self.wait(3.6)

        queue = []          # list of chip groups, front first
        markers = {}        # ping -> dot group

        def set_count(n):
            nonlocal count
            new = txt(f"return {n}", size=34, color=GREEN, weight=BOLD,
                      font=MONO)
            new.move_to(count.get_center())
            self.play(FadeTransform(count, new), run_time=0.35)
            count = new

        def set_window(t):
            nonlocal window, window_lab
            lo = max(t - 3000, 0)
            new_w = Rectangle(width=max(tx(t) - tx(lo), 0.1), height=0.62,
                              stroke_color=YELLOW, stroke_width=3,
                              fill_color=YELLOW, fill_opacity=0.13)
            new_w.move_to([(tx(lo) + tx(t)) / 2, 1.55, 0])
            new_lab = txt(f"window [{t - 3000}, {t}]", size=24, color=YELLOW,
                          weight=BOLD, font=MONO)
            new_lab.move_to([0, 1.02, 0])
            self.play(FadeTransform(window, new_w),
                      FadeTransform(window_lab, new_lab), run_time=0.8)
            window, window_lab = new_w, new_lab

        def add_ping(t, caption):
            self.say(caption)
            dot = Dot([tx(t), 1.55, 0], radius=0.11, color=GREEN)
            markers[t] = dot
            c = chip(t, BLUE, size=0.85, width=1.55, font_size=34)
            c.move_to([slot_x[len(queue)], -1.15, 0])
            queue.append(c)
            self.play(FadeIn(dot, scale=1.6),
                      FadeIn(c, shift=UP * 0.25), run_time=0.8)
            set_count(len(queue))
            self.wait(1.6)

        def expire(t, caption):
            self.say(caption)
            old = queue.pop(0)
            r = ring(old, RED)
            self.play(Create(r), run_time=0.35)
            self.wait(0.8)
            anims = [old.animate.shift(UP * 0.9).set_opacity(0),
                     FadeOut(r),
                     markers[t].animate.set_color(RED).set_opacity(0.35)]
            for i, c in enumerate(queue):
                anims.append(c.animate.move_to([slot_x[i], -1.15, 0]))
            self.play(*anims, run_time=0.9)
            self.remove(old)

        self.mark("04")
        set_window(500)
        add_ping(500, "ping(500): window [−2500, 500]. Queue: just 500.")
        set_window(1500)
        add_ping(1500, "ping(1500): both pings are inside. Return 2.")
        set_window(3000)
        add_ping(3000, "ping(3000): three in the window. Return 3.")
        self.mark("05")
        set_window(3501)
        self.say("ping(3501): window starts at 501 — 500 has expired.")
        self.wait(1.6)
        expire(500, "Pop 500 from the front. It can never count again.")
        add_ping(3501, "Add 3501 at the back. Still three: return 3.")
        self.mark("06")
        set_window(6501)
        self.say("ping(6501): window is [3501, 6501]. Two old pings expire.")
        self.wait(1.6)
        expire(1500, "1500 is older than 3501: pop it from the front.")
        expire(3000, "3000 too. But 3501 sits exactly on the edge — it stays.")
        add_ping(6501, "Queue is [3501, 6501]. Return 2.")
        done = ring(VGroup(*queue), GREEN)
        self.play(Create(done), run_time=0.5)
        self.say("Add at the back, expire from the front. That is the queue.")
        self.wait(2.8)
        self.clear(head, axis, ticks, axis_lab, window, window_lab, q_lab,
                   count, slots, front_lab, back_lab, VGroup(*queue),
                   VGroup(*markers.values()), done)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASE", "Exactly 3000 counts; 3001 does not")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def row(y, items, label, color):
            group = VGroup(*[chip(v, c, size=0.8, width=1.5, font_size=32)
                             for v, c in items]).arrange(RIGHT, buff=0.2)
            group.move_to([-2.6, y, 0])
            lab = txt(label, size=28, color=color, weight=BOLD, font=MONO)
            lab.next_to(group, RIGHT, buff=0.6)
            return group, lab

        g1, l1 = row(1.1, [(1000, GREEN), (4000, BLUE)],
                     "ping(4000) → 2", GREEN)
        note1 = txt("1000 = 4000 − 3000: on the boundary, so it still counts.",
                    size=26, color=MUTED)
        note1.move_to([-0.3, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g1],
                              lag_ratio=0.15, run_time=0.8), FadeIn(l1))
        self.say("Boundary check: a ping exactly 3000 ms old still counts.")
        self.wait(2.6)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.6)

        g2, l2 = row(-0.85, [(1000, RED), (4001, BLUE)],
                     "ping(4001) → 1", ORANGE)
        note2 = txt("1000 < 4001 − 3000 = 1001: expired, popped from the front.",
                    size=26, color=MUTED)
        note2.move_to([-0.3, -1.6, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g2],
                              lag_ratio=0.15, run_time=0.8), FadeIn(l2))
        self.say("One millisecond later, that same ping has expired.")
        self.wait(2.6)
        self.play(g2[0].animate.shift(UP * 0.55).set_opacity(0.25),
                  FadeIn(note2, shift=UP * 0.12), run_time=0.7)
        self.wait(2.2)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Append, expire, count")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("from collections import deque", MUTED, 0),
            ("class RecentCounter:", YELLOW, 0),
            ("def __init__(self):", INK, 1),
            ("self.q = deque()", BLUE, 2),
            ("def ping(self, t):", YELLOW, 1),
            ("self.q.append(t)", GREEN, 2),
            ("while self.q[0] < t - 3000:", ORANGE, 2),
            ("self.q.popleft()", ORANGE, 3),
            ("return len(self.q)", GREEN, 2),
        ], height=4.25, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("A deque gives fast pops from the front. Append each ping.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.4))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[6], lines[7]), color=ORANGE,
                                   buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("While the front is older than t minus 3000, pop it.")
        self.wait(3.0)
        self.mark("09")
        ret_box = SurroundingRectangle(lines[8], color=GREEN, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box, ret_box), run_time=0.55)
        self.say("Strictly less-than keeps the boundary ping. Return the size.")
        self.wait(3.2)
        self.play(FadeOut(ret_box), run_time=0.4)
        self.say("Each ping enters once and leaves once — no rescanning.")
        self.wait(2.8)
        self.clear(head, card, lines)

    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(1) amortized",
                              "each ping appended + popped once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("SPACE", "O(window)",
                               "only pings inside 3000 ms", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Amortized constant time per ping; space is the window size.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)
        row = VGroup(*[chip(v, BLUE, size=0.62, width=1.25, font_size=28)
                       for v in (3501, 6501)]).arrange(RIGHT, buff=0.15)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Queue the window;\nexpire from the front.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Queue the window; expire from the front.")
        self.wait(2.6)
        end = txt("933. Number of Recent Calls — solved.", size=30,
                  color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
