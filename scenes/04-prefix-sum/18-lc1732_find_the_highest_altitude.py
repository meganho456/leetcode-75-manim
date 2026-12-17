"""
1732. Find the Highest Altitude -- LeetCode 75 Manim series, Batch 2 (Prefix Sum).

Render a draft (720p) from the folder containing this file:
    manim -qm --frame_rate 30 18-lc1732_find_the_highest_altitude.py HighestAltitudeVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 18-lc1732_find_the_highest_altitude.py HighestAltitudeVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic narration segments listed in
lc1732_narration_script.md onto this render. Segment start times are the SEG grid below.
"""
import math

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, Rectangle, RoundedRectangle, Scene,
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

# Narration segment start times (seconds). The scene clock below keeps every
# beat on this grid so the placeholder voiceover segments line up.
SEG = [0.6, 11.0, 22.0, 33.0, 44.0, 55.0, 66.0, 77.0, 88.0, 99.0]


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


def ring(obj, color, buff=0.07):
    return SurroundingRectangle(obj, color=color, buff=buff, stroke_width=5,
                                corner_radius=0.16)


def cell(value, x, y=0.4, size=0.92, one_color=BLUE, zero_color=ORANGE):
    """One array cell: rounded box with its 0/1 value."""
    color = one_color if value == 1 else zero_color
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.14)
    box.move_to([x, y, 0])
    num = txt(str(value), size=34, color=color, weight=BOLD, font=MONO)
    num.move_to([x, y, 0])
    return VGroup(box, num)


def make_row(values, y=0.4, size=0.92, gap=1.04, indices=True):
    """Centred row of cells plus index labels; returns (cells, idx, xs)."""
    n = len(values)
    xs = [(i - (n - 1) / 2) * gap for i in range(n)]
    cells = VGroup(*[cell(v, xs[i], y, size) for i, v in enumerate(values)])
    idx = VGroup()
    if indices:
        for i in range(n):
            t = txt(str(i), size=20, color=MUTED, font=MONO)
            t.move_to([xs[i], y - size / 2 - 0.28, 0])
            idx.add(t)
    return cells, idx, xs


def pointer(label, color, up=True):
    """Triangle + label; up=True points up at a cell from below."""
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    if not up:
        tri.rotate(math.pi)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, DOWN if up else UP, buff=0.08)
    return VGroup(tri, lab)


def window_frame(xs, left, right, y=0.4, size=0.92, color=GREEN):
    """Bracket rectangle spanning cells left..right."""
    x0, x1 = xs[left] - size / 2 - 0.09, xs[right] + size / 2 + 0.09
    rect = RoundedRectangle(corner_radius=0.16, width=x1 - x0,
                            height=size + 0.34, stroke_color=color,
                            stroke_width=4.5, fill_color=color,
                            fill_opacity=0.07)
    rect.move_to([(x0 + x1) / 2, y, 0])
    return rect


class BaseScene(Scene):
    """Scene with a tracked clock so beats land on the narration grid."""

    def setup(self):
        self.camera.background_color = BG
        self.caption = None
        self._t = 0.0

    def play(self, *anims, **kw):
        # Scene.wait() routes through play() with a Wait animation whose
        # run_time is the wait duration, so count that, not a default 1s.
        if "run_time" in kw:
            self._t += kw["run_time"]
        else:
            self._t += max([getattr(a, "run_time", 1.0) or 1.0
                            for a in anims] or [1.0])
        super().play(*anims, **kw)

    def wait(self, duration=1.0, **kw):
        super().wait(duration, **kw)  # counted via play() above

    def until(self, target):
        if target > self._t:
            self.wait(target - self._t)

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

    def title_block(self, badge_text, number, title, hook, caption):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(number, size=40, color=YELLOW, weight=BOLD, font=MONO)
        ttl = txt(title, size=54, weight=BOLD)
        if ttl.width > 10.6:
            ttl.scale_to_fit_width(10.6)
        row = VGroup(num, ttl).arrange(RIGHT, buff=0.35)
        row.move_to([0, 2.15, 0])
        hk = txt(hook, size=30, color=MUTED)
        if hk.width > 12.0:
            hk.scale_to_fit_width(12.0)
        hk.move_to([0, 1.38, 0])
        self.until(SEG[0] - 0.6)
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(row), run_time=1.1)
        self.play(FadeIn(hk, shift=UP * 0.15), run_time=0.6)
        self.say(caption)
        return badge, row, hk

    def code_scene(self, title, lines_spec, highlights, intro_caption):
        """highlights: list of (line_indices, color, caption, start_time)."""
        head = header("THE SOLUTION", title)
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 4.3).move_to([0, -0.2, 0])
        lines = VGroup()
        step = min(0.4, 3.7 / max(len(lines_spec) - 1, 1))
        top_y = card.get_center()[1] + (len(lines_spec) - 1) * step / 2
        built = []
        for s, color, indent in lines_spec:
            line = txt(s, size=24, color=color, font=MONO)
            if line.width > 11.2:
                line.scale_to_fit_width(11.2)
            built.append((line, indent))
        block_w = max(indent * 0.42 + line.width for line, indent in built)
        x0 = -block_w / 2
        for k, (line, indent) in enumerate(built):
            line.move_to([0, top_y - k * step, 0])
            line.shift(RIGHT * (x0 + indent * 0.42 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say(intro_caption)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.2))
        current = None
        for indices, color, caption, start in highlights:
            self.until(start)
            box = SurroundingRectangle(
                VGroup(*[lines[i] for i in indices]), color=color, buff=0.1,
                stroke_width=3.5, corner_radius=0.1)
            if current is None:
                self.play(Create(box), run_time=0.55)
            else:
                self.play(FadeTransform(current, box), run_time=0.55)
            current = box
            self.say(caption)
        self.until(SEG[9] - 1.4)
        if current is not None:
            self.play(FadeOut(current), run_time=0.4)
        self.clear(head, card, lines)

    def complexity_scene(self, time_note, space_note, recap_text, end_text,
                         caption):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            c = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=23, color=MUTED)).arrange(DOWN,
                                                                    buff=0.2)
            inner.move_to(c.get_center())
            return VGroup(c, inner)

        time_card = cost_card("TIME", "O(n)", time_note, BLUE)
        time_card.move_to([-2.95, 0.95, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)", space_note, ORANGE)
        space_card.move_to([2.95, 0.95, 0])
        self.until(SEG[9] + 0.4)
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say(caption)
        self.wait(1.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        recap = txt(recap_text, size=30, color=GREEN, weight=BOLD)
        if recap.width > 11.8:
            recap.scale_to_fit_width(11.8)
        recap.move_to([0, -1.15, 0])
        self.play(FadeIn(recap, shift=UP * 0.15), run_time=0.7)
        self.wait(2.4)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.05, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.until(SEG[9] + 11.6)
        self.clear(head, time_card, space_card, recap, end, run_time=0.9)
        self.wait(0.4)



class WindowStage:
    """Animated sliding-window stage: cells, frame, L/R pointers, counters.

    counters: list of (key, label, color) shown in a row above the cells.
    The scene drives it with expand()/shrink_to()/set_counter() calls; every
    state change visibly moves the frame and pointers.
    """

    def __init__(self, scene, values, counters, y=0.35, size=0.92, gap=1.04):
        self.scene = scene
        self.values = values
        self.y, self.size = y, size
        self.cells, self.idx, self.xs = make_row(values, y=y, size=size,
                                                 gap=gap)
        self.left, self.right = 0, -1
        self.frame = None
        self.ptr_l = pointer("L", ORANGE)
        self.ptr_r = pointer("R", YELLOW)
        self._place_pointers()
        self.counter_defs = counters
        self.counter_objs = {}
        self.counter_group = VGroup()
        n = len(counters)
        for i, (key, label, color) in enumerate(counters):
            t = txt(f"{label} = 0", size=29, color=color, weight=BOLD,
                    font=MONO)
            t.move_to([(i - (n - 1) / 2) * 3.6, 1.95, 0])
            self.counter_objs[key] = t
            self.counter_group.add(t)

    def _place_pointers(self):
        lx = self.xs[max(self.left, 0)]
        rx = self.xs[max(self.right, 0)]
        self.ptr_l.move_to([lx - 0.22, self.y - self.size / 2 - 0.95, 0])
        self.ptr_r.move_to([rx + 0.22, self.y - self.size / 2 - 0.95, 0])

    def show(self, run_time=0.9):
        s = self.scene
        s.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in self.cells],
                           lag_ratio=0.07, run_time=run_time),
               FadeIn(self.idx), FadeIn(self.counter_group))

    def show_pointers(self):
        self.scene.play(FadeIn(self.ptr_l, shift=UP * 0.15),
                        FadeIn(self.ptr_r, shift=UP * 0.15), run_time=0.5)

    def set_counter(self, key, value, run_time=0.4):
        label, color = [(l, c) for k, l, c in self.counter_defs
                        if k == key][0]
        new = txt(f"{label} = {value}", size=29, color=color, weight=BOLD,
                  font=MONO)
        new.move_to(self.counter_objs[key].get_center())
        self.scene.play(FadeTransform(self.counter_objs[key], new),
                        run_time=run_time)
        self.counter_objs[key] = new

    def set_counters(self, values, run_time=0.4):
        """Update several counters in one animation."""
        anims = []
        for key, value in values.items():
            label, color = [(l, c) for k, l, c in self.counter_defs
                            if k == key][0]
            new = txt(f"{label} = {value}", size=29, color=color,
                      weight=BOLD, font=MONO)
            new.move_to(self.counter_objs[key].get_center())
            anims.append(FadeTransform(self.counter_objs[key], new))
            self.counter_objs[key] = new
        self.scene.play(*anims, run_time=run_time)

    def _move(self, run_time=0.65, frame_color=GREEN):
        """Animate frame + pointers to the current left/right state."""
        s = self.scene
        new_frame = window_frame(self.xs, self.left, self.right, y=self.y,
                                 size=self.size, color=frame_color)
        lx = self.xs[max(self.left, 0)] - 0.22
        rx = self.xs[max(self.right, 0)] + 0.22
        py = self.y - self.size / 2 - 0.95
        anims = [self.ptr_l.animate.move_to([lx, py, 0]),
                 self.ptr_r.animate.move_to([rx, py, 0])]
        if self.frame is None:
            anims.append(FadeIn(new_frame, scale=0.96))
        else:
            anims.append(FadeTransform(self.frame, new_frame))
        s.play(*anims, run_time=run_time)
        self.frame = new_frame

    def expand_to(self, right, run_time=0.65, frame_color=GREEN):
        self.right = right
        self._move(run_time=run_time, frame_color=frame_color)

    def shrink_to(self, left, run_time=0.8, frame_color=GREEN):
        self.left = left
        self._move(run_time=run_time, frame_color=frame_color)

    def flash_cell(self, i, color=RED, run_time=0.45):
        r = ring(self.cells[i], color)
        self.scene.play(Create(r), run_time=run_time)
        return r

    def group(self):
        parts = [self.cells, self.idx, self.ptr_l, self.ptr_r,
                 VGroup(*self.counter_objs.values())]
        if self.frame is not None:
            parts.append(self.frame)
        return parts


GAINS = [2, 3, -4, 5, -2, -3]
ALTITUDES = [0, 2, 5, 1, 6, 4, 1]


def sky_point(i, altitude, x0=-4.8, dx=1.6, y0=-1.05, dy=0.44):
    return [x0 + i * dx, y0 + altitude * dy, 0]


class HighestAltitudeVideo(BaseScene):
    def construct(self):
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.until(SEG[7] - 1.2)
        self.code_scene(
            "Prefix sum in Python",
            [
                ("def largestAltitude(gain):", YELLOW, 0),
                ("altitude = 0   # where we are now", INK, 1),
                ("highest = 0    # best point so far (start counts!)", INK, 1),
                ("for g in gain:", INK, 1),
                ("altitude += g", BLUE, 2),
                ("highest = max(highest, altitude)", GREEN, 2),
                ("return highest", INK, 1),
            ],
            [
                ([1, 2, 3, 4], BLUE,
                 "Start both at 0, then add each gain to the altitude.",
                 SEG[7] + 2.2),
                ([5], GREEN,
                 "After every step, keep the larger of highest and altitude.",
                 SEG[8] + 0.4),
                ([6], YELLOW,
                 "Return highest — it already includes the starting zero.",
                 SEG[8] + 5.6),
            ],
            "Seven lines: accumulate, compare, repeat.",
        )
        self.complexity_scene(
            "one pass over the gains",
            "two numbers: altitude, highest",
            "Running prefix sum — and never forget the starting zero.",
            "1732. Find the Highest Altitude — solved.",
            "One pass, constant extra space.",
        )

    # -- (1)+(2) title, hook, example -------------------------------------
    def title_scene(self):
        badge, row, hook = self.title_block(
            "LEETCODE 75   •   EASY   •   PREFIX SUM",
            "1732.", "Find the Highest Altitude",
            "Each gain moves the biker up or down. Where is the peak?",
            "The biker starts at altitude 0. Gains move the path up or down.")
        self.until(SEG[1] - 0.7)
        card = panel(11.4, 2.7).move_to([0, -0.65, 0])
        pts = [sky_point(i, a, x0=-3.9, dx=1.3, y0=-1.55, dy=0.34)
               for i, a in enumerate(ALTITUDES)]
        path = VGroup(*[Line(pts[i], pts[i + 1],
                             color=BLUE if GAINS[i] >= 0 else ORANGE,
                             stroke_width=6) for i in range(len(GAINS))])
        dots = VGroup(*[Dot(p, radius=0.09, color=INK) for p in pts])
        peak = txt("peak = 6", size=27, color=GREEN, weight=BOLD,
                   font=MONO)
        peak.move_to([pts[4][0] + 1.05, pts[4][1] + 0.12, 0])
        label = txt("gain = [2, 3, -4, 5, -2, -3]   →   answer 6",
                    size=27, color=MUTED, font=MONO)
        label.move_to([0, -2.5, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.say("Positive gains climb, negative gains descend.")
        self.play(LaggedStart(*[Create(seg) for seg in path],
                              lag_ratio=0.25, run_time=1.8), FadeIn(dots))
        self.play(FadeIn(peak, shift=DOWN * 0.1), FadeIn(label),
                  run_time=0.55)
        self.say("The path peaks at altitude 6. Let's trace how we get there.")
        self.until(SEG[2] - 0.8)
        self.clear(badge, row, hook, card, path, dots, peak, label)

    # -- (3)-(6) intuition + skyline trace ----------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Altitude is a running total")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        counters = {}
        counter_defs = [("altitude", BLUE), ("highest", GREEN)]
        counter_group = VGroup()
        for i, (key, color) in enumerate(counter_defs):
            t = txt(f"{key} = 0", size=30, color=color, weight=BOLD,
                    font=MONO)
            t.move_to([-2.2 + i * 4.4, 1.95, 0])
            counters[key] = t
            counter_group.add(t)

        def set_counters(values):
            anims = []
            for key, value in values.items():
                color = dict(counter_defs)[key]
                new = txt(f"{key} = {value}", size=30, color=color,
                          weight=BOLD, font=MONO)
                new.move_to(counters[key].get_center())
                anims.append(FadeTransform(counters[key], new))
                counters[key] = new
            self.play(*anims, run_time=0.4)

        zero_line = Line([-5.6, -1.05, 0], [5.6, -1.05, 0], color=MUTED,
                         stroke_width=2.5)
        zero_label = txt("altitude 0", size=22, color=MUTED, font=MONO)
        zero_label.move_to([6.15, -1.05, 0])
        pts = [sky_point(i, a) for i, a in enumerate(ALTITUDES)]
        start_dot = Dot(pts[0], radius=0.11, color=YELLOW)
        start_label = txt("start\n0", size=23, color=YELLOW, weight=BOLD,
                          font=MONO)
        start_label.move_to([pts[0][0], pts[0][1] - 0.62, 0])
        self.play(FadeIn(counter_group), run_time=0.55)
        self.play(Create(zero_line), FadeIn(zero_label), run_time=0.6)
        self.play(FadeIn(start_dot, scale=1.5), FadeIn(start_label),
                  run_time=0.5)
        self.say("Altitude is a prefix sum: add each gain to the total.")
        self.wait(1.8)
        rule = txt("track altitude now, and the highest seen so far",
                   size=28, color=BLUE, weight=BOLD)
        rule.move_to([0, -2.35, 0])
        self.play(FadeIn(rule, shift=UP * 0.15), run_time=0.6)
        self.say("Two numbers are enough: altitude, and highest so far.")
        self.until(SEG[3] - 0.4)

        traveler = Dot(pts[0], radius=0.14, color=YELLOW)
        self.add(traveler)
        segments = VGroup()
        labels = VGroup()
        flag = [None]

        def mark_highest(i, value):
            tag = txt("highest", size=25, color=GREEN,
                      weight=BOLD, font=MONO)
            tag.move_to([pts[i][0] + 1.15, pts[i][1] - 0.35, 0])
            tri = Triangle(color=GREEN, fill_color=GREEN, fill_opacity=1,
                           stroke_width=0).scale(0.1).rotate(-1.5708)
            tri.move_to([pts[i][0] + 0.38, pts[i][1] - 0.35, 0])
            new = VGroup(tri, tag)
            if flag[0] is None:
                self.play(FadeIn(new, shift=DOWN * 0.12), run_time=0.45)
            else:
                self.play(FadeTransform(flag[0], new), run_time=0.55)
            flag[0] = new

        def step(i, caption=None):
            """Traverse gain i: draw segment, move traveler, update labels."""
            g = GAINS[i]
            seg = Line(pts[i], pts[i + 1],
                       color=BLUE if g >= 0 else ORANGE, stroke_width=7)
            segments.add(seg)
            chip = txt(f"{g:+d}", size=26,
                       color=BLUE if g >= 0 else ORANGE, weight=BOLD,
                       font=MONO)
            mid = [(pts[i][0] + pts[i + 1][0]) / 2,
                   (pts[i][1] + pts[i + 1][1]) / 2 + (0.42 if g >= 0
                                                       else -0.42), 0]
            chip.move_to(mid)
            labels.add(chip)
            alt = txt(str(ALTITUDES[i + 1]), size=25, color=INK,
                      weight=BOLD, font=MONO)
            alt.move_to([pts[i + 1][0],
                         pts[i + 1][1] + (0.42 if g < 0 else -0.42), 0])
            labels.add(alt)
            if caption:
                self.say(caption)
            self.play(Create(seg), traveler.animate.move_to(pts[i + 1]),
                      FadeIn(chip, shift=UP * 0.1), run_time=0.95)
            self.play(FadeIn(alt, scale=1.3), run_time=0.35)
            set_counters({"altitude": ALTITUDES[i + 1],
                          "highest": max(ALTITUDES[:i + 2])})

        # Segment 4: +2 -> 2, +3 -> 5 (new highest).
        step(0, "Add +2: altitude 2. Already a new highest.")
        mark_highest(1, 2)
        self.wait(0.9)
        step(1, "Add +3: altitude 5. The highest marker moves up.")
        mark_highest(2, 5)
        self.until(SEG[4] - 0.4)

        # Segment 5: -4 -> 1, +5 -> 6 (peak).
        step(2, "Minus 4 drops us to altitude 1. Highest stays 5.")
        self.wait(0.9)
        step(3, "Plus 5 climbs to 6 — a new highest point!")
        mark_highest(4, 6)
        self.say("Mark the peak before moving on: highest = 6.")
        self.until(SEG[5] - 0.4)

        # Segment 6: -2 -> 4, -3 -> 1, highest stays 6.
        step(4, "Minus 2: altitude 4. Still below the peak.")
        self.wait(0.7)
        step(5, "Minus 3: altitude 1. The path ends, peak untouched.")
        done = txt("highest altitude = 6  →  answer 6", size=32,
                   color=GREEN, weight=BOLD, font=MONO)
        done.move_to([0, -2.35, 0])
        self.play(FadeTransform(rule, done), run_time=0.5)
        self.say("Nothing beat 6, so the answer is 6.")
        self.until(SEG[6] - 0.8)
        self.clear(head, VGroup(*counters.values()), zero_line,
                   zero_label, start_dot, start_label, traveler, segments,
                   labels, flag[0], done)

    # -- (7) edge case -------------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASE", "All gains negative: start is highest")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        self.say("What if the biker never climbs at all?")
        lab = txt("gain = [-2, -3, -1]   →   answer 0", size=30,
                  color=ORANGE, weight=BOLD, font=MONO)
        lab.move_to([0.9, 2.02, 0])
        alts = [0, -2, -5, -6]
        pts = [sky_point(i, a, x0=-3.6, dx=2.4, y0=1.15, dy=0.42)
               for i, a in enumerate(alts)]
        zero_line = Line([-5.2, 1.15, 0], [5.2, 1.15, 0], color=MUTED,
                         stroke_width=2.5)
        zero_label = txt("altitude 0", size=22, color=MUTED, font=MONO)
        zero_label.move_to([5.85, 1.15, 0])
        path = VGroup(*[Line(pts[i], pts[i + 1], color=ORANGE,
                             stroke_width=7) for i in range(3)])
        dots = VGroup(*[Dot(p, radius=0.11, color=INK) for p in pts])
        alt_labels = VGroup()
        for i, a in enumerate(alts):
            if i == 0:
                continue
            t = txt(str(a), size=26, color=INK, weight=BOLD, font=MONO)
            t.move_to([pts[i][0], pts[i][1] + 0.45, 0])
            alt_labels.add(t)
        flag = txt("highest = 0", size=27, color=GREEN,
                   weight=BOLD, font=MONO)
        flag.move_to([pts[0][0], pts[0][1] + 0.62, 0])
        self.play(FadeIn(lab), run_time=0.5)
        self.play(Create(zero_line), FadeIn(zero_label), run_time=0.55)
        self.play(LaggedStart(*[Create(seg) for seg in path],
                              lag_ratio=0.3, run_time=1.9),
                  FadeIn(dots), FadeIn(alt_labels))
        self.say("Altitudes: 0, -2, -5, -6. Every step goes down.")
        self.wait(1.2)
        ring_start = Circle(radius=0.3, color=GREEN, stroke_width=5)
        ring_start.move_to(pts[0])
        self.play(Create(ring_start), FadeIn(flag, shift=DOWN * 0.1),
                  run_time=0.6)
        self.say("So initialise highest to 0 — the start can be the answer.")
        note = txt("forget the starting 0 and you would wrongly return -2",
                   size=26, color=RED, weight=BOLD)
        note.move_to([0, -2.3, 0])
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.55)
        self.until(SEG[7] - 1.9)
        self.clear(head, lab, zero_line, zero_label, path, dots, alt_labels,
                   flag, ring_start, note)
