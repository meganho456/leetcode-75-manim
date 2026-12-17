"""
994. Rotting Oranges -- LeetCode 75, Batch 5 (Graphs / Heap), seq 48.

Render a draft (720p) from the folder containing this file:
    manim -qm 48-lc994_rotting_oranges.py RottingOrangesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 48-lc994_rotting_oranges.py RottingOrangesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc994_narration_script.md onto this render. That voice
is not Megan's voice and not a clone of it. Problem paraphrased in our own
words; example and code are our own.
"""

import os
from collections import deque

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Circle, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
)

BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"; MUTED = "#9AA7C7"; BLUE = "#4DA3FF"
ORANGE = "#FF9F43"; GREEN = "#3DDC84"; YELLOW = "#FFD166"; RED = "#FF6B6B"
WALL = "#232E4D"; OPEN = "#1B2745"
SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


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


def code_card(lines_spec, width=11.8, height=4.55, size=23):
    card = panel(width, height).move_to([0, -0.25, 0])
    lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.42
    step = (height - 0.78) / max(len(lines_spec) - 1, 1)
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
            anims.append(FadeOut(self.caption)); self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=50, weight=BOLD)
        if title.width > 10.8:
            title.scale_to_fit_width(10.8)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=30, color=MUTED)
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
        self.say(caption); self.wait(3.2)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(2.0)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(3.2)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)

    def cell_pos(self, r, c, rows, cols, cell, center):
        x = center[0] + (c - (cols - 1) / 2) * cell
        y = center[1] + ((rows - 1) / 2 - r) * cell
        return [x, y, 0]

    def side_panel(self, title):
        card = panel(5.3, 4.35).move_to([3.55, -0.2, 0])
        t = txt(title, size=25, color=YELLOW, weight=BOLD, font=MONO)
        t.move_to([3.55, 1.62, 0])
        return card, t

    def info_text(self, s, y, size=27, color=INK, weight=None, font=SANS):
        t = txt(s, size=size, color=color, weight=weight, font=font)
        if t.width > 4.9:
            t.scale_to_fit_width(4.9)
        t.move_to([3.55, y, 0])
        return t

GRID = [[2, 1, 1, 0, 1], [1, 1, 0, 1, 1], [0, 1, 1, 1, 0], [0, 1, 2, 1, 1]]
RINGS = [[(0, 0), (3, 2)],
         [(0, 1), (1, 0), (2, 2), (3, 1), (3, 3)],
         [(0, 2), (1, 1), (2, 1), (2, 3), (3, 4)],
         [(1, 3)], [(1, 4)], [(0, 4)]]
FRESH_LEFT = [13, 8, 3, 2, 1, 0]


def oranges_rotting(grid):
    grid = [row[:] for row in grid]
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):
            r, c = queue.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == 1):
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1


class RottingOrangesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "994. Rotting Oranges — solved.",
            "All sources at once;\none queue level = one minute.",
            [2, 1, 1, 0, 1], [GREEN, ORANGE, ORANGE, MUTED, ORANGE],
            "O(R × C)", "each cell changes state at most once",
            "O(R × C)", "the queue can hold a whole ring",
            "Every cell is processed once: rows times columns.")

    def orange(self, pos, kind, cell=0.92, badge=None):
        sq = RoundedRectangle(corner_radius=0.1, width=cell * 0.94,
                              height=cell * 0.94, stroke_color=PANEL_EDGE,
                              stroke_width=2, fill_color=OPEN, fill_opacity=1)
        sq.move_to(pos)
        parts = [sq]
        if kind == 0:
            lab = txt("·", size=30, color=MUTED, font=MONO)
            lab.move_to(pos); parts.append(lab)
        else:
            color = ORANGE if kind == 1 else GREEN
            circ = Circle(radius=cell * 0.34, stroke_color=color,
                          stroke_width=3.5, fill_color=color,
                          fill_opacity=0.85)
            circ.move_to(pos); parts.append(circ)
            lab = txt(str(kind), size=28, color="#0B1020", weight=BOLD,
                      font=MONO)
            lab.move_to(pos); parts.append(lab)
        if badge is not None:
            b = txt(str(badge), size=20, color=YELLOW, weight=BOLD, font=MONO)
            b.move_to([pos[0] + cell * 0.33, pos[1] + cell * 0.33, 0])
            parts.append(b)
        return VGroup(*parts)

    def build_grid(self, grid, cell=0.92, center=(-3.35, -0.25)):
        rows, cols = len(grid), len(grid[0])
        cells = {}
        for r in range(rows):
            for c in range(cols):
                pos = self.cell_pos(r, c, rows, cols, cell, center)
                cells[(r, c)] = self.orange(pos, grid[r][c], cell)
        return cells

    def rotten_overlay(self, cells, rc, minute, cell=0.92):
        pos = cells[rc].get_center()
        circ = Circle(radius=cell * 0.34, stroke_color=YELLOW,
                      stroke_width=4, fill_color=GREEN, fill_opacity=0.92)
        circ.move_to(pos)
        lab = txt("2", size=28, color="#0B1020", weight=BOLD, font=MONO)
        lab.move_to(pos)
        b = txt(str(minute), size=20, color=YELLOW, weight=BOLD, font=MONO)
        b.move_to([pos[0] + cell * 0.33, pos[1] + cell * 0.33, 0])
        return VGroup(circ, lab, b)

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH BFS", "994.",
            "Rotting Oranges",
            "Rot spreads one step per minute. When is nothing fresh?")
        self.say("Every minute, rot spreads to fresh neighbors.")
        self.wait(6.4)
        self.mark("02")
        cells = self.build_grid(GRID, cell=0.82, center=(-3.35, -0.95))
        self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.08)
                                for v in cells.values()],
                              lag_ratio=0.03, run_time=1.0))
        legend = VGroup(
            txt("2 = rotten (source)", size=28, color=GREEN, font=MONO),
            txt("1 = fresh orange", size=28, color=ORANGE, font=MONO),
            txt("0 = empty cell", size=28, color=MUTED, font=MONO),
            txt("13 fresh, 2 rotten to start", size=26, color=MUTED),
        ).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        legend.move_to([3.55, -0.35, 0])
        self.play(FadeIn(legend, shift=LEFT * 0.15), run_time=0.7)
        self.say("Two rotten oranges, thirteen fresh. Both spread at once.")
        self.wait(3.6)
        overlays = []
        for minute in range(1, 6):
            ovs = [self.rotten_overlay(cells, rc, minute, 0.82)
                   for rc in RINGS[minute]]
            overlays += ovs
            self.play(*[FadeIn(o, scale=0.7) for o in ovs], run_time=0.55)
            self.wait(0.25)
        answer = txt("answer = 5 minutes", size=32, color=GREEN, weight=BOLD,
                     font=MONO)
        answer.move_to([3.55, -2.15, 0])
        self.play(FadeIn(answer, shift=UP * 0.15), run_time=0.6)
        self.say("The top-right corner is last, at minute five.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, VGroup(*cells.values()),
                   VGroup(*overlays), legend, answer)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Multi-source BFS: all sources first")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cells = self.build_grid(GRID)
        self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.08)
                                for v in cells.values()],
                              lag_ratio=0.03, run_time=0.9))
        card, card_t = self.side_panel("multi-source BFS")
        idea = VGroup(
            txt("enqueue EVERY rotten", size=27, color=GREEN, weight=BOLD),
            txt("orange before minute 1", size=27),
            txt("rings then spread from", size=26, color=MUTED),
            txt("all sources simultaneously", size=26, color=MUTED),
        ).arrange(DOWN, buff=0.3)
        if idea.width > 4.85:
            idea.scale_to_fit_width(4.85)
        idea.move_to([3.55, -0.15, 0])
        rings = []
        for rc in RINGS[0]:
            ring = Circle(radius=0.46, stroke_color=YELLOW, stroke_width=4.5)
            ring.move_to(cells[rc].get_center()); rings.append(ring)
        self.play(FadeIn(card), FadeIn(card_t), FadeIn(idea),
                  *[Create(r) for r in rings], run_time=0.8)
        self.say("Seed the queue with every rotten orange — not just one.")
        self.wait(4.2)
        self.say("That is what makes the minutes come out right.")
        self.wait(3.6)
        self.play(FadeOut(idea), *[FadeOut(r) for r in rings], run_time=0.5)

        self.mark("04")
        minute_t = self.info_text("minute 0", 1.0, 32, YELLOW, BOLD, MONO)
        fresh_t = self.info_text("fresh = 13", 0.3, 30, ORANGE, BOLD, MONO)
        queue_t = self.info_text("queue: 2 sources", -0.4, 26, BLUE, None, MONO)
        self.play(FadeIn(minute_t), FadeIn(fresh_t), FadeIn(queue_t),
                  run_time=0.6)
        self.say("Minute zero: two sources, thirteen fresh.")
        self.wait(3.2)
        overlays = []
        captions = [
            "Minute 1: five neighbors rot. Fresh drops to eight.",
            "Minute 2: five more. Only three fresh remain.",
            "Minute 3: the ring reaches the right-hand cluster.",
            "Minute 4: one fresh orange left, in the corner column.",
        ]
        for minute in range(1, 5):
            if minute == 2:
                self.mark("05")
            ovs = [self.rotten_overlay(cells, rc, minute)
                   for rc in RINGS[minute]]
            overlays += ovs
            new_m = self.info_text(f"minute {minute}", 1.0, 32, YELLOW,
                                   BOLD, MONO)
            new_f = self.info_text(f"fresh = {FRESH_LEFT[minute]}", 0.3, 30,
                                   ORANGE, BOLD, MONO)
            new_q = self.info_text(
                f"queue level: {len(RINGS[minute])} cell(s)", -0.4, 26,
                BLUE, None, MONO)
            self.say(captions[minute - 1])
            self.play(*[FadeIn(o, scale=0.7) for o in ovs],
                      FadeTransform(minute_t, new_m),
                      FadeTransform(fresh_t, new_f),
                      FadeTransform(queue_t, new_q), run_time=0.9)
            minute_t, fresh_t, queue_t = new_m, new_f, new_q
            self.wait(3.0)

        self.mark("06")
        ovs = [self.rotten_overlay(cells, rc, 5) for rc in RINGS[5]]
        overlays += ovs
        new_m = self.info_text("minute 5", 1.0, 32, YELLOW, BOLD, MONO)
        new_f = self.info_text("fresh = 0", 0.3, 30, GREEN, BOLD, MONO)
        new_q = self.info_text("return 5", -0.4, 28, GREEN, BOLD, MONO)
        self.say("Minute 5: the last corner rots. Fresh is zero — return 5.")
        self.play(*[FadeIn(o, scale=0.7) for o in ovs],
                  FadeTransform(minute_t, new_m),
                  FadeTransform(fresh_t, new_f),
                  FadeTransform(queue_t, new_q), run_time=0.9)
        minute_t, fresh_t, queue_t = new_m, new_f, new_q
        self.wait(4.4)
        self.say("One whole queue level per minute — never one orange.")
        self.wait(3.6)
        self.clear(head, VGroup(*cells.values()), VGroup(*overlays),
                   card, card_t, minute_t, fresh_t, queue_t)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Unreachable fresh; nothing fresh")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        grid_a = [[2, 1, 0], [1, 1, 0], [0, 0, 1]]
        cells_a = self.build_grid(grid_a, cell=0.85, center=(-3.6, 0.35))
        lab_a = txt("fresh orange cut off by empties", size=26,
                    color=ORANGE, weight=BOLD)
        lab_a.move_to([-3.6, -1.55, 0])
        ans_a = txt("answer = -1", size=30, color=RED, weight=BOLD, font=MONO)
        ans_a.move_to([-3.6, -2.15, 0])
        self.play(LaggedStart(*[FadeIn(v) for v in cells_a.values()],
                              lag_ratio=0.03, run_time=0.8), FadeIn(lab_a))
        self.say("If fresh remains when the queue empties, it is unreachable.")
        self.wait(3.6)
        ovs = [self.rotten_overlay(cells_a, rc, 1, 0.85)
               for rc in [(0, 1), (1, 0)]]
        ovs += [self.rotten_overlay(cells_a, (1, 1), 2, 0.85)]
        for ov in ovs:
            self.play(FadeIn(ov, scale=0.7), run_time=0.45)
        ring = Circle(radius=0.44, stroke_color=RED, stroke_width=4.5)
        ring.move_to(cells_a[(2, 2)].get_center())
        self.play(Create(ring), FadeIn(ans_a, shift=UP * 0.12), run_time=0.6)
        self.wait(3.0)
        grid_b = [[2, 0], [0, 2]]
        cells_b = self.build_grid(grid_b, cell=0.85, center=(3.6, 0.35))
        lab_b = txt("no fresh oranges at all", size=26, color=GREEN,
                    weight=BOLD)
        lab_b.move_to([3.6, -1.55, 0])
        ans_b = txt("answer = 0", size=30, color=GREEN, weight=BOLD, font=MONO)
        ans_b.move_to([3.6, -2.15, 0])
        self.play(LaggedStart(*[FadeIn(v) for v in cells_b.values()],
                              lag_ratio=0.03, run_time=0.8), FadeIn(lab_b))
        self.say("And with nothing fresh to begin with, the answer is zero.")
        self.wait(3.4)
        self.play(FadeIn(ans_b, shift=UP * 0.12), run_time=0.5)
        self.wait(3.0)
        self.clear(head, VGroup(*cells_a.values()), VGroup(*ovs), ring,
                   lab_a, ans_a, VGroup(*cells_b.values()), lab_b, ans_b)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Scan, then level by level")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def orangesRotting(grid):", YELLOW, 0),
            ("R, C = len(grid), len(grid[0])", INK, 1),
            ("q = deque(); fresh = 0", BLUE, 1),
            ("for each cell:", INK, 1),
            ("if grid[r][c] == 2: q.append((r, c))", GREEN, 2),
            ("elif grid[r][c] == 1: fresh += 1", ORANGE, 2),
            ("minutes = 0", INK, 1),
            ("while q and fresh:", INK, 1),
            ("for _ in range(len(q)):   # one minute", YELLOW, 2),
            ("r, c = q.popleft()", INK, 3),
            ("for each neighbor inside the grid:", INK, 3),
            ("if grid[nr][nc] == 1:", ORANGE, 4),
            ("grid[nr][nc] = 2; fresh -= 1; q.append((nr, nc))", BLUE, 5),
            ("minutes += 1", YELLOW, 2),
            ("return minutes if fresh == 0 else -1", GREEN, 1),
        ], height=5.0, size=19)
        self.play(FadeIn(card), run_time=0.5)
        self.say("First scan: enqueue the rotten, count the fresh.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.4))
        self.wait(2.2)
        box = SurroundingRectangle(VGroup(lines[2], lines[3], lines[4],
                                          lines[5]), color=BLUE, buff=0.09,
                                   stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Every source goes in before the clock starts.")
        self.wait(3.6)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[7], lines[8], lines[13]),
                                    color=YELLOW, buff=0.09, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Snapshot the queue size: that whole level is one minute.")
        self.wait(3.8)
        box3 = SurroundingRectangle(VGroup(lines[11], lines[12]), color=ORANGE,
                                    buff=0.09, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box2, box3), run_time=0.55)
        self.say("Rot fresh neighbors, count them down, enqueue them.")
        self.wait(3.6)
        box4 = SurroundingRectangle(lines[14], color=GREEN, buff=0.09,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box3, box4), run_time=0.55)
        self.say("Fresh left over means unreachable: minus one.")
        self.wait(3.4)
        self.clear(head, card, lines, box4)
