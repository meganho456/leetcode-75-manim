"""
872. Leaf-Similar Trees -- LeetCode 75, Batch 4 (Trees), seq 34.

Render a draft (720p) from the folder containing this file:
    manim -qm 34-lc872_leaf_similar_trees.py LeafSimilarTreesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 34-lc872_leaf_similar_trees.py LeafSimilarTreesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc872_narration_script.md onto this render. That voice is not Megan's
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



# Tree A (balanced-ish) and Tree B (skewed): same leaves 2, 5, 7, 14, 16.
SPEC_A = {
    "a10": (10, -3.4, 1.75, BLUE),
    "a4": (4, -4.9, 0.95, BLUE),
    "a12": (12, -1.9, 0.95, BLUE),
    "a2": (2, -5.7, 0.15, BLUE),
    "a6": (6, -4.1, 0.15, BLUE),
    "a14": (14, -2.7, 0.15, BLUE),
    "a16": (16, -1.1, 0.15, BLUE),
    "a5": (5, -4.7, -0.7, BLUE),
    "a7": (7, -3.5, -0.7, BLUE),
}
EDGES_A = [("a10", "a4"), ("a10", "a12"), ("a4", "a2"), ("a4", "a6"),
           ("a12", "a14"), ("a12", "a16"), ("a6", "a5"), ("a6", "a7")]
SPEC_B = {
    "b8": (8, 1.3, 1.75, ORANGE),
    "b2": (2, 0.45, 0.95, ORANGE),
    "b30": (30, 2.55, 0.95, ORANGE),
    "b40": (40, 1.75, 0.15, ORANGE),
    "b16": (16, 3.55, 0.15, ORANGE),
    "b5": (5, 0.95, -0.7, ORANGE),
    "b50": (50, 2.75, -0.7, ORANGE),
    "b7": (7, 1.95, -1.5, ORANGE),
    "b14": (14, 3.55, -1.5, ORANGE),
}
EDGES_B = [("b8", "b2"), ("b8", "b30"), ("b30", "b40"), ("b30", "b16"),
           ("b40", "b5"), ("b40", "b50"), ("b50", "b7"), ("b50", "b14")]
LEAVES = [2, 5, 7, 14, 16]


class LeafSimilarTreesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "872. Leaf-Similar Trees — solved.",
            "Collect leaves left to right;\ncompare the two lists.",
            LEAVES, [GREEN] * 5,
            "O(n + m)", "each node of both trees visited once",
            "O(h + L)", "stack height h plus the leaf lists",
            "Linear in both trees; space is height plus leaves.")

    def seq_row(self, label, y, color):
        lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
        lab.move_to([-5.55, y, 0])
        slots = []
        for i in range(5):
            slot = RoundedRectangle(corner_radius=0.12, width=0.62,
                                    height=0.62, stroke_color=PANEL_EDGE,
                                    stroke_width=2, fill_color=PANEL,
                                    fill_opacity=0.6)
            slot.move_to([-4.15 + 0.82 * i, y, 0])
            slots.append(slot)
        return lab, slots

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   BINARY TREE / DFS", "872.",
            "Leaf-Similar Trees",
            "Different shapes, same leaves in the same order?")
        self.say("Two trees are leaf-similar if their leaves match in order.")
        self.wait(2.8)
        self.mark("02")
        card = panel(12.3, 3.3).move_to([0, -0.75, 0])
        spec_a = {k: (v, x, y - 0.75, c) for k, (v, x, y, c) in SPEC_A.items()}
        spec_b = {k: (v, x + 1.6, y - 0.75, c)
                  for k, (v, x, y, c) in SPEC_B.items()}
        nodes_a, edges_a = self.build_tree(spec_a, EDGES_A, radius=0.30)
        nodes_b, edges_b = self.build_tree(spec_b, EDGES_B, radius=0.30)
        lab_a = txt("tree A", size=25, color=BLUE, weight=BOLD, font=MONO)
        lab_a.move_to([-5.35, 0.55, 0])
        lab_b = txt("tree B", size=25, color=ORANGE, weight=BOLD, font=MONO)
        lab_b.move_to([5.55, 0.55, 0])
        self.play(FadeIn(card), FadeIn(lab_a), FadeIn(lab_b), run_time=0.5)
        self.play(LaggedStart(*[Create(e) for e in
                                list(edges_a.values()) + list(edges_b.values())],
                              lag_ratio=0.05, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in
                                list(nodes_a.values()) + list(nodes_b.values())],
                              lag_ratio=0.05, run_time=0.9))
        self.say("Tree A is bushy, tree B leans right — shapes differ.")
        self.wait(2.6)
        leaves_txt = txt("leaves of both:  2, 5, 7, 14, 16   →   true",
                         size=30, color=GREEN, weight=BOLD, font=MONO)
        leaves_txt.move_to([0, -2.62, 0])
        self.play(FadeIn(leaves_txt, shift=UP * 0.15), run_time=0.7)
        self.say("But read the leaves left to right and both give the same "
                 "list.")
        self.wait(3.2)
        self.clear(badge, title_row, hook, card, lab_a, lab_b,
                   VGroup(*nodes_a.values()), VGroup(*nodes_b.values()),
                   VGroup(*edges_a.values()), VGroup(*edges_b.values()),
                   leaves_txt)

    # -- (2)+(3) intuition + traversal animation --------------------------
    def main_scene(self):
        head = header("THE IDEA", "Depth-first, left before right, keep leaves")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes_a, edges_a = self.build_tree(SPEC_A, EDGES_A, radius=0.31)
        spec_b = {k: (v, x + 1.6, y, c) for k, (v, x, y, c) in SPEC_B.items()}
        nodes_b, edges_b = self.build_tree(spec_b, EDGES_B, radius=0.31)
        lab_a = txt("tree A", size=25, color=BLUE, weight=BOLD, font=MONO)
        lab_a.move_to([-5.55, 1.75, 0])
        lab_b = txt("tree B", size=25, color=ORANGE, weight=BOLD, font=MONO)
        lab_b.move_to([5.65, 1.75, 0])
        self.play(LaggedStart(*[Create(e) for e in
                                list(edges_a.values()) + list(edges_b.values())],
                              lag_ratio=0.04, run_time=0.7),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in
                                list(nodes_a.values()) + list(nodes_b.values())],
                              lag_ratio=0.04, run_time=0.8),
                  FadeIn(lab_a), FadeIn(lab_b))
        leaf_def = txt("leaf = no left child and no right child", size=27,
                       color=YELLOW, weight=BOLD, font=MONO)
        leaf_def.move_to([0, -1.98, 0])
        self.play(FadeIn(leaf_def, shift=UP * 0.12), run_time=0.6)
        self.say("A leaf has no children. Visit left subtrees before right "
                 "ones.")
        self.wait(3.0)
        self.play(FadeOut(leaf_def), run_time=0.45)

        lab_row_a, slots_a = self.seq_row("A leaves:", -2.05, BLUE)
        lab_row_b, slots_b = self.seq_row("B leaves:", -2.78, ORANGE)
        self.play(FadeIn(lab_row_a), FadeIn(lab_row_b),
                  LaggedStart(*[FadeIn(s) for s in slots_a + slots_b],
                              lag_ratio=0.05, run_time=0.7))
        ring = Circle(radius=0.42, stroke_color=YELLOW, stroke_width=5)
        ring.move_to(nodes_a["a10"].get_center())
        self.play(Create(ring), run_time=0.4)

        collected = {"A": [], "B": []}

        def walk(nodes, order, leaf_keys, row_y, color, tag, captions):
            """Move the ring along `order`; leaf chips fly to the row."""
            for key in order:
                self.play(ring.animate.move_to(nodes[key].get_center()),
                          run_time=0.42)
                if key in leaf_keys:
                    idx = len(collected[tag])
                    value = LEAVES[idx]
                    fly = chip(value, GREEN, 0.62)
                    fly.move_to(nodes[key].get_center())
                    target = [-4.15 + 0.82 * idx, row_y, 0]
                    self.play(FadeIn(fly, scale=0.6), run_time=0.3)
                    self.play(fly.animate.move_to(target), run_time=0.55)
                    collected[tag].append(fly)
                    self.wait(0.35)
                else:
                    self.wait(0.22)
            self.say(captions)
            self.wait(2.2)

        self.mark("04")
        self.say("Walk tree A: down the left side first, collecting leaves.")
        self.wait(1.2)
        walk(nodes_a,
             ["a10", "a4", "a2", "a6", "a5", "a7", "a12", "a14", "a16"],
             {"a2", "a5", "a7", "a14", "a16"}, -2.05, BLUE, "A",
             "Tree A leaves: two, five, seven, fourteen, sixteen.")

        self.mark("05")
        self.say("Same walk on tree B — the leaning shape changes nothing.")
        self.wait(1.2)
        walk(nodes_b,
             ["b8", "b2", "b30", "b40", "b5", "b50", "b7", "b14", "b16"],
             {"b2", "b5", "b7", "b14", "b16"}, -2.78, ORANGE, "B",
             "Tree B leaves: two, five, seven, fourteen, sixteen.")

        self.mark("06")
        self.play(FadeOut(ring), run_time=0.4)
        checks = []
        for i in range(5):
            x = -4.15 + 0.82 * i
            chk = txt("=", size=30, color=GREEN, weight=BOLD, font=MONO)
            chk.move_to([x, -2.415, 0])
            checks.append(chk)
            self.play(FadeIn(chk, scale=0.6), run_time=0.32)
            self.wait(0.25)
        verdict = txt("identical lists  →  true", size=28, color=GREEN,
                      weight=BOLD, font=MONO)
        verdict.move_to([3.15, -2.42, 0])
        self.play(FadeIn(verdict, shift=LEFT * 0.15), run_time=0.6)
        self.say("Compare position by position: every pair matches, so true.")
        self.wait(3.2)
        self.clear(head, lab_a, lab_b,
                   VGroup(*nodes_a.values()), VGroup(*nodes_b.values()),
                   VGroup(*edges_a.values()), VGroup(*edges_b.values()),
                   lab_row_a, lab_row_b, VGroup(*slots_a), VGroup(*slots_b),
                   VGroup(*collected["A"]), VGroup(*collected["B"]),
                   VGroup(*checks), verdict)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Single node, and an early mismatch")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        single_a = tnode(5, BLUE, 0.38)
        single_a.move_to([-4.6, 1.1, 0])
        single_b = tnode(5, ORANGE, 0.38)
        single_b.move_to([-2.9, 1.1, 0])
        vs = txt("vs", size=26, color=MUTED, font=MONO)
        vs.move_to([-3.75, 1.1, 0])
        r1 = txt("[5] = [5]  →  true", size=29, color=GREEN, weight=BOLD,
                 font=MONO)
        r1.move_to([0.6, 1.1, 0])
        n1 = txt("A lone root has no children, so it is its own leaf.",
                 size=26, color=MUTED)
        n1.move_to([-0.6, 0.35, 0])
        self.play(FadeIn(single_a, shift=UP * 0.12), FadeIn(vs),
                  FadeIn(single_b, shift=UP * 0.12), FadeIn(r1), run_time=0.8)
        self.say("Single node each: the root itself is the only leaf.")
        self.wait(2.6)
        self.play(FadeIn(n1), run_time=0.5)
        self.wait(1.4)

        row_a = VGroup(*[chip(v, BLUE, 0.62) for v in (2, 5, 9)]
                       ).arrange(RIGHT, buff=0.2)
        row_a.move_to([-3.6, -1.05, 0])
        row_b = VGroup(*[chip(v, ORANGE, 0.62) for v in (2, 5, 7)]
                       ).arrange(RIGHT, buff=0.2)
        row_b.move_to([-3.6, -1.95, 0])
        lab_a = txt("A:", size=27, color=BLUE, weight=BOLD, font=MONO)
        lab_a.next_to(row_a, LEFT, buff=0.35)
        lab_b = txt("B:", size=27, color=ORANGE, weight=BOLD, font=MONO)
        lab_b.next_to(row_b, LEFT, buff=0.35)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row_a],
                              lag_ratio=0.12, run_time=0.7),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row_b],
                              lag_ratio=0.12, run_time=0.7),
                  FadeIn(lab_a), FadeIn(lab_b))
        self.say("If any position differs — nine against seven — it fails.")
        self.wait(1.6)
        cross_a = SurroundingRectangle(row_a[2], color=RED, buff=0.08,
                                       stroke_width=4, corner_radius=0.12)
        cross_b = SurroundingRectangle(row_b[2], color=RED, buff=0.08,
                                       stroke_width=4, corner_radius=0.12)
        r2 = txt("9 ≠ 7  →  false", size=30, color=RED, weight=BOLD,
                 font=MONO)
        r2.move_to([1.6, -1.5, 0])
        n2 = txt("Different lengths fail too: list equality checks both.",
                 size=26, color=MUTED)
        n2.move_to([1.6, -2.35, 0])
        self.play(Create(cross_a), Create(cross_b), FadeIn(r2), run_time=0.7)
        self.wait(1.8)
        self.play(FadeIn(n2), run_time=0.5)
        self.wait(2.6)
        self.clear(head, single_a, single_b, vs, r1, n1, row_a, row_b,
                   lab_a, lab_b, cross_a, cross_b, r2, n2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Collect leaves, compare lists")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def leafSimilar(root1, root2):", YELLOW, 0),
            ("def leaves(node, out):", BLUE, 1),
            ("if not node:", INK, 2),
            ("return", INK, 3),
            ("if not node.left and not node.right:", GREEN, 2),
            ("out.append(node.val)", GREEN, 3),
            ("return", GREEN, 3),
            ("leaves(node.left, out)", BLUE, 2),
            ("leaves(node.right, out)", BLUE, 2),
            ("a, b = [], []", ORANGE, 1),
            ("leaves(root1, a); leaves(root2, b)", ORANGE, 1),
            ("return a == b", YELLOW, 1),
        ], height=4.35, size=23)
        self.play(FadeIn(card), run_time=0.5)
        self.say("The helper appends a node only when both children are "
                 "missing.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.6))
        self.wait(1.6)
        leaf_box = SurroundingRectangle(VGroup(lines[4], lines[5], lines[6]),
                                        color=GREEN, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(leaf_box), run_time=0.55)
        self.say("Left recursion runs before right, so order is preserved.")
        self.wait(3.0)
        order_box = SurroundingRectangle(VGroup(lines[7], lines[8]),
                                         color=BLUE, buff=0.1,
                                         stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(leaf_box, order_box), run_time=0.55)
        self.wait(2.2)
        self.mark("09")
        cmp_box = SurroundingRectangle(VGroup(lines[9], lines[10], lines[11]),
                                       color=YELLOW, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(order_box, cmp_box), run_time=0.55)
        self.say("Fill both lists, then one equality check decides it — "
                 "values, order, and length.")
        self.wait(3.6)
        self.play(FadeOut(cmp_box), run_time=0.4)
        self.say("Shape never enters the comparison. Only leaves do.")
        self.wait(2.6)
        self.clear(head, card, lines)
