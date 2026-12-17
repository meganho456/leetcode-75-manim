"""547. Number of Provinces -- LeetCode 75, Batch 5 (Graphs), seq 44.

Render a draft (720p) from the folder containing this file:
    manim -qm 44-lc547_number_of_provinces.py NumberOfProvincesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 44-lc547_number_of_provinces.py NumberOfProvincesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc547_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn,
    FadeOut, FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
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
    if t.width > 12.0:
        t.scale_to_fit_width(12.0)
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


def gnode(value, color=BLUE, radius=0.42):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > radius * 1.7:
        lab.scale_to_fit_width(radius * 1.7)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def ring_at(center, color=YELLOW, radius=0.56):
    r = Circle(radius=radius, stroke_color=color, stroke_width=5)
    r.move_to(center)
    return r


def code_card(lines_spec, width=11.6, height=4.1, size=25):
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
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=44, weight=BOLD),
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
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=54, weight=BOLD)
        if title.width > 10.5:
            title.scale_to_fit_width(10.5)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=31, color=MUTED)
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
        self.say(caption)
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.4, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        if recap.width > 6.2:
            recap.scale_to_fit_width(6.2)
        recap.move_to([2.9, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)



# Own example: symmetric adjacency matrix, provinces {0,1,3,4} and {2}.
MATRIX = [[1, 1, 0, 0, 0],
          [1, 1, 0, 1, 0],
          [0, 0, 1, 0, 0],
          [0, 1, 0, 1, 1],
          [0, 0, 0, 1, 1]]
POS = {0: (1.15, 1.55), 1: (3.0, 1.85), 3: (4.85, 1.15),
       4: (5.35, -0.75), 2: (2.35, -1.15)}
EDGES = [(0, 1), (1, 3), (3, 4)]


class NumberOfProvincesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "547. Number of Provinces — solved.",
            "Count DFS launches\nfrom unvisited cities.",
            [0, 1, 3, 4, 2], [GREEN, GREEN, GREEN, GREEN, ORANGE],
            "O(n²)", "every matrix row is scanned",
            "O(n)", "visited set plus recursion",
            "Scanning the matrix is O(n²); extra space is O(n).")

    def matrix_grid(self, cx, cy, cell=0.62, matrix=MATRIX):
        """Returns (group, cells dict (i,j)->chip-ish VGroup)."""
        n = len(matrix)
        cells = {}
        grp = VGroup()
        for i in range(n):
            for j in range(n):
                v = matrix[i][j]
                c = chip(v, GREEN if v else PANEL_EDGE, cell)
                c.move_to([cx + (j - (n - 1) / 2) * (cell + 0.09),
                           cy + ((n - 1) / 2 - i) * (cell + 0.09), 0])
                cells[(i, j)] = c
                grp.add(c)
        return grp, cells

    def graph(self, pos, edges, color=BLUE, radius=0.42):
        nodes = {}
        for k, (x, y) in pos.items():
            nd = gnode(k, color, radius)
            nd.move_to([x, y, 0])
            nodes[k] = nd
        lines = {}
        for a, b in edges:
            ln = Line(nodes[a].get_center(), nodes[b].get_center(),
                      color=MUTED, stroke_width=4)
            lines[(a, b)] = ln
        return nodes, lines

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH DFS", "547.",
            "Number of Provinces",
            "Cities link directly or through others — how many groups?")
        self.say("A province is a group of cities connected through links.")
        self.wait(4.6)
        self.mark("02")
        grid, cells = self.matrix_grid(-3.9, -1.05)
        mlabel = txt("isConnected", size=27, color=YELLOW, weight=BOLD,
                     font=MONO)
        mlabel.move_to([-3.9, 0.82, 0])
        pos = {k: (x - 0.35, y - 0.7) for k, (x, y) in POS.items()}
        nodes, lines = self.graph(pos, EDGES, radius=0.4)
        self.play(FadeIn(mlabel),
                  LaggedStart(*[FadeIn(c, scale=0.7) for c in grid],
                              lag_ratio=0.03, run_time=1.0),
                  LaggedStart(*[Create(l) for l in lines.values()],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.1, run_time=0.8))
        self.say("A 1 means directly linked; the matrix mirrors itself.")
        self.wait(3.8)
        # Highlight a symmetric pair (0,1)/(1,0) and the diagonal idea.
        boxes = VGroup(*[SurroundingRectangle(cells[k], color=YELLOW,
                                             buff=0.04, stroke_width=3.5,
                                             corner_radius=0.08)
                         for k in [(0, 1), (1, 0)]])
        note = txt("isConnected[0][1] = isConnected[1][0] = 1\n"
                   "Diagonal is always 1: a city links to itself.",
                   size=26, color=MUTED)
        note.move_to([3.7, -2.5, 0])
        self.play(Create(boxes), FadeIn(note), run_time=0.8)
        self.wait(3.6)
        self.clear(badge, title_row, hook, mlabel, grid, boxes, note,
                   VGroup(*nodes.values()), VGroup(*lines.values()))

    # -- (2)+(3) intuition + flood animation -------------------------------
    def main_scene(self):
        head = header("THE IDEA", "One DFS launch per province")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        grid, cells = self.matrix_grid(-4.35, 0.15, cell=0.56)
        mlabel = txt("isConnected", size=25, color=YELLOW, weight=BOLD,
                     font=MONO)
        mlabel.move_to([-4.35, 2.05, 0])
        nodes, lines = self.graph(POS, EDGES)
        self.play(FadeIn(mlabel),
                  LaggedStart(*[FadeIn(c, scale=0.7) for c in grid],
                              lag_ratio=0.02, run_time=0.9),
                  LaggedStart(*[Create(l) for l in lines.values()],
                              lag_ratio=0.12, run_time=0.7),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.08, run_time=0.7))
        self.say("Each DFS from an unvisited city floods one whole province.")
        self.wait(6.6)

        count = txt("provinces = 0", size=32, color=YELLOW, weight=BOLD,
                    font=MONO)
        count.move_to([-4.35, -2.05, 0])
        visited_lab = txt("visited: —", size=27, color=GREEN, font=MONO)
        visited_lab.move_to([3.3, -2.05, 0])
        self.play(FadeIn(count), FadeIn(visited_lab), run_time=0.6)

        state = {"count": count, "vis": visited_lab, "seen": []}
        filled_nodes = []
        extras = []

        def set_count(n):
            new = txt(f"provinces = {n}", size=32, color=YELLOW,
                      weight=BOLD, font=MONO)
            new.move_to([-4.35, -2.05, 0])
            self.play(FadeTransform(state["count"], new), run_time=0.5)
            state["count"] = new

        def flood(city, color, caption):
            """Color a city, light its incoming edge, scan its matrix row."""
            self.say(caption)
            state["seen"].append(city)
            new_vis = txt("visited: " + " ".join(
                str(s) for s in sorted(state["seen"])),
                size=27, color=GREEN, font=MONO)
            new_vis.move_to([3.3, -2.05, 0])
            filled = gnode(city, color)
            filled.move_to(nodes[city].get_center())
            filled[0].set_fill(color, opacity=0.45)
            filled_nodes.append(filled)
            row_box = SurroundingRectangle(
                VGroup(*[cells[(city, j)] for j in range(5)]),
                color=color, buff=0.06, stroke_width=3.5, corner_radius=0.08)
            anims = [FadeTransform(nodes[city], filled),
                     FadeTransform(state["vis"], new_vis),
                     Create(row_box)]
            state["vis"] = new_vis
            extras.append(row_box)
            self.play(*anims, run_time=0.75)
            self.wait(1.5)
            self.play(FadeOut(row_box), run_time=0.4)
            extras.remove(row_box)

        def light_edge(a, b, color=GREEN):
            hot = Line(nodes[a].get_center(), nodes[b].get_center(),
                       color=color, stroke_width=7)
            dot = Dot(nodes[a].get_center(), radius=0.13, color=YELLOW)
            extras.append(hot)
            self.play(FadeIn(dot, scale=0.6), run_time=0.3)
            self.play(dot.animate.move_to(nodes[b].get_center()),
                      Create(hot), run_time=0.75)
            self.play(FadeOut(dot, scale=0.6), run_time=0.3)

        self.mark("04")
        set_count(1)
        flood(0, GREEN, "City 0 is unvisited: province one starts here.")
        light_edge(0, 1)
        flood(1, GREEN, "Row 0 links to city 1 — same province.")
        light_edge(1, 3)
        flood(3, GREEN, "City 1 links onward to city 3.")
        light_edge(3, 4)
        flood(4, GREEN, "City 3 links to city 4. The flood stops here.")
        self.wait(1.4)

        self.mark("05")
        self.say("Scanning on: city 2 is still unvisited — a new province.")
        ring = ring_at(nodes[2].get_center(), ORANGE)
        self.play(Create(ring), run_time=0.6)
        self.wait(6.8)
        set_count(2)

        self.mark("06")
        flood(2, ORANGE, "City 2 links only to itself, so it floods alone.")
        self.play(FadeOut(ring), run_time=0.4)
        done = txt("answer = 2", size=34, color=GREEN, weight=BOLD,
                   font=MONO)
        done.move_to([3.3, -1.25, 0])
        # visited label sits at -2.05; answer above it, clear of node 2 (-1.15
        # at x=2.35) by shifting right.
        done.move_to([4.9, -1.25, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("Every city visited: two provinces in total.")
        self.wait(3.4)
        self.clear(head, mlabel, grid, VGroup(*nodes.values()),
                   VGroup(*filled_nodes),
                   VGroup(*lines.values()), VGroup(*extras),
                   state["count"], state["vis"], done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "All isolated, or all connected")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        # Left: 4 isolated cities.
        pos = {i: (-5.6 + 1.35 * i, 0.75) for i in range(4)}
        nodes, lines = self.graph(pos, [], radius=0.4)
        lab = txt("only self-links (identity matrix)", size=27, color=MUTED)
        lab.move_to([-3.55, 1.95, 0])
        res = txt("4 cities  →  4 provinces", size=30, color=ORANGE,
                  weight=BOLD, font=MONO)
        res.move_to([-3.55, -0.55, 0])
        self.play(FadeIn(lab),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.15, run_time=0.9))
        for i in range(4):
            r = ring_at(nodes[i].get_center(), ORANGE, 0.52)
            self.play(Create(r), run_time=0.35)
            self.play(FadeOut(r), run_time=0.25)
        self.say("No links between cities: each city is its own province.")
        self.play(FadeIn(res, shift=UP * 0.12), run_time=0.6)
        self.wait(3.2)
        # Right: fully connected triangle.
        pos2 = {0: (2.2, 0.15), 1: (4.0, 1.35), 2: (5.8, 0.15)}
        nodes2, lines2 = self.graph(pos2, [(0, 1), (1, 2), (0, 2)],
                                    radius=0.4)
        lab2 = txt("every pair linked", size=27, color=MUTED)
        lab2.move_to([4.0, 2.15, 0])
        res2 = txt("one flood  →  1 province", size=30, color=GREEN,
                   weight=BOLD, font=MONO)
        res2.move_to([4.0, -0.95, 0])
        self.play(FadeIn(lab2),
                  LaggedStart(*[Create(l) for l in lines2.values()],
                              lag_ratio=0.15, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes2.values()],
                              lag_ratio=0.15, run_time=0.8))
        filled2 = []
        for i in range(3):
            filled = gnode(i, GREEN, 0.4)
            filled2.append(filled)
            filled.move_to(nodes2[i].get_center())
            filled[0].set_fill(GREEN, opacity=0.45)
            self.play(FadeTransform(nodes2[i], filled), run_time=0.45)
        self.say("Fully connected: one search visits all, answer one.")
        self.play(FadeIn(res2, shift=UP * 0.12), run_time=0.6)
        self.wait(3.6)
        self.clear(head, lab, res, VGroup(*nodes.values()), lab2, res2,
                   VGroup(*nodes2.values()), VGroup(*filled2),
                   VGroup(*lines2.values()))

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Count launches, flood with DFS")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def findCircleNum(isConnected):", YELLOW, 0),
            ("n = len(isConnected)", INK, 1),
            ("seen = set()", GREEN, 1),
            ("provinces = 0", ORANGE, 1),
            ("def dfs(city):", BLUE, 1),
            ("seen.add(city)", GREEN, 2),
            ("for nb, linked in enumerate(isConnected[city]):", BLUE, 2),
            ("if linked and nb not in seen:", BLUE, 3),
            ("dfs(nb)", BLUE, 4),
            ("for city in range(n):", INK, 1),
            ("if city not in seen:", ORANGE, 2),
            ("provinces += 1", ORANGE, 3),
            ("dfs(city)", BLUE, 3),
            ("return provinces", GREEN, 1),
        ], height=4.6, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("DFS marks a city, then scans its whole matrix row.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.13, run_time=2.6))
        self.wait(1.8)
        dfs_box = SurroundingRectangle(
            VGroup(lines[4], lines[5], lines[6], lines[7], lines[8]),
            color=BLUE, buff=0.05, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(dfs_box), run_time=0.55)
        self.say("Linked, unvisited neighbors get a recursive call.")
        self.wait(3.4)
        self.mark("09")
        outer_box = SurroundingRectangle(
            VGroup(lines[9], lines[10], lines[11], lines[12]), color=ORANGE,
            buff=0.05, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(dfs_box, outer_box), run_time=0.55)
        self.say("The outer loop launches DFS only from unvisited cities.")
        self.wait(3.6)
        ret_box = SurroundingRectangle(lines[13], color=GREEN, buff=0.09,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(outer_box, ret_box), run_time=0.55)
        self.say("Each launch adds exactly one province to the count.")
        self.wait(3.4)
        self.play(FadeOut(ret_box), run_time=0.4)
        self.clear(head, card, lines)
