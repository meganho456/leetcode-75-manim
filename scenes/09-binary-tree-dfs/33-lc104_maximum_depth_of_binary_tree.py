"""
104. Maximum Depth of Binary Tree -- LeetCode 75, Batch 4 (Trees), seq 33.

Render a draft (720p) from the folder containing this file:
    manim -qm 33-lc104_maximum_depth_of_binary_tree.py MaximumDepthVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 33-lc104_maximum_depth_of_binary_tree.py MaximumDepthVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc104_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os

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


def chip(value, color, size=0.62):
    box = RoundedRectangle(corner_radius=0.12, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > size - 0.08:
        lab.scale_to_fit_width(size - 0.08)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def tnode(value, color=BLUE, radius=0.38):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > radius * 1.7:
        lab.scale_to_fit_width(radius * 1.7)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def edge(p1, p2, color=MUTED, width=3.5):
    return Line(p1, p2, color=color, stroke_width=width)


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

    def build_tree(self, spec, edges_spec, radius=0.38):
        """spec: {key: (value, x, y, color)}; edges_spec: [(parent, child)].
        Returns (nodes dict, edges dict keyed by (parent, child))."""
        nodes, edges = {}, {}
        for key, (value, x, y, color) in spec.items():
            nd = tnode(value, color, radius)
            nd.move_to([x, y, 0])
            nodes[key] = nd
        for parent, child in edges_spec:
            p = nodes[parent].get_center()
            c = nodes[child].get_center()
            edges[(parent, child)] = edge(p, c)
        return nodes, edges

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
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.6)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)



# Tree used throughout: depth 4 via 4 -> 2 -> 3 -> 6.
SPEC = {
    4: (4, -2.2, 1.55, BLUE),
    2: (2, -3.9, 0.55, BLUE),
    7: (7, -0.5, 0.55, BLUE),
    1: (1, -4.9, -0.5, BLUE),
    3: (3, -2.9, -0.5, BLUE),
    9: (9, 0.5, -0.5, BLUE),
    6: (6, -2.0, -1.6, BLUE),
}
EDGES = [(4, 2), (4, 7), (2, 1), (2, 3), (7, 9), (3, 6)]


class MaximumDepthVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "104. Maximum Depth of Binary Tree — solved.",
            "Empty is zero; else one plus\nthe deeper child.",
            [4, 2, 3, 6], [YELLOW] * 4,
            "O(n)", "every node is visited exactly once",
            "O(h)", "the call stack is as tall as the tree",
            "Linear time; stack space follows the height h.")

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   BINARY TREE / DFS", "104.",
            "Maximum Depth of Binary Tree",
            "How many nodes sit on the longest root-to-leaf path?")
        self.say("Find the longest downward path, counted in nodes.")
        self.wait(2.8)
        self.mark("02")
        card = panel(11.9, 3.1).move_to([0, -0.55, 0])
        spec = {k: (v, x + 1.0, y - 0.35, c) for k, (v, x, y, c)
                in SPEC.items()}
        nodes, edges = self.build_tree(spec, EDGES, radius=0.34)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[Create(e) for e in edges.values()],
                              lag_ratio=0.1, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.1, run_time=0.9))
        self.say("This tree's deepest leaf is node six, four levels down.")
        self.wait(2.2)
        # Highlight the winning path 4-2-3-6 edge by edge.
        extras = []
        for parent, child in [(4, 2), (2, 3), (3, 6)]:
            hot = edge(nodes[parent].get_center(),
                       nodes[child].get_center(), YELLOW, 6)
            ring = Circle(radius=0.44, stroke_color=YELLOW, stroke_width=4)
            ring.move_to(nodes[child].get_center())
            extras += [hot, ring]
            self.play(Create(hot), Create(ring), run_time=0.55)
            self.wait(0.35)
        answer = txt("depth = 4  (4 → 2 → 3 → 6)", size=28, color=GREEN,
                     weight=BOLD, font=MONO)
        answer.move_to([4.15, -0.55, 0])
        note = txt("Count nodes, not edges.\nAn empty tree has depth 0.",
                   size=26, color=MUTED)
        note.move_to([4.15, -1.55, 0])
        self.play(FadeIn(answer, shift=UP * 0.15), FadeIn(note), run_time=0.7)
        self.say("Four nodes on that path, so the answer is four.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*edges.values()), VGroup(*extras), answer, note)

    # -- (2)+(3) intuition + recursion animation --------------------------
    def main_scene(self):
        head = header("THE IDEA", "Ask each child, add one for yourself")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, edges = self.build_tree(SPEC, EDGES, radius=0.38)
        self.play(LaggedStart(*[Create(e) for e in edges.values()],
                              lag_ratio=0.08, run_time=0.7),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.08, run_time=0.8))
        formula = VGroup(
            txt("depth(node) =", size=30, color=YELLOW, weight=BOLD,
                font=MONO),
            txt("0                  if node is empty", size=27, font=MONO),
            txt("1 + max(depth(left), depth(right))", size=27, color=GREEN,
                font=MONO),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        formula.move_to([3.9, 1.15, 0])
        self.play(FadeIn(formula, shift=LEFT * 0.15), run_time=0.8)
        self.say("A node's depth is one plus the deeper child's depth.")
        self.wait(3.0)
        self.play(FadeOut(formula), run_time=0.5)

        # Call-stack panel on the right.
        stack_card = panel(4.3, 4.3).move_to([4.15, -0.15, 0])
        stack_title = txt("call stack", size=25, color=YELLOW, weight=BOLD,
                          font=MONO)
        stack_title.move_to([4.15, 1.62, 0])
        self.play(FadeIn(stack_card), FadeIn(stack_title), run_time=0.6)
        self.say("Watch the stack grow as we dive, then shrink on returns.")
        self.wait(2.6)

        frames = []      # stack frame mobjects, bottom first
        badges = {}      # return-value badge per node
        pointer_ring = Circle(radius=0.48, stroke_color=YELLOW,
                              stroke_width=5)
        pointer_ring.move_to(nodes[4].get_center())

        def push(key):
            frame = panel(3.5, 0.62)
            frame.set_fill(BLUE, opacity=0.18)
            frame.set_stroke(BLUE, width=2.5)
            lab = txt(f"depth({key})", size=26, weight=BOLD, font=MONO)
            lab.move_to(frame.get_center())
            grp = VGroup(frame, lab)
            grp.move_to([4.15, -1.75 + 0.78 * len(frames), 0])
            frames.append(grp)
            return grp

        def visit(key, caption, parent=None):
            self.say(caption)
            anims = [pointer_ring.animate.move_to(nodes[key].get_center())]
            if parent is not None:
                hot = edge(nodes[parent].get_center(),
                           nodes[key].get_center(), YELLOW, 6)
                anims.append(Create(hot))
                badges.setdefault("hot", []).append(hot)
            frame = push(key)
            anims.append(FadeIn(frame, shift=UP * 0.2))
            self.play(*anims, run_time=0.75)
            self.wait(1.5)

        def give_back(key, value, caption):
            self.say(caption)
            badge = chip(value, GREEN, 0.52)
            badge.move_to(nodes[key].get_center() + RIGHT * 0.62
                          + UP * 0.28)
            badges[key] = badge
            frame = frames.pop()
            self.play(FadeOut(frame, shift=RIGHT * 0.25),
                      FadeIn(badge, shift=UP * 0.15),
                      pointer_ring.animate.move_to(
                          nodes[key].get_center()), run_time=0.7)
            self.wait(1.6)

        self.play(Create(pointer_ring), run_time=0.4)
        self.mark("04")
        visit(4, "Start at the root: depth of four asks its left child.")
        visit(2, "Depth of two asks node one first.", parent=4)
        visit(1, "Node one is a leaf: both children are empty.", parent=2)
        self.say("Empty children return zero, so a leaf returns one.")
        self.wait(2.4)

        self.mark("05")
        give_back(1, 1, "Node one returns one. Back in node two...")
        visit(3, "...which now asks its right child, node three.", parent=2)
        visit(6, "Node three's left is empty; node six is a leaf.", parent=3)
        give_back(6, 1, "Node six returns one to node three.")
        give_back(3, 2, "Node three: one plus max of zero and one is two.")
        give_back(2, 3, "Node two: one plus max of one and two is three.")

        self.mark("06")
        visit(7, "Now the root asks its right child, node seven.", parent=4)
        visit(9, "Node seven's left is empty; node nine is a leaf.", parent=7)
        give_back(9, 1, "Node nine returns one.")
        give_back(7, 2, "Node seven returns two — shallower than three.")
        give_back(4, 4, "Root: one plus max of three and two equals four.")
        self.play(FadeOut(pointer_ring), run_time=0.4)
        done = txt("answer = 4", size=34, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([4.15, -0.15, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("The deeper side wins, and the answer bubbles to the root.")
        self.wait(3.0)
        self.clear(head, VGroup(*nodes.values()), VGroup(*edges.values()),
                   VGroup(*badges.get("hot", [])),
                   VGroup(*[b for k, b in badges.items() if k != "hot"]),
                   stack_card, stack_title, done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Empty, single node, skewed chain")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        empty = txt("root = null", size=30, color=MUTED, weight=BOLD,
                    font=MONO)
        empty.move_to([-4.2, 1.25, 0])
        r1 = txt("→  0", size=30, color=GREEN, weight=BOLD, font=MONO)
        r1.next_to(empty, RIGHT, buff=0.5)
        n1 = txt("The base case fires immediately.", size=26, color=MUTED)
        n1.move_to([-2.9, 0.55, 0])
        self.play(FadeIn(empty, shift=UP * 0.12), FadeIn(r1), run_time=0.8)
        self.say("Empty tree: depth zero, straight from the base case.")
        self.wait(2.4)
        self.play(FadeIn(n1), run_time=0.5)

        single = tnode(5, BLUE, 0.38)
        single.move_to([-4.2, -0.75, 0])
        r2 = txt("→  1", size=30, color=GREEN, weight=BOLD, font=MONO)
        r2.next_to(single, RIGHT, buff=0.5)
        n2 = txt("A lone root is a leaf: 1 + max(0, 0).", size=26,
                 color=MUTED)
        n2.move_to([-2.55, -1.5, 0])
        self.play(FadeIn(single, shift=UP * 0.12), FadeIn(r2), run_time=0.8)
        self.say("Single node: depth one.")
        self.wait(2.2)
        self.play(FadeIn(n2), run_time=0.5)
        self.wait(1.2)

        # Skewed chain on the right: every node has one child.
        chain_spec = {k: (k, 2.6 + 0.85 * (k - 1), 1.5 - 0.95 * (k - 1),
                          ORANGE) for k in (1, 2, 3, 4)}
        cnodes, cedges = self.build_tree(chain_spec,
                                         [(1, 2), (2, 3), (3, 4)], radius=0.36)
        r3 = txt("chain → 4", size=30, color=GREEN, weight=BOLD, font=MONO)
        r3.move_to([4.1, -2.15, 0])
        n3 = txt("Skewed: stack grows to height h.", size=26, color=MUTED)
        n3.move_to([4.1, 2.15, 0])
        self.play(LaggedStart(*[Create(e) for e in cedges.values()],
                              lag_ratio=0.15, run_time=0.7),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in cnodes.values()],
                              lag_ratio=0.15, run_time=0.8),
                  FadeIn(n3))
        self.play(FadeIn(r3, shift=UP * 0.12), run_time=0.6)
        self.say("A skewed chain is all depth: four nodes, depth four.")
        self.wait(3.2)
        self.clear(head, empty, r1, n1, single, r2, n2,
                   VGroup(*cnodes.values()), VGroup(*cedges.values()), r3, n3)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Base case, two calls, add one")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def maxDepth(root):", YELLOW, 0),
            ("if not root:", ORANGE, 1),
            ("return 0", ORANGE, 2),
            ("left = maxDepth(root.left)", BLUE, 1),
            ("right = maxDepth(root.right)", BLUE, 1),
            ("return 1 + max(left, right)", GREEN, 1),
        ], height=3.9, size=27)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Empty node returns zero — that stops the recursion.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.22, run_time=2.2))
        self.wait(1.6)
        base_box = SurroundingRectangle(VGroup(lines[1], lines[2]),
                                        color=ORANGE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(base_box), run_time=0.55)
        self.say("Otherwise, recurse left and right and keep both answers.")
        self.wait(3.0)
        call_box = SurroundingRectangle(VGroup(lines[3], lines[4]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(base_box, call_box), run_time=0.55)
        self.wait(2.4)
        self.mark("09")
        ret_box = SurroundingRectangle(lines[5], color=GREEN, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(call_box, ret_box), run_time=0.55)
        self.say("Return one plus the larger side — yourself plus the best "
                 "path below.")
        self.wait(3.4)
        self.play(FadeOut(ret_box), run_time=0.4)
        self.say("That is the whole algorithm: six lines.")
        self.wait(2.6)
        self.clear(head, card, lines)
