"""
605. Can Place Flowers -- LeetCode 75 Manim series, Batch 1 (Array / String).

Render a draft (720p) from the folder containing this file:
    manim -qm 04-lc605_can_place_flowers.py CanPlaceFlowersVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 04-lc605_can_place_flowers.py CanPlaceFlowersVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the placeholder narration segments listed in
lc605_narration_script.md onto this render.
"""

import math

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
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


def flower(petal=ORANGE, scale=1.0):
    """Simple five-petal flower icon, centred on the origin."""
    parts = []
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        p = Circle(radius=0.13, stroke_width=0, fill_color=petal,
                   fill_opacity=1)
        p.move_to([0.17 * math.cos(a), 0.17 * math.sin(a), 0])
        parts.append(p)
    centre = Circle(radius=0.11, stroke_width=0, fill_color=YELLOW,
                    fill_opacity=1)
    stem = Line([0, -0.12, 0], [0, -0.42, 0], color=GREEN, stroke_width=5)
    g = VGroup(stem, *parts, centre)
    g.scale(scale)
    return g


def plot(value, x, y=0.35):
    """One flowerbed plot: soil box, flower if value==1, 0/1 label."""
    box = RoundedRectangle(corner_radius=0.14, width=1.08, height=1.5,
                           stroke_color=BLUE if value == 0 else ORANGE,
                           stroke_width=3,
                           fill_color=BLUE if value == 0 else ORANGE,
                           fill_opacity=0.13)
    box.move_to([x, y, 0])
    soil = Line([x - 0.38, y - 0.42, 0], [x + 0.38, y - 0.42, 0],
                color=MUTED, stroke_width=3)
    num = txt(str(value), size=28, color=BLUE if value == 0 else ORANGE,
              weight=BOLD, font=MONO)
    num.move_to([x, y - 0.62, 0])
    g = VGroup(box, soil, num)
    if value == 1:
        f = flower(ORANGE)
        f.move_to([x, y + 0.28, 0])
        g.add(f)
    else:
        dot = Circle(radius=0.07, stroke_width=0, fill_color=MUTED,
                     fill_opacity=0.55)
        dot.move_to([x, y + 0.18, 0])
        g.add(dot)
    return g


def make_bed(values, y=0.35):
    plots = VGroup()
    for i, v in enumerate(values):
        plots.add(plot(v, -2.5 + i * 1.25, y))
    idx = VGroup()
    for i in range(len(values)):
        t = txt(f"i={i}", size=21, color=MUTED, font=MONO)
        t.move_to([-2.5 + i * 1.25, y - 1.12, 0])
        idx.add(t)
    return plots, idx


def pointer(label, color):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


def ring(obj, color, buff=0.07):
    return SurroundingRectangle(obj, color=color, buff=buff, stroke_width=5,
                                corner_radius=0.16)


class CanPlaceFlowersVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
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

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   ARRAY / STRING",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("605.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Can Place Flowers", size=58, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("New flowers need breathing room on both sides.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(10.6, 2.3).move_to([0, -0.1, 0])
        bed, _ = make_bed([1, 0, 0, 0, 1], y=-0.02)
        bed.scale(0.8).move_to([-2.7, -0.02, 0])
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0.05, -0.02, 0])
        verdict = txt("n = 1  →  True", size=38, color=GREEN, weight=BOLD,
                      font=MONO)
        verdict.move_to([2.85, -0.02, 0])
        labels = txt("flowerbed = [1, 0, 0, 0, 1]      1 = flower,  0 = empty",
                     size=24, color=MUTED, font=MONO)
        labels.move_to([0, -1.62, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Can we plant n new flowers without crowding any neighbour?")
        self.wait(2.2)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in bed],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(arrow), FadeIn(verdict, shift=LEFT * 0.15),
                  FadeIn(labels))
        self.say("One flower fits in the middle plot. We will see why.")
        self.wait(2.6)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("A flower may not sit directly beside another flower.",
                size=29),
            txt("Can we add n flowers while keeping that spacing?", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.35, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("That spacing rule is the whole problem. Let's scan the bed.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, bed, arrow, verdict,
                   labels, problem)

    # -- (2)+(3) intuition and main scan ----------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Scan once, plant greedily")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        bed, idx = make_bed([1, 0, 0, 0, 1], y=0.55)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in bed],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(idx))
        self.say("Walk left to right. At each plot, check both neighbours.")
        self.wait(2.4)

        count = txt("planted = 0   /   n = 1", size=30, color=GREEN,
                    weight=BOLD, font=MONO)
        count.move_to([0, 1.95, 0])
        ptr = pointer("i", YELLOW)
        ptr.next_to(bed[0], DOWN, buff=0.55)
        self.play(FadeIn(count, shift=DOWN * 0.15),
                  FadeIn(ptr, shift=UP * 0.15), run_time=0.6)
        self.say("Planting early can never hurt: it only blocks its neighbours.")
        self.wait(2.6)

        status = txt(" ", size=29, color=MUTED)
        status.move_to([0, -1.85, 0])
        status_shown = [False]

        def set_status(text, color=MUTED):
            nonlocal status
            new = txt(text, size=29, color=color, weight=BOLD)
            new.move_to([0, -1.85, 0])
            if not status_shown[0]:
                status_shown[0] = True
                self.play(FadeIn(new), run_time=0.35)
            else:
                self.play(FadeTransform(status, new), run_time=0.35)
            status = new

        # i = 0 : occupied
        r0 = ring(bed[0], RED)
        self.say("i = 0 already holds a flower, so we move on.")
        self.play(Create(r0), run_time=0.4)
        set_status("i = 0: occupied — skip", RED)
        self.wait(2.0)
        # i = 1 : left neighbour occupied
        self.play(ptr.animate.next_to(bed[1], DOWN, buff=0.55),
                  FadeOut(r0), run_time=0.5)
        r_cur, r_left = ring(bed[1], YELLOW), ring(bed[0], RED)
        self.say("i = 1 is empty, but its left neighbour has a flower.")
        self.play(Create(r_cur), Create(r_left), run_time=0.45)
        set_status("i = 1: left neighbour occupied — blocked", RED)
        self.wait(2.4)
        # i = 2 : both neighbours empty -> plant
        self.play(ptr.animate.next_to(bed[2], DOWN, buff=0.55),
                  FadeOut(r_cur), FadeOut(r_left), run_time=0.5)
        r_cur = ring(bed[2], YELLOW)
        r_l, r_r = ring(bed[1], GREEN), ring(bed[3], GREEN)
        self.say("i = 2 is empty, and both neighbours are empty too.")
        self.play(Create(r_cur), Create(r_l), Create(r_r), run_time=0.45)
        set_status("i = 2: empty, left empty, right empty — plant!", GREEN)
        self.wait(2.2)

        new_flower = flower(GREEN, scale=1.15)
        new_flower.move_to([0, 2.6, 0])
        self.add(new_flower)
        self.play(new_flower.animate.move_to([0, 0.83, 0]).scale(0.9),
                  run_time=0.9)
        one = txt("1", size=28, color=GREEN, weight=BOLD, font=MONO)
        one.move_to([0, -0.07, 0])
        self.play(FadeIn(one, scale=1.4), run_time=0.4)
        new_count = txt("planted = 1   /   n = 1", size=30, color=GREEN,
                        weight=BOLD, font=MONO)
        new_count.move_to(count.get_center())
        self.play(FadeTransform(count, new_count), run_time=0.4)
        count = new_count
        self.say("Plant it. Its neighbours are now blocked, as they should be.")
        crosses = VGroup(txt("✕", size=40, color=RED, weight=BOLD),
                         txt("✕", size=40, color=RED, weight=BOLD))
        crosses[0].move_to(bed[1].get_center() + UP * 0.2)
        crosses[1].move_to(bed[3].get_center() + UP * 0.2)
        self.play(FadeOut(r_cur), FadeOut(r_l), FadeOut(r_r),
                  FadeIn(crosses, scale=1.3), run_time=0.55)
        set_status("planted reaches n — stop early and return True", GREEN)
        self.wait(2.8)
        self.say("We already have our one flower, so the answer is True.")
        self.wait(2.6)
        self.clear(head, bed, idx, count, ptr, status, new_flower, one,
                   crosses)

    # -- (4) edge case: the ends of the bed -------------------------------
    def edge_scene(self):
        head = header("EDGE CASE", "The ends have only one neighbour")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        bed, idx = make_bed([0, 0, 1, 0, 0], y=0.55)
        ghost_l = RoundedRectangle(corner_radius=0.14, width=1.08, height=1.5,
                                   stroke_color=MUTED, stroke_width=2,
                                   stroke_opacity=0.4, fill_opacity=0)
        ghost_l.move_to([-3.75, 0.55, 0])
        ghost_r = ghost_l.copy().move_to([3.75, 0.55, 0])
        gl = txt("no plot\n= empty", size=20, color=MUTED)
        gl.move_to(ghost_l.get_center())
        gr = txt("no plot\n= empty", size=20, color=MUTED)
        gr.move_to(ghost_r.get_center())
        ghosts = VGroup(ghost_l, ghost_r, gl, gr)
        count = txt("planted = 0   /   n = 2", size=30, color=GREEN,
                    weight=BOLD, font=MONO)
        count.move_to([0, 1.95, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in bed],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(idx), FadeIn(ghosts), FadeIn(count))
        self.say("Now [0, 0, 1, 0, 0] with n = 2. A missing neighbour is empty.")
        self.wait(2.8)

        ptr = pointer("i", YELLOW)
        ptr.next_to(bed[0], DOWN, buff=0.55)
        self.play(FadeIn(ptr, shift=UP * 0.15), run_time=0.45)
        planted_flowers = VGroup()
        ones = VGroup()

        def plant_at(i, planted):
            nonlocal count
            f = flower(GREEN, scale=1.15)
            x = -2.5 + i * 1.25
            f.move_to([x, 2.6, 0])
            self.add(f)
            self.play(f.animate.move_to([x, 0.83, 0]).scale(0.9),
                      run_time=0.75)
            planted_flowers.add(f)
            one = txt("1", size=28, color=GREEN, weight=BOLD, font=MONO)
            one.move_to([x, -0.07, 0])
            ones.add(one)
            new_count = txt(f"planted = {planted}   /   n = 2", size=30,
                            color=GREEN, weight=BOLD, font=MONO)
            new_count.move_to(count.get_center())
            self.play(FadeIn(one, scale=1.4),
                      FadeTransform(count, new_count), run_time=0.4)
            count = new_count

        # i=0 plant (no left neighbour), i=1 blocked, i=2 occupied,
        # i=3 blocked by right flower, i=4 plant (no right neighbour)
        r = VGroup(ring(ghost_l, GREEN), ring(bed[0], YELLOW),
                   ring(bed[1], GREEN))
        self.say("i = 0: no left plot, right plot empty — plant at the end.")
        self.play(Create(r), run_time=0.45)
        self.wait(1.2)
        self.play(FadeOut(r), run_time=0.3)
        plant_at(0, 1)
        self.wait(1.0)

        steps = [(1, "i = 1 is now blocked by the flower we just planted."),
                 (2, "i = 2 already holds a flower."),
                 (3, "i = 3 is blocked by the flower on its right.")]
        for i, caption in steps:
            self.play(ptr.animate.next_to(bed[i], DOWN, buff=0.55),
                      run_time=0.45)
            rr = ring(bed[i], RED)
            self.say(caption)
            self.play(Create(rr), run_time=0.35)
            self.wait(1.5)
            self.play(FadeOut(rr), run_time=0.3)

        self.play(ptr.animate.next_to(bed[4], DOWN, buff=0.55), run_time=0.45)
        r = VGroup(ring(bed[3], GREEN), ring(bed[4], YELLOW),
                   ring(ghost_r, GREEN))
        self.say("i = 4 mirrors the start: no right plot, so plant there too.")
        self.play(Create(r), run_time=0.45)
        self.wait(1.2)
        self.play(FadeOut(r), run_time=0.3)
        plant_at(4, 2)
        done = txt("[0, 0, 1, 0, 0], n = 2  →  True", size=34, color=GREEN,
                   weight=BOLD, font=MONO)
        done.move_to([0, -1.95, 0])
        self.play(FadeIn(done, shift=UP * 0.15), FadeOut(ptr), run_time=0.55)
        self.say("Both ends planted, spacing respected: True again.")
        self.wait(2.8)
        self.clear(head, bed, idx, ghosts, count, planted_flowers, ones, done)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Greedy scan in Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 4.15).move_to([0, -0.15, 0])
        lines_spec = [
            ("def canPlaceFlowers(flowerbed, n):", YELLOW, 0),
            ("if n == 0:", INK, 1),
            ("return True", INK, 2),
            ("planted = 0", INK, 1),
            ("for i in range(len(flowerbed)):", INK, 1),
            ("left_empty = i == 0 or flowerbed[i - 1] == 0", BLUE, 2),
            ("right_empty = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0",
             ORANGE, 2),
            ("if flowerbed[i] == 0 and left_empty and right_empty:", GREEN, 2),
            ("flowerbed[i] = 1;  planted += 1", GREEN, 3),
            ("if planted >= n:  return True", INK, 3),
            ("return planted >= n", INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.72
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=23, color=color, font=MONO)
            if line.width > 11.2:
                line.scale_to_fit_width(11.2)
            line.move_to([0, top_y - k * 0.37, 0])
            line.shift(RIGHT * (-5.75 + indent * 0.42 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("The code is the scan we just watched, line for line.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.6)

        neigh = SurroundingRectangle(VGroup(lines[5], lines[6]), color=YELLOW,
                                     buff=0.1, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(Create(neigh), run_time=0.55)
        self.say("The i == 0 and last-index checks handle the two ends.")
        self.wait(2.8)
        plant = SurroundingRectangle(VGroup(lines[7], lines[8]),
                                     color=GREEN, buff=0.1, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(FadeTransform(neigh, plant), run_time=0.55)
        self.say("Empty plot, empty neighbours: mark it 1 so later plots see it.")
        self.wait(2.8)
        early = SurroundingRectangle(lines[9],
                                     color=BLUE, buff=0.1, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(FadeTransform(plant, early), run_time=0.55)
        self.say("Reach n flowers and we can return True immediately.")
        self.wait(2.6)
        self.play(FadeOut(early), run_time=0.4)
        self.say("Otherwise, the final return reports whether we planted enough.")
        self.wait(2.4)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=23, color=MUTED)).arrange(DOWN,
                                                                    buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n)", "one pass over the flowerbed",
                              BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "a counter; input updated in place",
                               ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass, constant extra space — but note we mutate the input.")
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(2.2)

        bed, _ = make_bed([1, 0, 1, 0, 1], y=-1.35)
        bed.scale(0.62).move_to([-3.75, -1.35, 0])
        recap = txt("Plant greedily whenever both neighbours are empty.",
                    size=28, color=GREEN, weight=BOLD)
        if recap.width > 7.6:
            recap.scale_to_fit_width(7.6)
        recap.move_to([2.15, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.12) for p in bed],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Plant greedily whenever both neighbours are empty.")
        self.wait(3.0)
        end = txt("605. Can Place Flowers — solved.", size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, time_card, space_card, bed, recap, end, run_time=0.9)
        self.wait(0.4)
