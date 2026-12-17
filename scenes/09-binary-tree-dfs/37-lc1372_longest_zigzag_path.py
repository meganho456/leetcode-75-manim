"""1372. Longest ZigZag Path in a Binary Tree -- LeetCode 75, Batch 4 (Trees).

Render a draft (720p) from the folder containing this file:
    manim -qm 37-lc1372_longest_zigzag_path.py LongestZigZagVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 37-lc1372_longest_zigzag_path.py LongestZigZagVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1372_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os
from manim import (BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create,
                   FadeIn, FadeOut, FadeTransform, LaggedStart, Line,
                   RoundedRectangle, Scene, SurroundingRectangle, Text,
                   Triangle, VGroup, Write)

BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"; MUTED = "#9AA7C7"; BLUE = "#4DA3FF"
ORANGE = "#FF9F43"; GREEN = "#3DDC84"; YELLOW = "#FFD166"; RED = "#FF6B6B"
SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"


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
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def tnode(value, color=BLUE, radius=0.38):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.18)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > radius * 1.5:
        lab.scale_to_fit_width(radius * 1.5)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def code_card(lines_spec, width=11.9, height=4.15, size=24):
    card = panel(width, height).move_to([0, -0.25, 0])
    lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.42
    step = (height - 0.78) / max(len(lines_spec) - 1, 1)
    for k, (s, color, indent) in enumerate(lines_spec):
        line = txt(s, size=size, color=color, font=MONO)
        if line.width > width - 1.0:
            line.scale_to_fit_width(width - 1.0)
        line.move_to([0, top_y - k * step, 0])
        line.shift(RIGHT * (-(width / 2 - 0.45) + indent * 0.42
                            + line.width / 2))
        lines.add(line)
    return card, lines


def cost_card(title, big, note, color):
    card = panel(5.55, 2.25)
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD), note_t).arrange(DOWN, buff=0.2)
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
        if title.width > 10.2:
            title.scale_to_fit_width(10.2)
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

    def make_tree(self, pos, edges, colors=None, radius=0.38):
        colors = colors or {}
        elines = {}
        for a, b in edges:
            elines[(a, b)] = Line([pos[a][0], pos[a][1], 0],
                                  [pos[b][0], pos[b][1], 0],
                                  color=MUTED, stroke_width=3.5)
        nodes = {}
        for v, (x, y) in pos.items():
            nd = tnode(v, colors.get(v, BLUE), radius)
            nd.move_to([x, y, 0]); nodes[v] = nd
        return nodes, elines

    def show_tree(self, nodes, elines, order):
        self.play(LaggedStart(*[Create(elines[e]) for e in elines],
                              lag_ratio=0.06, run_time=0.9),
                  LaggedStart(*[FadeIn(nodes[v], shift=UP * 0.12) for v in order],
                              lag_ratio=0.07, run_time=0.9))

    def ring_at(self, pos, v, color=YELLOW, radius=0.5):
        r = Circle(radius=radius, stroke_color=color, stroke_width=5)
        r.move_to([pos[v][0], pos[v][1], 0])
        return r

    def hl_edge(self, pos, a, b, color=GREEN, width=8):
        return Line([pos[a][0], pos[a][1], 0], [pos[b][0], pos[b][1], 0],
                    color=color, stroke_width=width)

    def dir_label(self, pos, a, b, label, color, dx=0.0, dy=0.0):
        mx = (pos[a][0] + pos[b][0]) / 2 + dx
        my = (pos[a][1] + pos[b][1]) / 2 + dy
        t = txt(label, size=24, color=color, weight=BOLD, font=MONO)
        bg = RoundedRectangle(corner_radius=0.09, width=t.width + 0.18,
                              height=0.42, stroke_width=0,
                              fill_color=BG, fill_opacity=0.92)
        bg.move_to([mx, my, 0]); t.move_to([mx, my, 0])
        return VGroup(bg, t)

    def wrap_up(self, end_text, recap_text, row_values, row_colors,
                space_note, time_note="each node visited once by the DFS"):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)", time_note, BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(h)", space_note, ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time: one depth-first pass touches every node once.")
        self.wait(3.4)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Space is the recursion stack: the tree height, h.")
        self.wait(3.2)
        row = VGroup(*[chip(v, c) for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.12)
        row.move_to([-3.4, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        if recap.width > 6.2:
            recap.scale_to_fit_width(6.2)
        recap.move_to([3.1, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(3.0)
        end = txt(end_text, size=30, color=MUTED)
        if end.width > 12.2:
            end.scale_to_fit_width(12.2)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)


POS = {1: (-1.6, 1.65), 3: (-3.6, 0.85), 2: (0.4, 0.85),
       6: (-4.6, 0.05), 7: (-2.6, 0.05), 4: (-0.6, 0.05), 5: (1.4, 0.05),
       8: (0.9, -0.75), 9: (1.9, -0.75), 10: (1.4, -1.55), 11: (0.9, -2.35)}
EDGES = [(1, 3), (1, 2), (3, 6), (3, 7), (2, 4), (2, 5),
         (5, 8), (5, 9), (8, 10), (10, 11)]
ORDER = [1, 3, 2, 6, 7, 4, 5, 8, 9, 10, 11]


class LongestZigZagVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("1372. Longest ZigZag Path in a Binary Tree — solved.",
                     "Alternate to extend;\nrepeat to restart at one.",
                     ["R", "L", "R", "L"], [GREEN, ORANGE, GREEN, ORANGE],
                     "recursion depth = height h; skewed tree O(n)")

    def side_panel(self, last, streak, best):
        card = panel(3.7, 3.1).move_to([4.55, 0.15, 0])
        rows = VGroup(
            txt("DFS STATE", size=24, color=YELLOW, weight=BOLD),
            txt(f"last move:  {last}", size=27, color=BLUE, font=MONO),
            txt(f"streak:     {streak}", size=27, color=GREEN, font=MONO),
            txt(f"best:       {best}", size=27, color=ORANGE, font=MONO),
            txt("streak counts EDGES", size=22, color=MUTED),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        rows.move_to(card.get_center())
        return VGroup(card, rows)

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE DFS", "1372.",
            "Longest ZigZag Path in a Binary Tree",
            "Left, right, left, right — how long can the zigzag run?")
        self.say("Find the longest downward path that keeps alternating "
                 "left and right.")
        self.wait(4.8)
        self.mark("02")
        pos = {v: (x - 1.7, y - 1.15) for v, (x, y) in POS.items()}
        nodes, elines = self.make_tree(pos, EDGES, radius=0.34)
        self.show_tree(nodes, elines, ORDER)
        path = [(2, 5), (5, 8), (8, 10), (10, 11)]
        hls = [self.hl_edge(pos, a, b) for a, b in path]
        labels = [self.dir_label(pos, 2, 5, "R", GREEN, dx=0.32),
                  self.dir_label(pos, 5, 8, "L", ORANGE, dx=-0.34),
                  self.dir_label(pos, 8, 10, "R", GREEN, dx=0.36),
                  self.dir_label(pos, 10, 11, "L", ORANGE, dx=-0.36)]
        ans = VGroup(
            txt("best path: 2 → 5 → 8 → 10 → 11", size=27, color=GREEN,
                weight=BOLD, font=MONO),
            txt("5 nodes, but the answer is 4 — it counts EDGES",
                size=26, color=YELLOW, weight=BOLD),
            txt("and it does not start at the root", size=25, color=MUTED),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        ans.scale_to_fit_width(5.6)
        ans.move_to([3.55, -0.85, 0])
        self.play(LaggedStart(*[Create(h) for h in hls], lag_ratio=0.2,
                              run_time=1.1),
                  LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.2,
                              run_time=1.1))
        self.play(FadeIn(ans, shift=LEFT * 0.15), run_time=0.7)
        self.say("Here the best run is right, left, right, left: four edges, "
                 "five nodes.")
        self.wait(6.2)
        self.clear(badge, title_row, hook, VGroup(*nodes.values()),
                   VGroup(*elines.values()), VGroup(*hls), VGroup(*labels), ans)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Carry the last direction and the streak")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, elines = self.make_tree(POS, EDGES)
        self.show_tree(nodes, elines, ORDER)
        state = self.side_panel("—", 0, 0)
        self.play(FadeIn(state, shift=LEFT * 0.15), run_time=0.6)
        self.say("Depth-first search carries two things down: the direction "
                 "we just took, and the streak.")
        self.wait(3.6)
        rule = VGroup(
            txt("alternate  →  streak + 1", size=23, color=GREEN,
                weight=BOLD, font=MONO),
            txt("repeat     →  restart at 1", size=23, color=RED,
                weight=BOLD, font=MONO),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rule.move_to([4.45, -2.15, 0])
        self.play(FadeIn(rule, shift=UP * 0.12), run_time=0.6)
        self.say("Turn the other way and the streak grows. Repeat a "
                 "direction and it restarts at one.")
        self.wait(3.8)

        ring = self.ring_at(POS, 1)
        self.play(Create(ring), run_time=0.5)

        def step(a, b, label, color, last, streak, best, caption, dx=0.34):
            hl = self.hl_edge(POS, a, b, color)
            lab = self.dir_label(POS, a, b, label, color, dx=dx)
            new_state = self.side_panel(last, streak, best)
            self.say(caption)
            self.play(Create(hl), FadeIn(lab),
                      ring.animate.move_to([POS[b][0], POS[b][1], 0]),
                      FadeTransform(state, new_state), run_time=0.95)
            self.wait(4.4)
            return hl, lab, new_state

        self.mark("04")
        h1, l1, state = step(1, 2, "R", BLUE, "R", 1, 1,
                             "Root to node two is a right move: streak one, "
                             "best one.")
        h2, l2, state = step(2, 5, "R", RED, "R", 1, 1,
                             "Right again to node five. Same direction, so "
                             "the streak restarts at one.")
        self.mark("05")
        h3, l3, state = step(5, 8, "L", ORANGE, "L", 2, 2,
                             "Now left to node eight. Alternating: streak "
                             "two, a new best.", dx=-0.36)
        h4, l4, state = step(8, 10, "R", GREEN, "R", 3, 3,
                             "Right to node ten: streak three. The zigzag "
                             "is building below the root.")
        self.mark("06")
        h5, l5, state = step(10, 11, "L", ORANGE, "L", 4, 4,
                             "Left to node eleven: streak four. That is the "
                             "answer — four edges.", dx=-0.36)
        # flash the other branches: explored, but shorter
        others = [self.hl_edge(POS, a, b, MUTED, 5)
                  for a, b in [(1, 3), (3, 6), (3, 7), (2, 4), (5, 9)]]
        self.play(LaggedStart(*[Create(o) for o in others], lag_ratio=0.12,
                              run_time=0.9))
        self.say("Every other branch is explored too — none of them beats "
                 "four.")
        self.wait(3.6)
        best_ring = SurroundingRectangle(
            VGroup(nodes[2], nodes[5], nodes[8], nodes[10], nodes[11]),
            color=GREEN, buff=0.22, stroke_width=4, corner_radius=0.2)
        self.play(Create(best_ring), FadeOut(VGroup(*others)), run_time=0.7)
        self.say("Best path highlighted: it starts at node two, not the root.")
        self.wait(3.4)
        self.clear(head, VGroup(*nodes.values()), VGroup(*elines.values()),
                   state, rule, ring, best_ring,
                   VGroup(h1, h2, h3, h4, h5), VGroup(l1, l2, l3, l4, l5))

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "One node, a straight chain")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        single = tnode(7, BLUE, 0.42); single.move_to([-4.3, 0.95, 0])
        t1 = VGroup(txt("single node", size=27, color=BLUE, weight=BOLD),
                    txt("→  answer 0  (no edges at all)", size=27,
                        color=GREEN, weight=BOLD)).arrange(DOWN, buff=0.18,
                                                           aligned_edge=LEFT)
        t1.move_to([-1.15, 0.95, 0])
        self.play(FadeIn(single, shift=UP * 0.12), FadeIn(t1), run_time=0.8)
        self.say("A single node has no edges, so the answer is zero.")
        self.wait(3.4)
        pos = {1: (-4.3, -0.55), 2: (-3.2, -1.3), 3: (-2.1, -2.05)}
        nodes, elines = self.make_tree(pos, [(1, 2), (2, 3)], radius=0.36)
        labs = [self.dir_label(pos, 1, 2, "R", RED, dx=0.3),
                self.dir_label(pos, 2, 3, "R", RED, dx=0.3)]
        t2 = VGroup(txt("straight right chain:  R, R", size=27, color=RED,
                        weight=BOLD),
                    txt("→  answer 1  (every step restarts)", size=27,
                        color=GREEN, weight=BOLD),
                    txt("a zigzag may start anywhere, not just the root",
                        size=25, color=MUTED)).arrange(DOWN, buff=0.18,
                                                       aligned_edge=LEFT)
        t2.move_to([2.3, -1.3, 0])
        self.play(LaggedStart(*[Create(e) for e in elines.values()],
                              lag_ratio=0.15, run_time=0.7),
                  LaggedStart(*[FadeIn(n) for n in nodes.values()],
                              lag_ratio=0.15, run_time=0.7),
                  *[FadeIn(l) for l in labs], FadeIn(t2))
        self.say("A straight chain repeats one direction, so it never beats "
                 "one.")
        self.wait(4.0)
        self.clear(head, single, t1, VGroup(*nodes.values()),
                   VGroup(*elines.values()), VGroup(*labs), t2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "One DFS, two numbers carried down")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def longestZigZag(root):", YELLOW, 0),
            ("best = 0", ORANGE, 1),
            ("def dfs(node, came_from, streak):", BLUE, 1),
            ("nonlocal best", MUTED, 2),
            ("if not node: return", INK, 2),
            ("best = max(best, streak)", GREEN, 2),
            ("# opposite direction extends, same restarts", MUTED, 2),
            ("dfs(node.left,  'L', streak + 1 if came_from == 'R' else 1)", GREEN, 2),
            ("dfs(node.right, 'R', streak + 1 if came_from == 'L' else 1)", GREEN, 2),
            ("dfs(root, None, 0)   # root: either way starts at 1", YELLOW, 1),
            ("return best", YELLOW, 1),
        ], height=4.3, size=23)
        self.play(FadeIn(card), run_time=0.5)
        self.say("The helper takes the node, the direction we arrived from, "
                 "and the current streak.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.12, run_time=2.6))
        self.wait(2.6)
        box = SurroundingRectangle(lines[5], color=GREEN, buff=0.09,
                                   stroke_width=3.5, corner_radius=0.08)
        self.play(Create(box), run_time=0.5)
        self.say("At every node, the streak competes for the best answer so "
                 "far.")
        self.wait(3.4)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[7], lines[8]), color=YELLOW,
                                    buff=0.09, stroke_width=3.5,
                                    corner_radius=0.08)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Same direction restarts at one; the opposite direction "
                 "adds one. Then mirror it.")
        self.wait(4.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Start at the root with no direction and a streak of zero.")
        self.wait(3.2)
        self.clear(head, card, lines)
