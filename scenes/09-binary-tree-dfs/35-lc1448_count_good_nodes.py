"""
1448. Count Good Nodes in Binary Tree -- LeetCode 75, Batch 4 (Trees), seq 35.

Render a draft (720p) from the folder containing this file:
    manim -qm 35-lc1448_count_good_nodes.py CountGoodNodesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 35-lc1448_count_good_nodes.py CountGoodNodesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1448_narration_script.md onto this render. That voice is not Megan's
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


def goodNodes(root):
    """Count nodes >= every ancestor on their root path."""
    count = 0

    def dfs(node, max_so_far):
        nonlocal count
        if not node:
            return
        if node.val >= max_so_far:
            count += 1
        new_max = max(max_so_far, node.val)
        dfs(node.left, new_max)
        dfs(node.right, new_max)

    dfs(root, float("-inf"))
    return count


def tree_edge(p, c, color=MUTED, width=4):
    dx, dy = c[0] - p[0], c[1] - p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    return Line([p[0] + ux * 0.46, p[1] + uy * 0.46, 0],
                [c[0] - ux * 0.46, c[1] - uy * 0.46, 0],
                color=color, stroke_width=width)


# key: (value, x, y, parent key)
TREE = {
    "root": (3, -2.8, 1.85, None),
    "L": (5, -4.6, 0.5, "root"),
    "R": (4, -1.0, 0.5, "root"),
    "LL": (5, -5.5, -0.9, "L"),
    "LR": (2, -3.7, -0.9, "L"),
    "RL": (1, -1.9, -0.9, "R"),
    "RR": (4, -0.1, -0.9, "R"),
}
ORDER = ["root", "L", "LL", "LR", "R", "RL", "RR"]
PATHS = {
    "root": ["root"], "L": ["root", "L"], "LL": ["root", "L", "LL"],
    "LR": ["root", "L", "LR"], "R": ["root", "R"],
    "RL": ["root", "R", "RL"], "RR": ["root", "R", "RR"],
}


class CountGoodNodesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("1448. Count Good Nodes — solved.",
                     "Carry the maximum down;\nties count as good.",
                     [3, 5, 5, 4, 4], [GREEN] * 5,
                     time_big="O(n)", space_big="O(h)",
                     time_note="each node visited exactly once",
                     space_note="recursion stack, h = tree height",
                     say_text="Linear time; stack space follows the height.")

    def build_tree(self, scale=1.0, center=(0, 0), values=None):
        nodes, edges = {}, {}
        for key, (v, x, y, parent) in TREE.items():
            nd = node(values[key] if values else v, BLUE, 0.42)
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
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE DFS", "1448.",
            "Count Good Nodes in Binary Tree",
            "Good means: no ancestor on your path is bigger than you.")
        self.say("A node is good if it is at least as big as every "
                 "ancestor above it.")
        self.wait(2.8)
        self.mark("02")
        nodes, edges = self.build_tree(scale=0.72, center=(0, -0.95))
        # build_tree positions already offset; shift group left panel
        card = panel(7.6, 3.1).move_to([-2.9, -0.75, 0])
        good_keys = ["root", "L", "LL", "R", "RR"]
        stamps = VGroup()
        for k in good_keys:
            s = txt("✓", size=34, color=GREEN, weight=BOLD)
            s.move_to(nodes[k].get_center() + [0.42, 0.38, 0])
            stamps.add(s)
        for k in ["LR", "RL"]:
            s = txt("✕", size=30, color=ORANGE, weight=BOLD)
            s.move_to(nodes[k].get_center() + [0.42, 0.38, 0])
            stamps.add(s)
        answer = VGroup(
            txt("Our example", size=30, color=YELLOW, weight=BOLD),
            txt("root 3, children 5 and 4,", size=28),
            txt("leaves 5, 2, 1, 4.", size=28),
            txt("✓ = good   ✕ = not good", size=27, color=MUTED),
            txt("Answer: 5 good nodes", size=34, color=GREEN, weight=BOLD),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        answer.move_to([3.6, -0.75, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(*[Create(e) for e in edges.values()],
                  LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.12)
                                for k in ORDER], lag_ratio=0.08,
                              run_time=0.9))
        self.play(LaggedStart(*[FadeIn(s, scale=1.6) for s in stamps],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(answer, shift=LEFT * 0.15))
        self.say("Five of these seven nodes are good. The trick is "
                 "judging each one against its own path.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*edges.values()), stamps, answer)

    # -- (2)+(3) intuition + main animation -------------------------------
    def state_panel(self, max_val, path_vals, count):
        card = panel(4.5, 3.7).move_to([4.15, 0.45, 0])
        title = txt("carried down this path", size=24, color=MUTED,
                    weight=BOLD)
        title.move_to([4.15, 1.95, 0])
        max_lab = txt("max so far", size=26, color=YELLOW, weight=BOLD)
        max_lab.move_to([3.35, 1.35, 0])
        max_big = txt(str(max_val), size=52, color=YELLOW, weight=BOLD,
                      font=MONO)
        max_big.move_to([5.15, 1.3, 0])
        path_lab = txt("path:", size=24, color=MUTED, font=MONO)
        path_lab.move_to([2.55, 0.55, 0])
        chips = VGroup(*[chip(v, BLUE, 0.52) for v in path_vals])
        chips.arrange(RIGHT, buff=0.09)
        chips.move_to([4.55, 0.55, 0])
        cnt_lab = txt("good count", size=26, color=GREEN, weight=BOLD)
        cnt_lab.move_to([3.35, -0.45, 0])
        cnt_big = txt(str(count), size=52, color=GREEN, weight=BOLD,
                      font=MONO)
        cnt_big.move_to([5.15, -0.5, 0])
        note = txt("one max per branch —\nnot one global max",
                   size=23, color=MUTED)
        note.move_to([4.15, -1.25, 0])
        return VGroup(card, title, max_lab, max_big, path_lab, chips,
                      cnt_lab, cnt_big, note)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Carry the maximum down each path")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, edges = self.build_tree()
        self.play(*[Create(e) for e in edges.values()],
                  LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.12)
                                for k in ORDER], lag_ratio=0.08,
                              run_time=0.9))
        panel_g = self.state_panel("−∞", [], 0)
        self.play(FadeIn(panel_g, shift=LEFT * 0.15), run_time=0.6)
        self.say("Depth-first search carries one number: the maximum "
                 "seen so far on this path.")
        self.wait(3.0)
        self.say("Value at least the maximum? Stamp it good, then carry "
                 "the larger value down.")
        self.wait(2.8)

        ring_g = Circle(radius=0.58, stroke_color=YELLOW, stroke_width=5)
        ring_g.move_to(nodes["root"].get_center())
        stamps = []
        count = 0
        # key, max_before, good, caption, mark
        steps = [
            ("root", "−∞", True,
             "Root 3: nothing above it, so it is good. Carry max 3.", "04"),
            ("L", 3, True,
             "Left child 5 beats max 3 — good. Now carry max 5.", None),
            ("LL", 5, True,
             "Leaf 5 ties the maximum. Equal counts as good.", None),
            ("LR", 5, False,
             "Leaf 2 is below max 5 — not good. Backtrack to the root.",
             None),
            ("R", 3, True,
             "Right child 4: the max reset to 3 on this branch, so 4 is "
             "good — the 5 elsewhere does not matter.", "05"),
            ("RL", 4, False,
             "Leaf 1 is below max 4 — not good.", None),
            ("RR", 4, True,
             "Leaf 4 ties max 4 — good.", "06"),
        ]
        first = True
        for key, max_before, good, caption, mark in steps:
            if mark:
                self.mark(mark)
            path = PATHS[key]
            path_vals = [TREE[k][0] for k in path]
            new_max = max([v for v in path_vals])
            if good:
                count += 1
            # highlight path edges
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
            self.wait(1.6)
            stamp = txt("✓" if good else "✕", size=36 if good else 32,
                        color=GREEN if good else ORANGE, weight=BOLD)
            stamp.move_to(nodes[key].get_center() + [0.48, 0.44, 0])
            stamps.append(stamp)
            new_panel = self.state_panel(new_max, path_vals, count)
            self.play(FadeIn(stamp, scale=1.7),
                      Transform(panel_g, new_panel), run_time=0.6)
            self.wait(1.9)
        self.play(FadeOut(ring_g),
                  *[e.animate.set_stroke(MUTED, width=4)
                    for e in edges.values()], run_time=0.5)
        done = SurroundingRectangle(VGroup(*nodes.values()), color=GREEN,
                                    buff=0.22, stroke_width=4,
                                    corner_radius=0.2)
        self.play(Create(done), run_time=0.55)
        self.say("Five good nodes — each judged only against its own "
                 "ancestors.")
        self.wait(2.8)
        self.clear(head, VGroup(*nodes.values()), VGroup(*edges.values()),
                   VGroup(*stamps), panel_g, done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Single, decreasing, all equal")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cases = [
            ("single node", [7], [True], "→ 1 good", -4.3),
            ("decreasing chain", [5, 4, 3], [True, False, False],
             "→ only the root", 0.0),
            ("all equal", [4, 4, 4], [True, True, True], "→ all 3 good",
             4.3),
        ]
        groups = []
        captions = [
            "Single node: no ancestors, always good.",
            "Strictly decreasing: only the root survives.",
            "All equal: ties count, so every node is good.",
        ]
        for (label, vals, goods, result, cx), cap in zip(cases, captions):
            g = VGroup()
            lab = txt(label, size=27, color=YELLOW, weight=BOLD)
            lab.move_to([cx, 1.55, 0])
            g.add(lab)
            prev = None
            for i, (v, good) in enumerate(zip(vals, goods)):
                nd = node(v, BLUE, 0.4)
                nd.move_to([cx, 0.75 - i * 1.05, 0])
                if prev is not None:
                    g.add(tree_edge(prev, nd.get_center()))
                g.add(nd)
                s = txt("✓" if good else "✕", size=32,
                        color=GREEN if good else ORANGE, weight=BOLD)
                s.move_to(nd.get_center() + [0.46, 0.4, 0])
                g.add(s)
                prev = nd.get_center()
            res = txt(result, size=27, color=GREEN, weight=BOLD, font=MONO)
            res.move_to([cx, -2.2, 0])
            g.add(res)
            groups.append(g)
            self.play(FadeIn(g, shift=UP * 0.15), run_time=0.7)
            self.say(cap)
            self.wait(2.4)
        self.clear(head, *groups)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "One argument carries the maximum")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def goodNodes(root):", YELLOW, 0),
            ("count = 0", INK, 1),
            ("def dfs(node, max_so_far):", BLUE, 1),
            ("nonlocal count", MUTED, 2),
            ("if not node: return", MUTED, 2),
            ("if node.val >= max_so_far:", GREEN, 2),
            ("count += 1", GREEN, 3),
            ("new_max = max(max_so_far, node.val)", YELLOW, 2),
            ("dfs(node.left, new_max)", BLUE, 2),
            ("dfs(node.right, new_max)", BLUE, 2),
            ("dfs(root, float('-inf'))", INK, 1),
            ("return count", YELLOW, 1),
        ], height=4.5, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("dfs carries max so far. Greater than or equal is the "
                 "good test — note the equals.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.2))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7]),
                                   color=GREEN, buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Test against the incoming maximum, then update it for "
                 "the children.")
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[8], lines[9]), color=BLUE,
                                    buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Both children receive the same new maximum — but each "
                 "branch then evolves independently.")
        self.wait(3.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("That is why it must be an argument, never a shared "
                 "global maximum.")
        self.wait(2.8)
        self.clear(head, card, lines)
