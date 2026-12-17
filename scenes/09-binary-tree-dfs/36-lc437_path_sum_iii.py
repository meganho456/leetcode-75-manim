"""
437. Path Sum III -- LeetCode 75, Batch 4 (Trees), seq 36.

Render a draft (720p) from the folder containing this file:
    manim -qm 36-lc437_path_sum_iii.py PathSumIIIVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 36-lc437_path_sum_iii.py PathSumIIIVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc437_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""


import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, CurvedArrow,
    FadeIn, FadeOut, FadeTransform, LaggedStart, Line, RoundedRectangle,
    Scene, SurroundingRectangle, Text, Transform, Triangle, VGroup, Write,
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


def chip(value, color, size=0.92):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=40, weight=BOLD, font=MONO)
    if size < 0.8:
        lab.scale(0.78)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def node(value, color, radius=0.44):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=36, weight=BOLD, font=MONO)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def link(p1, p2, color=MUTED, width=4):
    return Arrow(p1, p2, color=color, buff=0.06, stroke_width=width,
                 max_tip_length_to_length_ratio=0.22)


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
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD),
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

    def chain(self, values, colors, xs, y, radius=0.44):
        nodes = []
        for v, c, x in zip(values, colors, xs):
            nd = node(v, c, radius)
            nd.move_to([x, y, 0])
            nodes.append(nd)
        arrows = []
        for k in range(len(nodes) - 1):
            arrows.append(link([xs[k] + radius, y, 0],
                               [xs[k + 1] - radius, y, 0]))
        return nodes, arrows

    def wrap_up(self, end_text, recap_text, row_values, row_colors, time_big='O(n)', space_big='O(1)', time_note='each node visited a constant number of times', space_note='a few pointers', say_text='Linear time.'):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", time_big, time_note, BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", space_big, space_note, ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say(say_text)
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.4)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)


import math


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def pathSum(root, target):
    """Count downward paths (any start/end) summing to target."""
    count = 0
    freq = {0: 1}  # prefix sums seen on the current root path

    def dfs(node, prefix):
        nonlocal count
        if not node:
            return
        prefix += node.val
        count += freq.get(prefix - target, 0)
        freq[prefix] = freq.get(prefix, 0) + 1
        dfs(node.left, prefix)
        dfs(node.right, prefix)
        freq[prefix] -= 1  # backtrack: leave this branch clean

    dfs(root, 0)
    return count


def tree_edge(p, c, color=MUTED, width=4):
    dx, dy = c[0] - p[0], c[1] - p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    return Line([p[0] + ux * 0.46, p[1] + uy * 0.46, 0],
                [c[0] - ux * 0.46, c[1] - uy * 0.46, 0],
                color=color, stroke_width=width)


# key: (value, x, y, parent key)   target = 6, answer = 4
TREE = {
    "root": (5, -2.8, 1.85, None),
    "L": (3, -4.6, 0.5, "root"),
    "R": (1, -1.0, 0.5, "root"),
    "LL": (-2, -5.5, -0.9, "L"),
    "LR": (3, -3.7, -0.9, "L"),
    "RR": (5, -0.1, -0.9, "R"),
}
ORDER = ["root", "L", "LL", "LR", "R", "RR"]
PATHS = {
    "root": ["root"], "L": ["root", "L"], "LL": ["root", "L", "LL"],
    "LR": ["root", "L", "LR"], "R": ["root", "R"], "RR": ["root", "R", "RR"],
}
TARGET = 6


class PathSumIIIVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("437. Path Sum III — solved.",
                     "Prefix, look back,\nremove on backtrack.",
                     [5, 3, -2], [GREEN] * 3,
                     time_big="O(n)", space_big="O(n)",
                     time_note="each node visited exactly once",
                     space_note="prefix map plus recursion stack",
                     say_text="Linear time, linear space for the map.")

    def build_tree(self, scale=1.0, center=(0, 0)):
        nodes, edges = {}, {}
        for key, (v, x, y, parent) in TREE.items():
            nd = node(v, BLUE, 0.42)
            nd.move_to([center[0] + x * scale, center[1] + y * scale, 0])
            nodes[key] = nd
        for key, (v, x, y, parent) in TREE.items():
            if parent:
                edges[key] = tree_edge(nodes[parent].get_center(),
                                       nodes[key].get_center())
        return nodes, edges

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE DFS", "437.",
            "Path Sum III",
            "Count downward paths summing to the target — start anywhere.")
        self.say("Paths go downward only, but they may start and end at "
                 "any nodes.")
        self.wait(2.8)
        self.mark("02")
        nodes, edges = self.build_tree(scale=0.72, center=(0, -0.95))
        card = panel(7.6, 3.1).move_to([-2.9, -0.75, 0])
        found = [("root", "L", "LL"), ("L", "LR"), ("root", "R"),
                 ("R", "RR")]
        halos = VGroup()
        for path in found:
            for k in path:
                h = Circle(radius=0.5, stroke_color=GREEN, stroke_width=3)
                h.move_to(nodes[k].get_center())
                halos.add(h)
        answer = VGroup(
            txt("Our example: target 6", size=30, color=YELLOW, weight=BOLD),
            txt("5 + 3 + (−2) = 6", size=28, font=MONO),
            txt("3 + 3 = 6   (not from root)", size=28, font=MONO),
            txt("5 + 1 = 6", size=28, font=MONO),
            txt("1 + 5 = 6   (not from root)", size=28, font=MONO),
            txt("Answer: 4 paths", size=34, color=GREEN, weight=BOLD),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        answer.move_to([3.7, -0.75, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(*[Create(e) for e in edges.values()],
                  LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.12)
                                for k in ORDER], lag_ratio=0.08,
                              run_time=0.9))
        self.play(LaggedStart(*[FadeIn(h, scale=1.25) for h in halos],
                              lag_ratio=0.05, run_time=0.9),
                  FadeIn(answer, shift=LEFT * 0.15))
        self.say("Negatives are allowed, so a path can overshoot the "
                 "target and still come back.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*edges.values()), halos, answer)

    # -- (2)+(3) intuition + main animation -------------------------------
    def state_panel(self, prefix, need, freq, count, highlight=None):
        card = panel(4.6, 3.9).move_to([4.15, 0.4, 0])
        title = txt("prefix sums on this path", size=24, color=MUTED,
                    weight=BOLD)
        title.move_to([4.15, 2.05, 0])
        rows = []
        items = sorted(freq.items())
        for k, v in items:
            col = GREEN if (highlight is not None and k == highlight) \
                else INK
            rows.append(txt(f"{k}: ×{v}", size=26, color=col, font=MONO,
                            weight=BOLD if col == GREEN else None))
        map_g = VGroup(*rows).arrange(RIGHT, buff=0.32)
        if map_g.width > 4.2:
            map_g.scale_to_fit_width(4.2)
        map_g.move_to([4.15, 1.45, 0])
        info = VGroup(
            txt(f"prefix = {prefix}", size=28, color=YELLOW, weight=BOLD,
                font=MONO),
            txt(f"need prefix − 6 = {need}", size=26, color=ORANGE,
                weight=BOLD, font=MONO),
        ).arrange(DOWN, buff=0.18)
        info.move_to([4.15, 0.55, 0])
        cnt_lab = txt("paths found", size=26, color=GREEN, weight=BOLD)
        cnt_lab.move_to([3.3, -0.55, 0])
        cnt_big = txt(str(count), size=52, color=GREEN, weight=BOLD,
                      font=MONO)
        cnt_big.move_to([5.2, -0.6, 0])
        note = txt("map holds only the\ncurrent root path",
                   size=23, color=MUTED)
        note.move_to([4.15, -1.3, 0])
        return VGroup(card, title, map_g, info, cnt_lab, cnt_big, note)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Prefix sums + a frequency map")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, edges = self.build_tree()
        self.play(*[Create(e) for e in edges.values()],
                  LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.12)
                                for k in ORDER], lag_ratio=0.08,
                              run_time=0.9))
        panel_g = self.state_panel(0, -6, {0: 1}, 0)
        self.play(FadeIn(panel_g, shift=LEFT * 0.15), run_time=0.6)
        self.say("Keep the running sum from the root: the prefix. Seed "
                 "the map with zero, seen once.")
        self.wait(3.0)
        self.say("If prefix minus target was seen before, the path "
                 "between those points sums to the target.")
        self.wait(3.0)

        ring_g = Circle(radius=0.58, stroke_color=YELLOW, stroke_width=5)
        ring_g.move_to(nodes["root"].get_center())
        count = 0
        # key, prefix, need, freq_before_lookup, found_path or None,
        # caption, mark
        steps = [
            ("root", 5, -1, {0: 1}, None,
             "Node 5: prefix 5, need −1. Not in the map. Record 5.",
             "04"),
            ("L", 8, 2, {0: 1, 5: 1}, None,
             "Node 3: prefix 8, need 2. Not seen. Record 8.", None),
            ("LL", 6, 0, {0: 1, 5: 1, 8: 1}, ["root", "L", "LL"],
             "Node −2: prefix 6, need 0 — seen once! Path 5, 3, −2 "
             "sums to 6.", None),
            ("LR", 11, 5, {0: 1, 5: 1, 8: 1}, ["L", "LR"],
             "Backtrack removes 6. Node 3: prefix 11, need 5 — seen at "
             "the root. Path 3, 3 counts.", "05"),
            ("R", 6, 0, {0: 1, 5: 1}, ["root", "R"],
             "Left branch fully removed. Node 1: prefix 6 again, need "
             "0 — path 5, 1 counts.", "06"),
            ("RR", 11, 5, {0: 1, 5: 1, 6: 1}, ["R", "RR"],
             "Node 5: prefix 11, need 5 — seen once. Path 1, 5 is the "
             "fourth.", None),
        ]
        first = True
        for key, prefix, need, freq, found, caption, mark in steps:
            if mark:
                self.mark(mark)
            path = PATHS[key]
            anims = []
            for ek, e in edges.items():
                if ek in path:
                    anims.append(e.animate.set_stroke(YELLOW, width=6))
                else:
                    anims.append(e.animate.set_stroke(MUTED, width=4))
            if first:
                self.play(FadeIn(ring_g, scale=1.3), *anims, run_time=0.6)
                first = False
            else:
                self.play(ring_g.animate.move_to(nodes[key].get_center()),
                          *anims, run_time=0.65)
            self.say(caption)
            self.wait(1.7)
            hit = freq.get(need, 0)
            count += hit
            new_freq = dict(freq)
            new_freq[prefix] = new_freq.get(prefix, 0) + 1
            new_panel = self.state_panel(prefix, need, new_freq, count,
                                         highlight=need if hit else None)
            play_anims = [Transform(panel_g, new_panel)]
            halos = None
            if found:
                halos = VGroup()
                for k in found:
                    h = Circle(radius=0.52, stroke_color=GREEN,
                               stroke_width=5)
                    h.move_to(nodes[k].get_center())
                    halos.add(h)
                play_anims.append(LaggedStart(
                    *[FadeIn(h, scale=1.3) for h in halos],
                    lag_ratio=0.12, run_time=0.7))
            self.play(*play_anims, run_time=0.75)
            self.wait(3.4 if key == "LR" else 2.1)
            if halos is not None:
                self.play(FadeOut(halos), run_time=0.45)
        self.play(FadeOut(ring_g),
                  *[e.animate.set_stroke(MUTED, width=4)
                    for e in edges.values()], run_time=0.5)
        done = SurroundingRectangle(VGroup(*nodes.values()), color=GREEN,
                                    buff=0.22, stroke_width=4,
                                    corner_radius=0.2)
        self.play(Create(done), run_time=0.55)
        self.say("Four paths — and backtracking kept the two branches "
                 "from contaminating each other.")
        self.wait(3.0)
        self.clear(head, VGroup(*nodes.values()), VGroup(*edges.values()),
                   panel_g, done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "No path, non-root, negatives")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cases = [
            ("no path", [2, 3], "target 100", "→ 0 paths", -4.3,
             "No matching prefix anywhere: the answer is zero."),
            ("starts below root", [9, 4, 2], "target 6", "→ 4 + 2 counts",
             0.0, "Paths need not start at the root — the map finds "
                  "them anyway."),
            ("overshoot, then back", [10, -4], "target 6",
             "→ 10 − 4 counts", 4.3,
             "Negatives mean never prune: overshooting can still come "
             "back."),
        ]
        groups = []
        for label, vals, tgt, result, cx, cap in cases:
            g = VGroup()
            lab = txt(label, size=26, color=YELLOW, weight=BOLD)
            if lab.width > 3.9:
                lab.scale_to_fit_width(3.9)
            lab.move_to([cx, 1.55, 0])
            g.add(lab)
            t = txt(tgt, size=24, color=MUTED, font=MONO)
            t.move_to([cx, 1.12, 0])
            g.add(t)
            prev = None
            for i, v in enumerate(vals):
                nd = node(v, BLUE, 0.4)
                nd.move_to([cx, 0.45 - i * 1.05, 0])
                if prev is not None:
                    g.add(tree_edge(prev, nd.get_center()))
                g.add(nd)
                prev = nd.get_center()
            res = txt(result, size=26, color=GREEN, weight=BOLD, font=MONO)
            if res.width > 4.0:
                res.scale_to_fit_width(4.0)
            res.move_to([cx, -2.4, 0])
            g.add(res)
            groups.append(g)
            self.play(FadeIn(g, shift=UP * 0.15), run_time=0.7)
            self.say(cap)
            self.wait(2.5)
        self.clear(head, *groups)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Look back, record, recurse, remove")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def pathSum(root, target):", YELLOW, 0),
            ("count = 0", INK, 1),
            ("freq = {0: 1}", ORANGE, 1),
            ("def dfs(node, prefix):", BLUE, 1),
            ("nonlocal count", MUTED, 2),
            ("if not node: return", MUTED, 2),
            ("prefix += node.val", YELLOW, 2),
            ("count += freq.get(prefix - target, 0)", GREEN, 2),
            ("freq[prefix] = freq.get(prefix, 0) + 1", ORANGE, 2),
            ("dfs(node.left, prefix)", BLUE, 2),
            ("dfs(node.right, prefix)", BLUE, 2),
            ("freq[prefix] -= 1   # backtrack", GREEN, 2),
            ("dfs(root, 0)", INK, 1),
            ("return count", YELLOW, 1),
        ], height=4.7, size=22)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Seed freq with zero. At each node, extend the prefix, "
                 "then look back for prefix minus target.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.12, run_time=2.2))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[6], lines[7], lines[8]),
                                   color=GREEN, buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Every earlier occurrence of that prefix is one more "
                 "valid path ending here.")
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(lines[11], color=ORANGE, buff=0.1,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("After both children, decrement the prefix. Skipping "
                 "this removal is the classic bug.")
        self.wait(3.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Without it, prefixes from one branch leak into the "
                 "other and overcount.")
        self.wait(2.8)
        self.clear(head, card, lines)
