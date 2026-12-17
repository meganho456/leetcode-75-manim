"""
1493. Longest Subarray of 1's After Deleting One Element -- LeetCode 75 Manim series, Batch 2 (Sliding Window).

Render a draft (720p) from the folder containing this file:
    manim -qm --frame_rate 30 17-lc1493_longest_subarray_of_ones.py LongestSubarrayOfOnesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 17-lc1493_longest_subarray_of_ones.py LongestSubarrayOfOnesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic narration segments listed in
lc1493_narration_script.md onto this render. Segment start times are the SEG grid below.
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


class LongestSubarrayOfOnesVideo(BaseScene):
    def construct(self):
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.until(SEG[7] - 1.2)
        self.code_scene(
            "Sliding window in Python",
            [
                ("def longestSubarray(nums):", YELLOW, 0),
                ("left = zeros = best = 0", INK, 1),
                ("for right in range(len(nums)):", INK, 1),
                ("if nums[right] == 0:", ORANGE, 2),
                ("zeros += 1", ORANGE, 3),
                ("while zeros > 1:", RED, 2),
                ("if nums[left] == 0:", RED, 3),
                ("zeros -= 1", RED, 4),
                ("left += 1", RED, 3),
                ("best = max(best, right - left)", GREEN, 2),
                ("return best", INK, 1),
            ],
            [
                ([3, 4, 5, 6, 7, 8], ORANGE,
                 "Budget of one zero: shrink while zeros > 1.",
                 SEG[7] + 2.2),
                ([9], GREEN,
                 "right - left is window length minus the deleted element.",
                 SEG[8] + 0.4),
                ([10], BLUE, "Return the best length after one deletion.",
                 SEG[8] + 5.6),
            ],
            "Same window as before — the budget is exactly one zero.",
        )
        self.complexity_scene(
            "each index enters and leaves once",
            "three counters: left, zeros, best",
            "One zero in the window — and always subtract the deletion.",
            "1493. Longest Subarray of 1's — solved.",
            "One pass, constant extra space.",
        )

    # -- (1)+(2) title, hook, example -------------------------------------
    def title_scene(self):
        badge, row, hook = self.title_block(
            "LEETCODE 75   •   MEDIUM   •   SLIDING WINDOW",
            "1493.", "Longest Subarray of 1's",
            "Delete exactly one element. How long a run of ones remains?",
            "You must delete exactly one element — choose it well.")
        self.until(SEG[1] - 0.7)
        card = panel(11.4, 2.5).move_to([0, -0.55, 0])
        cells, idx, xs = make_row([1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1],
                                  y=-0.35, size=0.72, gap=0.84,
                                  indices=False)
        frame = window_frame(xs, 2, 7, y=-0.35, size=0.72)
        label = txt("nums = [1,0,1,1,0,1,1,1,0,1,1]   →   answer 5",
                    size=27, color=MUTED, font=MONO)
        label.move_to([0, -1.45, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cells],
                              lag_ratio=0.06, run_time=0.9), FadeIn(label))
        self.say("Deleting the right zero joins two runs of ones together.")
        self.wait(1.6)
        self.play(Create(frame), run_time=0.7)
        cross = txt("✕", size=44, color=RED, weight=BOLD)
        cross.move_to([xs[4], -0.35, 0])
        tag = txt("delete this 0", size=23, color=RED, weight=BOLD)
        tag.move_to([xs[4], 0.55, 0])
        self.play(FadeIn(cross, scale=1.4), FadeIn(tag, shift=DOWN * 0.1),
                  run_time=0.5)
        self.say("Delete index 4: five ones in a row. Can we do better?")
        self.until(SEG[2] - 0.8)
        self.clear(badge, row, hook, card, cells, frame, cross, tag, label)

    # -- (3)-(6) intuition + sliding window --------------------------------
    def main_scene(self):
        head = header("THE IDEA", "A window with at most one zero")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        stage = WindowStage(self, [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1],
                            [("zeros", "zeros", ORANGE),
                             ("window", "window", BLUE),
                             ("answer", "answer", GREEN)],
                            size=0.84, gap=0.97)
        stage.show()
        stage.show_pointers()
        self.say("The one zero inside the window is the element we delete.")
        self.wait(2.0)
        rule = txt("budget: 1 zero = deleted element;  answer = length - 1", size=28,
                   color=BLUE, weight=BOLD)
        rule.move_to([0, -2.15, 0])
        self.play(FadeIn(rule, shift=UP * 0.15), run_time=0.6)
        self.say("So each window scores its length minus one.")
        self.until(SEG[3] - 0.4)

        marker = [None]

        def mark_deleted(i):
            cross = txt("✕", size=42, color=RED, weight=BOLD)
            cross.move_to([stage.xs[i], stage.y, 0])
            tag = txt("deleted", size=21, color=RED, weight=BOLD)
            tag.move_to([stage.xs[i], stage.y + 0.78, 0])
            new = VGroup(cross, tag)
            if marker[0] is None:
                self.play(FadeIn(new, scale=1.25), run_time=0.45)
            else:
                self.play(FadeTransform(marker[0], new), run_time=0.55)
            marker[0] = new

        # Segment 4: expand to index 3 (zero at 1 deleted, answer 3).
        self.say("Expand R. The zero at index 1 becomes the deletion.")
        stage.expand_to(0)
        stage.set_counters({"window": 1, "answer": 0})
        stage.expand_to(1)
        stage.set_counters({"zeros": 1, "window": 2, "answer": 1})
        mark_deleted(1)
        self.wait(0.8)
        stage.expand_to(2)
        stage.set_counters({"window": 3, "answer": 2})
        stage.expand_to(3)
        stage.set_counters({"window": 4, "answer": 3})
        self.say("Window [0..3]: length 4, minus the deletion = 3.")
        self.until(SEG[4] - 0.4)

        # Segment 5: second zero at 4 -> shrink L past index 1 -> L = 2,
        # then regrow to index 6.
        self.say("A second zero at index 4 — two deletions is too many!")
        stage.expand_to(4, frame_color=RED)
        stage.set_counters({"zeros": 2, "window": 5})
        r = stage.flash_cell(4)
        self.wait(1.0)
        self.play(FadeOut(r), run_time=0.3)
        self.say("Shrink L past the older zero. Index 4 is deleted now.")
        stage.shrink_to(2, run_time=0.9)
        stage.set_counters({"zeros": 1, "window": 3, "answer": 2})
        mark_deleted(4)
        self.wait(0.6)
        stage.expand_to(5)
        stage.set_counters({"window": 4, "answer": 3})
        stage.expand_to(6)
        stage.set_counters({"window": 5, "answer": 4})
        self.say("The window regrows: length 5, answer candidate 4.")
        self.until(SEG[5] - 1.0)

        # Segment 6: R=7 best 5, R=8 second zero, shrink to 5, regrow to 10.
        self.say("One more one at index 7: length 6, answer 5.")
        stage.expand_to(7, run_time=0.55)
        stage.set_counters({"window": 6, "answer": 5})
        self.wait(0.7)
        self.say("Zero at index 8 — shrink L past the zero at index 4.")
        stage.expand_to(8, run_time=0.6, frame_color=RED)
        stage.set_counters({"zeros": 2, "window": 7})
        r = stage.flash_cell(8, run_time=0.35)
        self.play(FadeOut(r), run_time=0.25)
        stage.shrink_to(5, run_time=0.85)
        stage.set_counters({"zeros": 1, "window": 4, "answer": 3})
        mark_deleted(8)
        self.say("Regrow to the end: length 6 again, answer stays 5.")
        stage.expand_to(9, run_time=0.5)
        stage.set_counters({"window": 5, "answer": 4})
        stage.expand_to(10, run_time=0.5)
        stage.set_counters({"window": 6, "answer": 5})
        done = txt("best answer = 5", size=32, color=GREEN, weight=BOLD,
                   font=MONO)
        done.move_to([0, -2.15, 0])
        self.play(FadeTransform(rule, done), run_time=0.45)
        self.say("Deleting one zero can join at most five ones here.")
        self.until(SEG[6] - 0.8)
        self.clear(head, done, marker[0], *stage.group())

    # -- (7) edge cases -----------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASES", "All ones: you must still delete one")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        self.say("What if there is no zero to delete?")

        lab1 = txt("[1, 1, 1, 1]  →  3, not 4", size=29, color=GREEN,
                   weight=BOLD, font=MONO)
        lab1.move_to([-3.1, 1.75, 0])
        cells1, _, xs1 = make_row([1, 1, 1, 1], y=0.85, size=0.78,
                                  gap=0.92, indices=False)
        cells1.shift(LEFT * 3.1)
        xs1 = [x - 3.1 for x in xs1]
        frame1 = window_frame(xs1, 0, 3, y=0.85, size=0.78)
        cross = txt("✕", size=42, color=RED, weight=BOLD)
        cross.move_to([xs1[3], 0.85, 0])
        note1 = txt("deletion is mandatory:\nanswer = n - 1", size=24,
                    color=MUTED)
        note1.move_to([-3.1, -0.4, 0])
        self.play(FadeIn(lab1), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells1],
                              lag_ratio=0.08, run_time=0.7),
                  FadeIn(note1))
        self.play(Create(frame1), run_time=0.55)
        self.play(FadeIn(cross, scale=1.4), run_time=0.45)
        self.say("All ones: delete one anyway, so the answer is n - 1.")
        self.wait(1.4)

        lab2 = txt("[0, 0, 0]  →  0", size=29, color=ORANGE, weight=BOLD,
                   font=MONO)
        lab2.move_to([3.1, 1.75, 0])
        cells2, _, xs2 = make_row([0, 0, 0], y=0.85, size=0.78, gap=0.92,
                                  indices=False)
        cells2.shift(RIGHT * 3.1)
        xs2 = [x + 3.1 for x in xs2]
        frame2 = window_frame(xs2, 2, 2, y=0.85, size=0.78, color=ORANGE)
        note2 = txt("each zero pushes L past\nthe last: no ones remain",
                    size=24, color=MUTED)
        note2.move_to([3.1, -0.4, 0])
        self.play(FadeIn(lab2), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells2],
                              lag_ratio=0.08, run_time=0.7),
                  FadeIn(note2))
        self.play(Create(frame2), run_time=0.55)
        self.say("All zeros: no ones survive, so the answer is 0.")
        self.until(SEG[7] - 1.9)
        self.clear(head, lab1, cells1, frame1, cross, note1, lab2, cells2,
                   frame2, note2)
