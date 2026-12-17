"""
283. Move Zeroes -- LeetCode 75, Batch 2 (Two Pointers), seq 10.

Render a draft (720p) from the folder containing this file:
    manim -qm 10-lc283_move_zeroes.py MoveZeroesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 10-lc283_move_zeroes.py MoveZeroesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration segments listed in
lc283_narration_script.md onto this render.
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


class MoveZeroesVideo(Scene):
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
        num = txt("283.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Move Zeroes", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Zeros drift to the back. Everything else keeps its order.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.1, 0])
        src = VGroup(*[chip(v, MUTED if v == 0 else BLUE, 0.62)
                       for v in [0, 4, 0, 1, 9]]).arrange(RIGHT, buff=0.1)
        src.move_to([-3.1, 0.18, 0])
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0, 0.18, 0])
        dst = VGroup(*[chip(v, MUTED if v == 0 else GREEN, 0.62)
                       for v in [4, 1, 9, 0, 0]]).arrange(RIGHT, buff=0.1)
        dst.move_to([3.1, 0.18, 0])
        labels = VGroup(
            txt("nums = [0, 4, 0, 1, 9]", size=24, color=BLUE, font=MONO),
            txt("in place: [4, 1, 9, 0, 0]", size=24, color=GREEN,
                font=MONO),
        ).arrange(RIGHT, buff=1.5)
        labels.move_to([0, -0.72, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Move every zero to the end, keeping the other values in order.")
        self.wait(2.6)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in src],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(arrow),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in dst],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(labels))
        self.say("Four, one, nine stay in that order; the zeros fill the tail.")
        self.wait(2.8)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Edit the same list — no second list to copy into.", size=29),
            txt("Stable order: non-zeros never overtake each other.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.25, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("In place, and stable. Two pointers, one pass, will do it.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, src, arrow, dst, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "A reader and a writer")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nums = [0, 4, 0, 1, 9]
        x0 = -(len(nums) - 1) * STEP / 2
        top_y, bot_y = 1.15, -1.15
        top_pos = [[x0 + k * STEP, top_y, 0] for k in range(len(nums))]
        bot_pos = [[x0 + k * STEP, bot_y, 0] for k in range(len(nums))]
        chips = []
        for k, v in enumerate(nums):
            c = chip(v, MUTED if v == 0 else BLUE)
            c.move_to(top_pos[k])
            chips.append(c)
        slots = []
        for k in range(len(nums)):
            s = slot()
            s.move_to(bot_pos[k])
            slots.append(s)
        idx = VGroup()
        for k in range(len(nums)):
            t = txt(str(k), size=20, color=MUTED, font=MONO)
            t.move_to([top_pos[k][0], top_y - 0.72, 0])
            idx.add(t)
        row_labels = VGroup(
            txt("read from", size=23, color=ORANGE, weight=BOLD),
            txt("write into", size=23, color=GREEN, weight=BOLD),
        )
        row_labels[0].move_to([-4.55, top_y, 0])
        row_labels[1].move_to([-4.55, bot_y, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(s) for s in slots],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(idx), FadeIn(row_labels))
        self.say("read scans every value. write marks the next free slot.")
        self.wait(2.6)

        read = pointer("read", ORANGE, flip=True)
        read.next_to(chips[0], UP, buff=0.28)
        write = pointer("write", GREEN)
        write.next_to(slots[0], DOWN, buff=0.28)
        self.play(FadeIn(read, shift=DOWN * 0.15),
                  FadeIn(write, shift=UP * 0.15), run_time=0.6)
        self.say("Both start at index zero. Only non-zeros get written.")
        self.wait(2.4)

        state = txt("written so far: [ ]", size=29, color=GREEN,
                    weight=BOLD, font=MONO)
        state.move_to([4.15, -2.35, 0])
        self.play(FadeIn(state), run_time=0.45)

        def set_state(text):
            nonlocal state
            new = txt(text, size=29, color=GREEN, weight=BOLD, font=MONO)
            new.move_to(state.get_center())
            self.play(FadeTransform(state, new), run_time=0.4)
            state = new

        written = []

        def visit_zero(k, caption):
            r = ring(chips[k], MUTED)
            self.say(caption)
            self.play(Create(r), run_time=0.35)
            self.wait(0.9)
            self.play(chips[k].animate.set_opacity(0.3), FadeOut(r),
                      run_time=0.5)
            self.wait(0.9)

        def visit_value(k, w, caption):
            r = ring(chips[k], ORANGE)
            self.say(caption)
            self.play(Create(r), run_time=0.35)
            self.wait(0.7)
            flying = chip(nums[k], GREEN)
            flying.move_to(top_pos[k])
            self.add(flying)
            self.play(flying.animate.move_to(bot_pos[w]),
                      chips[k].animate.set_opacity(0.3), FadeOut(r),
                      run_time=1.0, path_arc=-0.35)
            written.append(flying)
            set_state("written so far: ["
                      + ", ".join(str(nums[i]) for i in
                                  [1, 3, 4][:len(written)]) + "]")
            self.wait(1.0)

        def move_read(k):
            self.play(read.animate.next_to(chips[k], UP, buff=0.28),
                      run_time=0.45)

        def move_write(w):
            self.play(write.animate.next_to(slots[w], DOWN, buff=0.28),
                      run_time=0.45)

        self.mark("04")
        visit_zero(0, "read sees zero — skip it. write does not move.")
        move_read(1)
        visit_value(1, 0, "Four is non-zero: copy it into write slot zero.")
        move_write(1)
        move_read(2)
        visit_zero(2, "Another zero. Skip it; write still waits at slot one.")
        self.mark("05")
        move_read(3)
        visit_value(3, 1, "One travels down to slot one, right after the four.")
        move_write(2)
        move_read(4)
        visit_value(4, 2, "Nine lands in slot two. The order never changed.")
        move_write(3)
        self.say("read is done. Slots three and four are still empty.")
        self.wait(2.2)

        self.mark("06")
        zeros = []
        for w in (3, 4):
            z = chip(0, MUTED)
            z.move_to([bot_pos[w][0], 0.05, 0])
            z.set_opacity(0)
            zeros.append(z)
            self.add(z)
        self.say("Now fill every slot from write to the end with zeros.")
        self.play(*[z.animate.set_opacity(1).move_to(bot_pos[3 + i])
                    for i, z in enumerate(zeros)], run_time=1.1)
        set_state("nums = [4, 1, 9, 0, 0]")
        self.wait(1.2)
        done_ring = SurroundingRectangle(
            VGroup(*written, *zeros), color=GREEN, buff=0.14,
            stroke_width=4, corner_radius=0.18)
        self.play(Create(done_ring), FadeOut(read), FadeOut(write),
                  run_time=0.55)
        self.say("Done: [4, 1, 9, 0, 0] — same list, zeros at the back.")
        self.wait(2.8)
        self.clear(head, VGroup(*chips), VGroup(*slots), VGroup(*written),
                   VGroup(*zeros), idx, row_labels, state, done_ring)

    # -- (4) edge cases -----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "All zeros, or none at all")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def mini(values, y, label, color):
            group = VGroup(*[chip(v, MUTED if v == 0 else color, 0.72)
                             for v in values]).arrange(RIGHT, buff=0.12)
            group.move_to([-1.6, y, 0])
            lab = txt(label, size=27, color=color, weight=BOLD, font=MONO)
            lab.next_to(group, RIGHT, buff=0.55)
            return group, lab

        g1, l1 = mini([0, 0, 0], 1.15, "→  [0, 0, 0]  unchanged", ORANGE)
        note1 = txt("write never moves; the fill loop rewrites zeros.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g1],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l1))
        self.say("All zeros: nothing is ever written, then zeros refill it.")
        self.wait(2.6)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.8)

        g2, l2 = mini([2, 7, 4], -0.75, "→  [2, 7, 4]  unchanged", GREEN)
        note2 = txt("write keeps up with read; every copy lands on itself.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g2],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l2))
        self.say("No zeros: write tracks read, and the fill loop never runs.")
        self.wait(2.6)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Read, write, then fill")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def moveZeroes(nums):", YELLOW, 0),
            ("write = 0", GREEN, 1),
            ("for read in range(len(nums)):", ORANGE, 1),
            ("if nums[read] != 0:", INK, 2),
            ("nums[write] = nums[read]", GREEN, 3),
            ("write += 1", GREEN, 3),
            ("for i in range(write, len(nums)):", BLUE, 1),
            ("nums[i] = 0", BLUE, 2),
            ("# nums is modified in place", MUTED, 1),
        ], height=4.1, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("write starts at zero; read walks the whole list once.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.4))
        self.wait(1.8)

        copy_box = SurroundingRectangle(VGroup(lines[3], lines[4], lines[5]),
                                        color=GREEN, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(copy_box), run_time=0.55)
        self.say("Each non-zero is copied to the write slot, then write steps.")
        self.wait(3.0)
        self.mark("09")
        fill_box = SurroundingRectangle(VGroup(lines[6], lines[7]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(copy_box, fill_box), run_time=0.55)
        self.say("Copying over old slots is safe: read has passed them already.")
        self.wait(3.0)
        self.play(FadeOut(fill_box), run_time=0.4)
        self.say("A short second loop turns the leftover tail into zeros.")
        self.wait(2.8)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "one scan, plus the zero fill", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "two indices, edited in place", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, constant extra space — no second list.")
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)

        row = VGroup(*[chip(v, MUTED if v == 0 else GREEN, 0.55)
                       for v in [4, 1, 9, 0, 0]]).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Copy the keepers forward;\nzeros fill the tail.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Copy the keepers forward; zeros fill the tail.")
        self.wait(2.6)
        end = txt("283. Move Zeroes — solved.", size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
