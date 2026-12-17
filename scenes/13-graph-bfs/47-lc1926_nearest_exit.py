"""
1926. Nearest Exit from Entrance in Maze -- LeetCode 75, Batch 5
(Graphs / Heap), seq 47.

Render a draft (720p) from the folder containing this file:
    manim -qm 47-lc1926_nearest_exit.py NearestExitVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 47-lc1926_nearest_exit.py NearestExitVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1926_narration_script.md onto this render. That voice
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

MAZE = ["+++++.+", "+...+.+", "+.+.+.+", "++....+", "++.++++"]
ENTRANCE = (1, 2)
LAYERS = [[(1, 2)], [(1, 1), (1, 3)], [(2, 1), (2, 3)], [(3, 3)],
          [(3, 2), (3, 4)], [(4, 2), (3, 5)]]


def nearest_exit(maze, entrance):
    rows, cols = len(maze), len(maze[0])
    start = tuple(entrance)
    queue = deque([(*start, 0)])
    seen = {start}
    while queue:
        r, c, d = queue.popleft()
        on_edge = r in (0, rows - 1) or c in (0, cols - 1)
        if (r, c) != start and on_edge:
            return d
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and maze[nr][nc] == "." and (nr, nc) not in seen):
                seen.add((nr, nc))
                queue.append((nr, nc, d + 1))
    return -1


class NearestExitVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "1926. Nearest Exit from Entrance in Maze — solved.",
            "BFS layers: first border\ncell reached is nearest.",
            [0, 1, 2, 3, 4, 5], [YELLOW, BLUE, BLUE, BLUE, BLUE, GREEN],
            "O(R × C)", "each cell enters the queue at most once",
            "O(R × C)", "queue plus the visited set",
            "Every cell is processed once: rows times columns.")

    def build_maze(self, maze, entrance, cell=0.8, center=(-3.15, -0.25),
                   exits=()):
        rows, cols = len(maze), len(maze[0])
        cells = {}
        for r in range(rows):
            for c in range(cols):
                pos = self.cell_pos(r, c, rows, cols, cell, center)
                wall = maze[r][c] == "+"
                sq = RoundedRectangle(
                    corner_radius=0.09, width=cell * 0.92, height=cell * 0.92,
                    stroke_color=PANEL_EDGE, stroke_width=2,
                    fill_color=WALL if wall else OPEN, fill_opacity=1)
                sq.move_to(pos)
                if (r, c) == entrance:
                    sq.set_stroke(YELLOW, width=4)
                    lab = txt("E", size=30, color=YELLOW, weight=BOLD, font=MONO)
                elif wall:
                    lab = txt("+", size=26, color=MUTED, weight=BOLD, font=MONO)
                elif (r, c) in exits:
                    sq.set_stroke(GREEN, width=4)
                    lab = txt("exit", size=17, color=GREEN, weight=BOLD, font=MONO)
                else:
                    lab = txt("·", size=30, color=MUTED, font=MONO)
                lab.move_to(pos)
                cells[(r, c)] = VGroup(sq, lab)
        return cells

    def overlay(self, cells, rc, label, color, cell=0.8):
        base = cells[rc]
        sq = RoundedRectangle(corner_radius=0.09, width=cell * 0.92,
                              height=cell * 0.92, stroke_color=color,
                              stroke_width=3.5, fill_color=color,
                              fill_opacity=0.82)
        sq.move_to(base.get_center())
        lab = txt(str(label), size=30, color="#0B1020", weight=BOLD, font=MONO)
        lab.move_to(base.get_center())
        return VGroup(sq, lab)

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH BFS", "1926.",
            "Nearest Exit from Entrance in Maze",
            "Fewest steps from the entrance to any border cell?")
        self.say("Walls block you. Find the closest way out.")
        self.wait(4.7)
        self.mark("02")
        cells = self.build_maze(MAZE, ENTRANCE, cell=0.72,
                                center=(-3.3, -0.95), exits=((0, 5), (4, 2)))
        self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.08)
                                for v in cells.values()],
                              lag_ratio=0.02, run_time=1.0))
        legend = VGroup(
            txt("E  = entrance (inside)", size=27, color=YELLOW, font=MONO),
            txt("+  = wall", size=27, color=MUTED, font=MONO),
            txt("exit = open border cell", size=27, color=GREEN, font=MONO),
            txt("move up / down / left / right", size=25, color=MUTED),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        legend.move_to([3.55, -0.35, 0])
        self.play(FadeIn(legend, shift=LEFT * 0.15), run_time=0.7)
        self.say("Two exits here — but one is much closer than the other.")
        self.wait(3.4)
        path = [(1, 2), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2)]
        dots = []
        for i, rc in enumerate(path):
            ov = self.overlay(cells, rc, i, GREEN if i == 5 else BLUE, 0.72)
            dots.append(ov)
            self.play(FadeIn(ov, scale=0.7), run_time=0.42)
        answer = txt("answer = 5 steps", size=32, color=GREEN, weight=BOLD,
                     font=MONO)
        answer.move_to([3.55, -2.15, 0])
        self.play(FadeIn(answer, shift=UP * 0.15), run_time=0.6)
        self.say("Down and out the bottom: five steps. The top exit takes eight.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, VGroup(*cells.values()),
                   VGroup(*dots), legend, answer)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "BFS layers are distances")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cells = self.build_maze(MAZE, ENTRANCE, exits=((0, 5), (4, 2)))
        self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.08)
                                for v in cells.values()],
                              lag_ratio=0.02, run_time=0.9))
        card, card_t = self.side_panel("breadth-first search")
        idea = VGroup(
            txt("layer d  =  cells exactly", size=27, font=MONO),
            txt("d steps from the entrance", size=27, font=MONO),
            txt("expand one whole layer,", size=26, color=MUTED),
            txt("then the next — never jump ahead", size=26, color=MUTED),
        ).arrange(DOWN, buff=0.3)
        if idea.width > 4.85:
            idea.scale_to_fit_width(4.85)
        idea.move_to([3.55, -0.15, 0])
        self.play(FadeIn(card), FadeIn(card_t), FadeIn(idea), run_time=0.8)
        self.say("Breadth-first search visits cells in order of distance.")
        self.wait(4.2)
        self.say("So the first exit reached is automatically the nearest.")
        self.wait(3.8)
        self.play(FadeOut(idea), run_time=0.5)

        self.mark("04")
        status = self.info_text("queue: [(1, 2)]", 0.95, 27, BLUE, BOLD, MONO)
        note = self.info_text("visited = {entrance}", 0.25, 26, MUTED, None, MONO)
        self.play(FadeIn(status), FadeIn(note), run_time=0.6)
        overlays = []
        captions = [
            "Layer 0: just the entrance. It is not an exit.",
            "Layer 1: its two open neighbors, marked visited.",
            "Layer 2: expand both — a dead end and the way down.",
            "Layer 3: one cell survives the walls.",
            "Layer 4: the wavefront splits left and right.",
        ]
        for d in range(5):
            if d == 2:
                self.mark("05")
            ovs = [self.overlay(cells, rc, d, YELLOW if d == 0 else BLUE)
                   for rc in LAYERS[d]]
            overlays += ovs
            rings = []
            for rc in LAYERS[d]:
                ring = RoundedRectangle(corner_radius=0.12, width=0.86,
                                        height=0.86, stroke_color=ORANGE,
                                        stroke_width=4)
                ring.move_to(cells[rc].get_center()); rings.append(ring)
            new_status = self.info_text(
                f"layer {d}: {LAYERS[d]}", 0.95, 26, BLUE, BOLD, MONO)
            self.say(captions[d])
            self.play(*[FadeIn(o, scale=0.7) for o in ovs],
                      *[Create(r) for r in rings],
                      FadeTransform(status, new_status), run_time=0.85)
            status = new_status
            self.wait(2.7)
            self.play(*[FadeOut(r) for r in rings], run_time=0.35)

        self.mark("06")
        ovs = [self.overlay(cells, (4, 2), 5, GREEN),
               self.overlay(cells, (3, 5), 5, BLUE)]
        overlays += ovs
        ring = RoundedRectangle(corner_radius=0.12, width=0.88, height=0.88,
                                stroke_color=GREEN, stroke_width=5)
        ring.move_to(cells[(4, 2)].get_center())
        new_status = self.info_text("layer 5: border cell!", 0.95, 28,
                                    GREEN, BOLD, MONO)
        new_note = self.info_text("return 5 — stop searching", 0.25, 27,
                                  GREEN, BOLD, MONO)
        self.say("Layer 5 steps onto the bottom border: an exit. Return 5.")
        self.play(*[FadeIn(o, scale=0.7) for o in ovs], Create(ring),
                  FadeTransform(status, new_status),
                  FadeTransform(note, new_note), run_time=0.9)
        status, note = new_status, new_note
        self.wait(4.4)
        self.say("We never even explore the longer route to the top exit.")
        self.wait(3.6)
        self.clear(head, VGroup(*cells.values()), VGroup(*overlays), ring,
                   card, card_t, status, note)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Entrance on the border; no exit at all")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        maze_a = ["+.++", "+...", "++++"]
        cells_a = self.build_maze(maze_a, (0, 1), cell=0.78,
                                  center=(-3.6, 0.35), exits=((1, 3),))
        lab_a = txt("entrance on border → still must move",
                    size=26, color=YELLOW, weight=BOLD)
        lab_a.move_to([-3.6, -1.55, 0])
        ans_a = txt("answer = 3", size=30, color=GREEN, weight=BOLD, font=MONO)
        ans_a.move_to([-3.6, -2.15, 0])
        self.play(LaggedStart(*[FadeIn(v) for v in cells_a.values()],
                              lag_ratio=0.03, run_time=0.8),
                  FadeIn(lab_a))
        self.say("The entrance never counts as an exit — even on the border.")
        self.wait(3.6)
        path = [(0, 1), (1, 1), (1, 2), (1, 3)]
        dots = [self.overlay(cells_a, rc, i,
                             GREEN if i == 3 else BLUE, 0.78)
                for i, rc in enumerate(path)]
        for ov in dots:
            self.play(FadeIn(ov, scale=0.7), run_time=0.4)
        self.play(FadeIn(ans_a, shift=UP * 0.12), run_time=0.5)
        self.wait(2.6)
        maze_b = ["++++", "+..+", "++++"]
        cells_b = self.build_maze(maze_b, (1, 1), cell=0.78,
                                  center=(3.6, 0.35))
        lab_b = txt("sealed in: queue empties", size=26, color=ORANGE,
                    weight=BOLD)
        lab_b.move_to([3.6, -1.55, 0])
        ans_b = txt("answer = -1", size=30, color=RED, weight=BOLD, font=MONO)
        ans_b.move_to([3.6, -2.15, 0])
        self.play(LaggedStart(*[FadeIn(v) for v in cells_b.values()],
                              lag_ratio=0.03, run_time=0.8),
                  FadeIn(lab_b))
        self.say("No reachable border cell? The queue empties: return -1.")
        self.wait(3.4)
        self.play(FadeIn(ans_b, shift=UP * 0.12), run_time=0.5)
        self.wait(3.0)
        self.clear(head, VGroup(*cells_a.values()), VGroup(*dots), lab_a,
                   ans_a, VGroup(*cells_b.values()), lab_b, ans_b)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Queue, visited set, border test")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def nearestExit(maze, entrance):", YELLOW, 0),
            ("R, C = len(maze), len(maze[0])", INK, 1),
            ("start = tuple(entrance)", INK, 1),
            ("q = deque([(*start, 0)]); seen = {start}", BLUE, 1),
            ("while q:", INK, 1),
            ("r, c, d = q.popleft()", INK, 2),
            ("on_edge = r in (0, R-1) or c in (0, C-1)", ORANGE, 2),
            ("if (r, c) != start and on_edge: return d", GREEN, 2),
            ("for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):", INK, 2),
            ("nr, nc = r + dr, c + dc", INK, 3),
            ("if inside and maze[nr][nc] == '.' and new:", BLUE, 3),
            ("seen.add((nr, nc)); q.append((nr, nc, d+1))", BLUE, 4),
            ("return -1", RED, 1),
        ], height=4.95, size=20)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Seed the queue with the entrance at distance zero.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(2.2)
        box = SurroundingRectangle(VGroup(lines[2], lines[3]), color=BLUE,
                                   buff=0.09, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Visited is marked on enqueue, so no cell enters twice.")
        self.wait(3.6)
        box2 = SurroundingRectangle(VGroup(lines[6], lines[7]), color=GREEN,
                                    buff=0.09, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Pop in order; a non-entrance border cell returns its distance.")
        self.wait(3.8)
        self.mark("09")
        box3 = SurroundingRectangle(VGroup(lines[8], lines[9], lines[10],
                                           lines[11]), color=BLUE, buff=0.09,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box2, box3), run_time=0.55)
        self.say("Otherwise enqueue each open, unvisited neighbor, one step farther.")
        self.wait(4.0)
        box4 = SurroundingRectangle(lines[12], color=RED, buff=0.09,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box3, box4), run_time=0.55)
        self.say("Queue empty with no exit found: return minus one.")
        self.wait(3.4)
        self.clear(head, card, lines, box4)
