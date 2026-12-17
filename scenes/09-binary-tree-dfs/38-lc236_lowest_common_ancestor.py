"""236. Lowest Common Ancestor of a Binary Tree -- LeetCode 75, Batch 4 (Trees).

Render a draft (720p) from the folder containing this file:
    manim -qm 38-lc236_lowest_common_ancestor.py LowestCommonAncestorVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 38-lc236_lowest_common_ancestor.py LowestCommonAncestorVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc236_narration_script.md onto this render. That voice is not Megan's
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


POS = {8: (-1.6, 1.65), 3: (-3.6, 0.85), 10: (0.4, 0.85),
       1: (-4.6, 0.05), 6: (-2.6, 0.05), 14: (1.4, -0.05),
       4: (-3.5, -0.85), 7: (-1.7, -0.85), 13: (0.6, -0.95)}
EDGES = [(8, 3), (8, 10), (3, 1), (3, 6), (6, 4), (6, 7),
         (10, 14), (14, 13)]
ORDER = [8, 3, 10, 1, 6, 14, 4, 7, 13]
COLORS = {1: ORANGE, 7: YELLOW}


class LowestCommonAncestorVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("236. Lowest Common Ancestor of a Binary Tree — solved.",
                     "Both sides report?\nThis node is the answer.",
                     ["p", "↑", "LCA", "↑", "q"],
                     [ORANGE, MUTED, GREEN, MUTED, YELLOW],
                     "recursion depth = height h; skewed tree O(n)")

    def bubble(self, v, text, color, dx=0.75, dy=0.42):
        t = txt(text, size=25, color=color, weight=BOLD, font=MONO)
        bg = RoundedRectangle(corner_radius=0.12, width=t.width + 0.3,
                              height=0.52, stroke_color=color, stroke_width=2,
                              fill_color=PANEL, fill_opacity=0.95)
        cx, cy = POS[v][0] + dx, POS[v][1] + dy
        bg.move_to([cx, cy, 0]); t.move_to([cx, cy, 0])
        return VGroup(bg, t)

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE DFS", "236.",
            "Lowest Common Ancestor of a Binary Tree",
            "Two targets, one tree — where do their paths to the root meet?")
        self.say("Find the deepest node that is an ancestor of both target "
                 "nodes.")
        self.wait(5.2)
        self.mark("02")
        pos = {v: (x - 0.7, y - 1.25) for v, (x, y) in POS.items()}
        nodes, elines = self.make_tree(pos, EDGES, COLORS, radius=0.35)
        self.show_tree(nodes, elines, ORDER)
        up1 = [self.hl_edge(pos, 3, 1, ORANGE), self.hl_edge(pos, 8, 3, ORANGE)]
        up7 = [self.hl_edge(pos, 6, 7, YELLOW), self.hl_edge(pos, 3, 6, YELLOW),
               self.hl_edge(pos, 8, 3, YELLOW, 4)]
        ring = self.ring_at(pos, 3, GREEN, 0.52)
        ans = VGroup(
            txt("p = 1    q = 7", size=28, color=INK, weight=BOLD, font=MONO),
            txt("paths meet first at node 3", size=27, color=GREEN,
                weight=BOLD),
            txt("→  lowest common ancestor = 3", size=27, color=GREEN,
                weight=BOLD),
            txt("node 8 is also a common ancestor —", size=25, color=MUTED),
            txt("but not the lowest one", size=25, color=MUTED),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        ans.move_to([3.75, -0.95, 0])
        self.play(LaggedStart(*[Create(h) for h in up1], lag_ratio=0.25,
                              run_time=0.9),
                  LaggedStart(*[Create(h) for h in up7], lag_ratio=0.25,
                              run_time=0.9))
        self.play(Create(ring), FadeIn(ans, shift=LEFT * 0.15), run_time=0.7)
        self.say("Targets one and seven: their paths to the root first meet "
                 "at node three.")
        self.wait(6.2)
        self.clear(badge, title_row, hook, VGroup(*nodes.values()),
                   VGroup(*elines.values()), VGroup(*up1), VGroup(*up7),
                   ring, ans)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Ask each subtree: did you find a target?")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, elines = self.make_tree(POS, EDGES, COLORS)
        self.show_tree(nodes, elines, ORDER)
        legend = VGroup(
            txt("return a target  →  found one below", size=25, color=GREEN,
                weight=BOLD),
            txt("return None      →  nothing down here", size=25, color=MUTED,
                weight=BOLD),
            txt("both sides report →  this node is the LCA", size=25,
                color=YELLOW, weight=BOLD),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        legend.scale_to_fit_width(4.85)
        legend.move_to([3.9, 0.45, 0])
        self.play(FadeIn(legend, shift=LEFT * 0.15), run_time=0.6)
        self.say("Recursion asks every subtree one question: is a target "
                 "hiding down there?")
        self.wait(4.0)
        self.say("A subtree answers with the target it found, or None.")
        self.wait(3.4)

        self.mark("04")
        b1 = self.bubble(1, "↑ 1", ORANGE, dx=-0.15, dy=0.62)
        b4 = self.bubble(4, "↑ None", MUTED, dx=-0.55, dy=-0.55)
        b7 = self.bubble(7, "↑ 7", YELLOW, dx=0.62, dy=-0.5)
        ring1 = self.ring_at(POS, 1, ORANGE)
        ring7 = self.ring_at(POS, 7, YELLOW)
        self.play(Create(ring1), FadeIn(b1, shift=UP * 0.15), run_time=0.7)
        self.say("Node one is target p, so it reports itself upward.")
        self.wait(3.2)
        self.play(FadeIn(b4, shift=UP * 0.15), Create(ring7),
                  FadeIn(b7, shift=UP * 0.15), run_time=0.7)
        self.say("Node four reports None. Node seven is target q, so it "
                 "reports seven.")
        self.wait(4.6)

        self.mark("05")
        b6 = self.bubble(6, "↑ 7", YELLOW, dx=0.72, dy=0.35)
        hl67 = self.hl_edge(POS, 6, 7, YELLOW)
        self.play(Create(hl67), FadeIn(b6, shift=UP * 0.15), run_time=0.7)
        self.say("Node six heard only from its right side, so it passes "
                 "seven further up.")
        self.wait(3.8)
        b13 = self.bubble(13, "↑ None", MUTED, dx=-0.2, dy=-0.6)
        b10 = self.bubble(10, "↑ None", MUTED, dx=0.95, dy=0.45)
        self.play(FadeIn(b13, shift=UP * 0.15), run_time=0.6)
        self.play(FadeIn(b10, shift=UP * 0.15), run_time=0.6)
        self.say("The whole right side of the root finds nothing: None "
                 "bubbles up.")
        self.wait(3.8)

        self.mark("06")
        hl31 = self.hl_edge(POS, 3, 1, ORANGE)
        hl36 = self.hl_edge(POS, 3, 6, YELLOW)
        ring3 = self.ring_at(POS, 3, GREEN, 0.55)
        verdict = VGroup(
            txt("node 3:  left = 1,  right = 7", size=27, color=INK,
                weight=BOLD, font=MONO),
            txt("both sides reported a target!", size=27, color=GREEN,
                weight=BOLD),
            txt("→  node 3 is the LCA", size=28, color=GREEN, weight=BOLD),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        verdict.scale_to_fit_width(4.85)
        verdict.move_to([3.9, -1.75, 0])
        self.play(Create(hl31), Create(hl36), run_time=0.8)
        self.say("At node three, the left reports one and the right reports "
                 "seven.")
        self.wait(3.4)
        self.play(Create(ring3), FadeIn(verdict, shift=LEFT * 0.15),
                  run_time=0.7)
        self.say("Both sides found a target, so node three itself is the "
                 "lowest common ancestor.")
        self.wait(4.0)
        b8 = self.bubble(8, "↑ 3", GREEN, dx=0.75, dy=0.45)
        self.play(FadeIn(b8, shift=UP * 0.15), run_time=0.6)
        self.say("The root just passes node three up as the final answer.")
        self.wait(3.4)
        self.clear(head, VGroup(*nodes.values()), VGroup(*elines.values()),
                   legend, b1, b4, b7, b6, b13, b10, b8, ring1, ring7,
                   ring3, hl67, hl31, hl36, verdict)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "When one target is the ancestor")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        pos = {3: (-4.2, 0.75), 1: (-5.2, -0.15), 6: (-3.2, -0.15),
               7: (-2.5, -1.05)}
        nodes, elines = self.make_tree(pos, [(3, 1), (3, 6), (6, 7)],
                                       {3: ORANGE, 7: YELLOW}, radius=0.38)
        ring3 = self.ring_at(pos, 3, GREEN, 0.55)
        t1 = VGroup(txt("p = 3,  q = 7", size=28, weight=BOLD, font=MONO),
                    txt("node 3 is a target AND an ancestor of 7", size=26,
                        color=GREEN, weight=BOLD),
                    txt("→  answer is 3, returned immediately", size=26,
                        color=GREEN, weight=BOLD),
                    txt("no need to explore below a target", size=25,
                        color=MUTED)).arrange(DOWN, buff=0.22,
                                              aligned_edge=LEFT)
        t1.move_to([1.9, 0.55, 0])
        self.play(LaggedStart(*[Create(e) for e in elines.values()],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(n) for n in nodes.values()],
                              lag_ratio=0.12, run_time=0.8))
        self.play(Create(ring3), FadeIn(t1, shift=LEFT * 0.15), run_time=0.7)
        self.say("If p is three and q is seven, three is itself the answer: "
                 "a node is its own ancestor here.")
        self.wait(4.6)
        t2 = VGroup(txt("both targets in one subtree?", size=27, color=YELLOW,
                        weight=BOLD),
                    txt("the other side returns None, and the found node "
                        "keeps bubbling up", size=26, color=MUTED),
                    ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        if t2.width > 11.5:
            t2.scale_to_fit_width(11.5)
        t2.move_to([0.3, -2.05, 0])
        self.play(FadeIn(t2, shift=UP * 0.12), run_time=0.6)
        self.say("Both targets on one side is fine too: the empty side "
                 "returns None.")
        self.wait(5.0)
        self.clear(head, VGroup(*nodes.values()), VGroup(*elines.values()),
                   ring3, t1, t2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Six lines of recursion")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def lowestCommonAncestor(root, p, q):", YELLOW, 0),
            ("if not root or root is p or root is q:", ORANGE, 1),
            ("return root      # empty, or we ARE a target", ORANGE, 2),
            ("left  = lowestCommonAncestor(root.left,  p, q)", BLUE, 1),
            ("right = lowestCommonAncestor(root.right, p, q)", BLUE, 1),
            ("if left and right:", INK, 1),
            ("return root      # targets split here: LCA!", GREEN, 2),
            ("return left or right   # pass up whatever was found", GREEN, 1),
        ], height=3.7, size=24)
        note = txt("assumes both targets exist in the tree; "
                   "compare nodes by identity",
                   size=24, color=MUTED)
        note.move_to([0, -2.55, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.say("Base case first: an empty subtree, or a node that is "
                 "itself a target, returns itself.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.2),
                  FadeIn(note))
        self.wait(3.2)
        box = SurroundingRectangle(VGroup(lines[1], lines[2]), color=ORANGE,
                                   buff=0.09, stroke_width=3.5,
                                   corner_radius=0.08)
        self.play(Create(box), run_time=0.5)
        self.say("That one line handles the ancestor case: a target never "
                 "searches below itself.")
        self.wait(4.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7]),
                                    color=GREEN, buff=0.09, stroke_width=3.5,
                                    corner_radius=0.08)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Ask both children. If both report back, this node is the "
                 "split point: the LCA.")
        self.wait(5.8)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Otherwise pass up whichever side found something, or None.")
        self.wait(3.4)
        self.clear(head, card, lines, note)
