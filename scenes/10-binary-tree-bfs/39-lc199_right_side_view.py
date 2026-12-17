"""
199. Binary Tree Right Side View -- LeetCode 75, Batch 4 (Trees), seq 39.

Render a draft (720p) from the folder containing this file:
    manim -qm 39-lc199_right_side_view.py RightSideViewVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 39-lc199_right_side_view.py RightSideViewVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc199_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, DashedLine, FadeIn,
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
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > size - 0.12:
        lab.scale_to_fit_width(size - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def node(value, color=BLUE, radius=0.38):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > 2 * radius - 0.14:
        lab.scale_to_fit_width(2 * radius - 0.14)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def code_card(lines_spec, width=11.6, height=4.1, size=25, cy=-0.2):
    card = panel(width, height).move_to([0, cy, 0])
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


# Our own example tree, level by level (left to right).
# Level 4's only node (8) is a LEFT child -- the key insight.
LEVELS = [[4], [2, 7], [1, 3, 6, 9], [8]]
REL_X = [[0.0], [-1.6, 1.6], [-2.4, -0.8, 0.8, 2.4], [-1.5]]
EDGES = [((0, 0), (1, 0)), ((0, 0), (1, 1)),
         ((1, 0), (2, 0)), ((1, 0), (2, 1)),
         ((1, 1), (2, 2)), ((1, 1), (2, 3)),
         ((2, 1), (3, 0))]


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

    def build_tree(self, cx, top_y, dy, radius=0.38):
        """Returns (nodes_by_level, edges_group, positions_by_level)."""
        pos = [[(cx + REL_X[l][i], top_y - l * dy)
                for i in range(len(LEVELS[l]))] for l in range(4)]
        nodes = []
        for l in range(4):
            row = []
            for i, v in enumerate(LEVELS[l]):
                nd = node(v, BLUE, radius)
                nd.move_to([pos[l][i][0], pos[l][i][1], 0])
                row.append(nd)
            nodes.append(row)
        edges = VGroup()
        for (l1, i1), (l2, i2) in EDGES:
            edges.add(Line([pos[l1][i1][0], pos[l1][i1][1] - radius, 0],
                           [pos[l2][i2][0], pos[l2][i2][1] + radius, 0],
                           color=MUTED, stroke_width=3))
        return nodes, edges, pos

    def wrap_up(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each node enters and leaves the queue once",
                              BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(w)",
                               "w = widest level held in the queue",
                               ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time — every node is queued exactly once.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Space is the widest level sitting in the queue.")
        self.wait(2.6)
        row = VGroup(*[chip(v, GREEN, 0.58) for v in [4, 7, 9, 8]]
                     ).arrange(RIGHT, buff=0.12)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Breadth-first, level by level:\nthe last node wins.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt("199. Binary Tree Right Side View — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end,
                   run_time=0.9)
        self.wait(0.4)


class RightSideViewVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up()

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE / BFS", "199.",
            "Binary Tree Right Side View",
            "Stand on the right of the tree. Which nodes can you see?")
        self.say("Imagine looking at the tree from the right-hand side.")
        nodes, edges, pos = self.build_tree(-1.9, 0.45, 0.88, radius=0.34)
        flat = [nd for row in nodes for nd in row]
        self.play(FadeIn(edges), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in flat],
                              lag_ratio=0.07, run_time=1.0))
        self.wait(1.6)
        self.mark("02")
        # Sight lines from the right hit the last node of each level.
        sights = VGroup()
        for l in range(4):
            x, y = pos[l][-1]
            sights.add(DashedLine([2.6, y, 0], [x + 0.45, y, 0],
                                  color=ORANGE, stroke_width=3))
        eye2 = txt("← view from the right", size=25, color=ORANGE,
                   weight=BOLD)
        eye2.move_to([4.5, 0.98, 0])
        self.play(LaggedStart(*[Create(s) for s in sights],
                              lag_ratio=0.2, run_time=1.2),
                  FadeIn(eye2, shift=LEFT * 0.15))
        last_rings = VGroup(*[SurroundingRectangle(
            nodes[l][-1], color=GREEN, buff=0.08, stroke_width=4,
            corner_radius=0.14) for l in range(4)])
        self.play(Create(last_rings), run_time=0.7)
        self.say("Each level hides behind its rightmost node: 4, 7, 9, 8.")
        ans = VGroup(txt("answer", size=24, color=MUTED, weight=BOLD),
                     VGroup(*[chip(v, GREEN, 0.58) for v in [4, 7, 9, 8]]
                            ).arrange(RIGHT, buff=0.12)
                     ).arrange(DOWN, buff=0.18)
        ans.move_to([4.35, -1.15, 0])
        self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.7)
        self.wait(3.4)
        note = txt("But wait — 8 hangs on the LEFT. Why is it visible?",
                   size=28, color=YELLOW, weight=BOLD)
        note.move_to([-1.9, -2.62, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(2.8)
        self.clear(badge, title_row, hook, edges, VGroup(*flat), sights,
                   eye2, last_rings, ans, note)

    # -- (2)+(3) intuition + BFS animation --------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "BFS: the last node of each level")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cx, top_y, dy = -2.0, 1.72, 1.0
        nodes, edges, pos = self.build_tree(cx, top_y, dy)
        bands = []
        band_labels = []
        for l in range(4):
            band = RoundedRectangle(
                corner_radius=0.16, width=6.3, height=0.92,
                stroke_color=PANEL_EDGE, stroke_width=2,
                fill_color=PANEL, fill_opacity=0.45)
            band.move_to([cx, top_y - l * dy, 0])
            bands.append(band)
            lab = txt(f"L{l + 1}", size=24, color=MUTED, weight=BOLD,
                      font=MONO)
            lab.move_to([cx - 3.55, top_y - l * dy, 0])
            band_labels.append(lab)
        flat = [nd for row in nodes for nd in row]
        self.play(FadeIn(VGroup(*bands)), FadeIn(VGroup(*band_labels)),
                  FadeIn(edges), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in flat],
                              lag_ratio=0.06, run_time=0.9))
        # Result panel on the right.
        panel_box = panel(3.5, 4.15).move_to([4.35, 0.15, 0])
        panel_title = txt("visible from right", size=25, color=GREEN,
                          weight=BOLD)
        panel_title.move_to([4.35, 1.92, 0])
        slots = []
        for l in range(4):
            slot = RoundedRectangle(corner_radius=0.12, width=0.72,
                                    height=0.72, stroke_color=PANEL_EDGE,
                                    stroke_width=2, fill_opacity=0)
            slot.move_to([3.65, 1.25 - l * 0.8, 0])
            lab = txt(f"L{l + 1}", size=22, color=MUTED, font=MONO)
            lab.move_to([4.55, 1.25 - l * 0.8, 0])
            slots.append(VGroup(slot, lab))
        ans_text = txt("ans = [ ]", size=27, color=YELLOW, weight=BOLD,
                       font=MONO)
        ans_text.move_to([4.35, -1.68, 0])
        self.play(FadeIn(panel_box), FadeIn(panel_title),
                  FadeIn(VGroup(*slots)), FadeIn(ans_text), run_time=0.7)
        # Queue strip along the bottom.
        q_panel = panel(12.4, 0.82).move_to([0, -2.45, 0])
        q_label = txt("queue →", size=26, color=ORANGE, weight=BOLD,
                      font=MONO)
        q_label.move_to([-5.35, -2.45, 0])
        q_note = txt("one level at a time", size=24, color=MUTED)
        q_note.move_to([4.35, -2.45, 0])
        self.play(FadeIn(q_panel), FadeIn(q_label), FadeIn(q_note),
                  run_time=0.6)
        self.say("Breadth-first search hands us one whole level at a time.")
        self.wait(3.0)

        result = []
        result_chips = []
        queue_chips = []

        def set_queue(values, color=ORANGE):
            nonlocal queue_chips
            new = []
            for i, v in enumerate(values):
                c = chip(v, color, 0.54)
                c.move_to([-4.1 + i * 0.7, -2.45, 0])
                new.append(c)
            anims = [FadeOut(c) for c in queue_chips]
            anims += [FadeIn(c, shift=UP * 0.1) for c in new]
            if anims:
                self.play(*anims, run_time=0.55)
            queue_chips = new

        def process_level(l, caption, extra_wait=1.2):
            nonlocal ans_text
            self.say(caption)
            self.play(bands[l].animate.set_stroke(ORANGE, width=4)
                      .set_fill(ORANGE, opacity=0.10),
                      band_labels[l].animate.set_color(ORANGE),
                      run_time=0.5)
            set_queue(LEVELS[l])
            self.wait(0.9)
            for i, nd in enumerate(nodes[l]):
                last = i == len(nodes[l]) - 1
                ring = SurroundingRectangle(
                    nd, color=GREEN if last else YELLOW, buff=0.08,
                    stroke_width=4.5, corner_radius=0.14)
                self.play(Create(ring),
                          queue_chips[i].animate.set_opacity(0.35),
                          run_time=0.45)
                self.wait(0.55 if not last else 0.8)
                if last:
                    result.append(LEVELS[l][i])
                    fly = chip(LEVELS[l][i], GREEN, 0.62)
                    fly.move_to(nd.get_center())
                    self.add(fly)
                    self.play(fly.animate.move_to(
                        [3.65, 1.25 - l * 0.8, 0]), run_time=0.85)
                    result_chips.append(fly)
                    new_ans = txt(
                        "ans = [" + ", ".join(str(v) for v in result) + "]",
                        size=27, color=YELLOW, weight=BOLD, font=MONO)
                    new_ans.move_to([4.35, -1.68, 0])
                    self.play(FadeOut(ans_text), FadeIn(new_ans),
                              run_time=0.45)
                    ans_text = new_ans
                self.play(FadeOut(ring), run_time=0.3)
            self.play(bands[l].animate.set_stroke(GREEN, width=2.5)
                      .set_fill(GREEN, opacity=0.07),
                      band_labels[l].animate.set_color(GREEN),
                      run_time=0.5)
            self.wait(extra_wait)

        self.mark("04")
        process_level(0, "Level 1: just the root. Last — and only — is 4.")
        process_level(1, "Level 2: visit 2, then 7. Seven is last, so "
                         "seven is visible.", extra_wait=1.6)
        self.mark("05")
        process_level(2, "Level 3: 1, 3, 6, 9. Nine is last on the "
                         "level, so nine joins the answer.",
                      extra_wait=1.8)
        self.mark("06")
        process_level(3, "Level 4: only node 8 — a LEFT child, but "
                         "nothing blocks it.", extra_wait=0.8)
        self.say("That is the key insight: last on its level, wherever "
                 "it hangs.")
        ring8 = SurroundingRectangle(nodes[3][0], color=YELLOW, buff=0.1,
                                     stroke_width=5, corner_radius=0.16)
        self.play(Create(ring8), run_time=0.55)
        self.wait(3.0)
        set_queue([])
        self.say("Queue empty — answer [4, 7, 9, 8].")
        self.wait(2.4)
        self.clear(head, VGroup(*bands), VGroup(*band_labels), edges,
                   VGroup(*flat), panel_box, panel_title, VGroup(*slots),
                   VGroup(*result_chips), ans_text, q_panel, q_label,
                   q_note, ring8)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Empty, single, left-skewed")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        empty = txt("root = None", size=30, color=MUTED, weight=BOLD,
                    font=MONO)
        empty.move_to([-3.3, 1.5, 0])
        e_out = txt("→  [ ]", size=30, color=GREEN, weight=BOLD, font=MONO)
        e_out.next_to(empty, RIGHT, buff=0.7)
        e_note = txt("no levels, nothing to see", size=25, color=MUTED)
        e_note.next_to(e_out, RIGHT, buff=0.7)
        self.play(FadeIn(empty, shift=UP * 0.12), FadeIn(e_out),
                  FadeIn(e_note), run_time=0.8)
        self.say("Empty tree: return an empty list straight away.")
        self.wait(2.8)

        single = node(6, BLUE, 0.38)
        single.move_to([-3.3, 0.6, 0])
        s_out = txt("→  [6]", size=30, color=GREEN, weight=BOLD, font=MONO)
        s_out.next_to(single, RIGHT, buff=0.7)
        s_note = txt("one level, one node, it is last", size=25,
                     color=MUTED)
        s_note.next_to(s_out, RIGHT, buff=0.7)
        self.play(FadeIn(single, shift=UP * 0.12), FadeIn(s_out),
                  FadeIn(s_note), run_time=0.8)
        self.say("Single node: it is the last of its only level.")
        self.wait(2.8)

        chain_vals = [3, 2, 1]
        chain_nodes = []
        chain_edges = VGroup()
        for i, v in enumerate(chain_vals):
            nd = node(v, BLUE, 0.36)
            nd.move_to([-3.1 - i * 0.75, -0.85 - i * 0.58, 0])
            chain_nodes.append(nd)
        for i in range(2):
            p1 = chain_nodes[i].get_center()
            p2 = chain_nodes[i + 1].get_center()
            chain_edges.add(Line([p1[0] - 0.2, p1[1] - 0.3, 0],
                                 [p2[0] + 0.2, p2[1] + 0.3, 0],
                                 color=MUTED, stroke_width=3))
        c_lab = txt("left-skewed chain", size=25, color=MUTED)
        c_lab.move_to([-4.55, -0.18, 0])
        c_out = txt("→  [3, 2, 1]", size=30, color=GREEN, weight=BOLD,
                    font=MONO)
        c_out.move_to([-0.9, -1.45, 0])
        c_note = txt("every node is alone on its level,\nso every node "
                     "is visible", size=25, color=MUTED)
        c_note.move_to([3.95, -1.45, 0])
        self.play(FadeIn(c_lab), FadeIn(chain_edges),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.1)
                                for n in chain_nodes],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(c_out), FadeIn(c_note), run_time=0.9)
        self.say("Left-skewed: one node per level, so all of them show.")
        self.wait(3.2)
        self.clear(head, empty, e_out, e_note, single, s_out, s_note,
                   c_lab, chain_edges, VGroup(*chain_nodes), c_out, c_note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Snapshot the level size")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def rightSideView(root):", YELLOW, 0),
            ("if not root: return []", MUTED, 1),
            ("q = deque([root]); ans = []", ORANGE, 1),
            ("while q:", INK, 1),
            ("size = len(q)        # this level only", YELLOW, 2),
            ("for i in range(size):", INK, 2),
            ("node = q.popleft()", BLUE, 3),
            ("if i == size - 1:    # last on level", GREEN, 3),
            ("ans.append(node.val)", GREEN, 4),
            ("if node.left:  q.append(node.left)", INK, 3),
            ("if node.right: q.append(node.right)", INK, 3),
            ("return ans", YELLOW, 1),
        ], height=4.8, size=22, cy=-0.3)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Queue starts with the root; ans collects one value "
                 "per level.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.6))
        self.wait(1.6)
        size_box = SurroundingRectangle(lines[4], color=YELLOW, buff=0.09,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(size_box), run_time=0.55)
        self.say("Snapshot size first — children pushed now belong to "
                 "the NEXT level.")
        self.wait(3.4)
        self.mark("09")
        last_box = SurroundingRectangle(VGroup(lines[7], lines[8]),
                                        color=GREEN, buff=0.09,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(size_box, last_box), run_time=0.55)
        self.say("Index size minus one is the last node popped — "
                 "append its value.")
        self.wait(3.4)
        self.play(FadeOut(last_box), run_time=0.4)
        self.say("Then queue left and right children, in that order, "
                 "and repeat.")
        self.wait(3.2)
        self.clear(head, card, lines)
