"""
328. Odd Even Linked List -- LeetCode 75, Batch 3 (Linked List), seq 30.

Render a draft (720p) from the folder containing this file:
    manim -qm 30-lc328_odd_even_linked_list.py OddEvenLinkedListVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 30-lc328_odd_even_linked_list.py OddEvenLinkedListVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc328_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, CurvedArrow,
    FadeIn, FadeOut, FadeTransform, LaggedStart, Line, RoundedRectangle,
    Scene, SurroundingRectangle, Text, Triangle, VGroup, Write,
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

    def wrap_up(self, end_text, recap_text, row_values, row_colors):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each node visited a constant number of times",
                              BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "a few pointers; arrows are rewired in place",
                               ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, constant extra space — no new nodes.")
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


class OddEvenLinkedListVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("328. Odd Even Linked List — solved.",
                     "Split by position,\nthen stitch the chains.",
                     [1, 3, 5, 2, 4, 6],
                     [BLUE, BLUE, BLUE, ORANGE, ORANGE, ORANGE])

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   LINKED LIST", "328.",
            "Odd Even Linked List",
            "Odd positions first, even positions after — values don't matter.")
        self.say("Group the nodes by position: odds first, then evens.")
        self.wait(2.6)
        self.mark("02")
        card = panel(11.9, 2.5).move_to([0, -0.2, 0])
        xs = [-5.45 + 0.94 * k for k in range(6)]
        src, src_ar = self.chain([1, 2, 3, 4, 5, 6],
                                 [BLUE, ORANGE] * 3, xs, 0.35, 0.36)
        dst, dst_ar = self.chain([1, 3, 5, 2, 4, 6],
                                 [BLUE, BLUE, BLUE, ORANGE, ORANGE, ORANGE],
                                 [x + 6.2 for x in xs], 0.35, 0.36)
        labels = VGroup(
            txt("1 → 2 → 3 → 4 → 5 → 6", size=24, color=BLUE, font=MONO),
            txt("1 → 3 → 5 → 2 → 4 → 6", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=2.2)
        labels.move_to([0, -0.85, 0])
        mid_arrow = Arrow(LEFT * 0.25, RIGHT * 0.25, color=YELLOW, buff=0,
                          stroke_width=6)
        mid_arrow.move_to([0.05, 0.35, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in src],
                              lag_ratio=0.08, run_time=0.8),
                  *[Create(a) for a in src_ar],
                  FadeIn(mid_arrow), FadeIn(labels))
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.12) for n in dst],
                              lag_ratio=0.08, run_time=0.8),
                  *[Create(a) for a in dst_ar])
        self.say("One, two, three, four, five, six becomes one, three, five, "
                 "then two, four, six.")
        self.wait(2.8)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Position decides, not the value inside the node.", size=29),
            txt("Keep each group's order. Rewire arrows — build no new nodes.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.3, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Same nodes, new arrows. Two chains, then one stitch.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, VGroup(*src), VGroup(*dst),
                   VGroup(*src_ar), VGroup(*dst_ar),
                   mid_arrow, labels, problem)

    # -- (2)+(3) intuition + main animation -------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Two chains hiding in one list")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        xs = [-4.6 + 1.84 * k for k in range(6)]
        y = 0.55
        nodes, arrows = self.chain([1, 2, 3, 4, 5, 6],
                                   [BLUE, ORANGE] * 3, xs, y)
        pos = VGroup()
        for k, x in enumerate(xs):
            t = txt(f"pos {k + 1}", size=21,
                    color=BLUE if k % 2 == 0 else ORANGE, font=MONO)
            t.move_to([x, y - 0.78, 0])
            pos.add(t)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[Create(a) for a in arrows],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(pos))
        self.say("Blue nodes sit at odd positions, orange at even positions.")
        self.wait(2.6)
        odd_ptr = pointer("odd", BLUE, flip=True)
        odd_ptr.next_to(nodes[0], UP, buff=0.3)
        even_ptr = pointer("even", ORANGE)
        even_ptr.next_to(nodes[1], DOWN, buff=0.55)
        even_head = pointer("even_head", YELLOW, flip=True)
        even_head.next_to(nodes[1], UP, buff=0.3)
        self.play(FadeIn(odd_ptr, shift=DOWN * 0.15),
                  FadeIn(even_ptr, shift=UP * 0.15),
                  FadeIn(even_head, shift=DOWN * 0.15), run_time=0.6)
        self.say("odd starts at node one, even at node two. Remember even's "
                 "head — we will need it at the end.")
        self.wait(3.2)

        self.mark("04")
        # Round 1: odd.next jumps over 2 to 3; even.next jumps over 3 to 4.
        jump1 = CurvedArrow([xs[0] + 0.3, y + 0.42, 0],
                            [xs[2] - 0.3, y + 0.42, 0],
                            color=BLUE, stroke_width=4.5, angle=-0.9)
        self.say("odd.next skips over node two and lands on node three.")
        self.play(Create(jump1), arrows[0].animate.set_opacity(0.18),
                  run_time=0.9)
        self.wait(1.6)
        jump2 = CurvedArrow([xs[1] + 0.3, y - 0.42, 0],
                            [xs[3] - 0.3, y - 0.42, 0],
                            color=ORANGE, stroke_width=4.5, angle=0.9)
        self.say("even.next skips over node three and lands on node four.")
        self.play(Create(jump2), arrows[1].animate.set_opacity(0.18),
                  run_time=0.9)
        self.wait(1.6)
        self.play(odd_ptr.animate.next_to(nodes[2], UP, buff=0.3),
                  even_ptr.animate.next_to(nodes[3], DOWN, buff=0.55),
                  run_time=0.6)
        self.say("Both pointers step forward to their new tails.")
        self.wait(2.2)

        self.mark("05")
        jump3 = CurvedArrow([xs[2] + 0.3, y + 0.42, 0],
                            [xs[4] - 0.3, y + 0.42, 0],
                            color=BLUE, stroke_width=4.5, angle=-0.9)
        self.say("Again: odd.next jumps from three to five.")
        self.play(Create(jump3), arrows[2].animate.set_opacity(0.18),
                  run_time=0.9)
        self.wait(1.4)
        jump4 = CurvedArrow([xs[3] + 0.3, y - 0.42, 0],
                            [xs[5] - 0.3, y - 0.42, 0],
                            color=ORANGE, stroke_width=4.5, angle=0.9)
        self.say("even.next jumps from four to six. Node six points to null.")
        self.play(Create(jump4), arrows[3].animate.set_opacity(0.18),
                  run_time=0.9)
        null_lab = txt("→ null", size=24, color=MUTED, font=MONO)
        null_lab.next_to(nodes[5], RIGHT, buff=0.25)
        self.play(FadeIn(null_lab), arrows[4].animate.set_opacity(0.18),
                  run_time=0.5)
        self.wait(1.8)
        self.play(odd_ptr.animate.next_to(nodes[4], UP, buff=0.3),
                  even_ptr.animate.next_to(nodes[5], DOWN, buff=0.55),
                  run_time=0.6)
        self.say("even is out of nodes, so the loop stops.")
        self.wait(2.2)

        self.mark("06")
        # Separate the two chains into rows, then stitch and merge.
        odd_xs = [-3.6, -1.2, 1.2]
        even_xs = [-3.6, -1.2, 1.2]
        self.say("Now the list is really two chains: blue odds, orange evens.")
        self.play(FadeOut(VGroup(*arrows)), FadeOut(jump1), FadeOut(jump2),
                  FadeOut(jump3), FadeOut(jump4), FadeOut(pos),
                  FadeOut(even_head), FadeOut(null_lab), run_time=0.6)
        moves = []
        for node_i, nx in zip([0, 2, 4], odd_xs):
            moves.append(nodes[node_i].animate.move_to([nx, 1.35, 0]))
        for node_i, nx in zip([1, 3, 5], even_xs):
            moves.append(nodes[node_i].animate.move_to([nx, -0.75, 0]))
        self.play(*moves, run_time=1.3)
        odd_ar = [link([odd_xs[k] + 0.44, 1.35, 0],
                       [odd_xs[k + 1] - 0.44, 1.35, 0], BLUE)
                  for k in range(2)]
        even_ar = [link([even_xs[k] + 0.44, -0.75, 0],
                        [even_xs[k + 1] - 0.44, -0.75, 0], ORANGE)
                   for k in range(2)]
        row_labels = VGroup(txt("odd chain", size=24, color=BLUE,
                                weight=BOLD),
                            txt("even chain", size=24, color=ORANGE,
                                weight=BOLD))
        row_labels[0].move_to([-5.6, 1.35, 0])
        row_labels[1].move_to([-5.6, -0.75, 0])
        self.play(*[Create(a) for a in odd_ar + even_ar],
                  FadeIn(row_labels),
                  odd_ptr.animate.next_to(nodes[4], UP, buff=0.3),
                  even_ptr.animate.next_to(nodes[1], DOWN, buff=0.4),
                  run_time=0.8)
        self.wait(2.0)
        stitch = CurvedArrow([odd_xs[2] + 0.35, 1.05, 0],
                             [even_xs[0] - 0.35, -0.45, 0],
                             color=GREEN, stroke_width=5, angle=0.55)
        self.say("One stitch: the odd tail points to even_head, node two.")
        self.play(Create(stitch), run_time=1.0)
        self.wait(2.2)
        final_xs = [-4.6 + 1.84 * k for k in range(6)]
        order = [0, 2, 4, 1, 3, 5]
        self.play(FadeOut(VGroup(*odd_ar, *even_ar)), FadeOut(stitch),
                  FadeOut(row_labels), FadeOut(odd_ptr), FadeOut(even_ptr),
                  run_time=0.5)
        self.play(*[nodes[order[k]].animate.move_to([final_xs[k], 0.35, 0])
                    for k in range(6)], run_time=1.3)
        final_ar = [link([final_xs[k] + 0.44, 0.35, 0],
                         [final_xs[k + 1] - 0.44, 0.35, 0], GREEN)
                    for k in range(5)]
        done_ring = SurroundingRectangle(
            VGroup(*[nodes[i] for i in order]), color=GREEN, buff=0.16,
            stroke_width=4, corner_radius=0.2)
        self.play(*[Create(a) for a in final_ar], run_time=0.8)
        self.play(Create(done_ring), run_time=0.55)
        self.say("Done: one, three, five, two, four, six — order kept inside "
                 "each group.")
        self.wait(2.8)
        self.clear(head, VGroup(*nodes), VGroup(*final_ar), done_ring)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "One node, or just two")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        n1, _ = self.chain([7], [BLUE], [-3.4], 1.15)
        l1 = txt("→  [7]  unchanged", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l1.next_to(n1[0], RIGHT, buff=0.6)
        note1 = txt("even is null at once; the loop body never runs.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(FadeIn(n1[0], shift=UP * 0.12), FadeIn(l1), run_time=0.8)
        self.say("A single node is already grouped. even starts as null.")
        self.wait(2.6)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.8)

        n2, a2 = self.chain([7, 8], [BLUE, ORANGE], [-3.9, -2.2], -0.85)
        l2 = txt("→  [7, 8]  unchanged", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l2.next_to(n2[1], RIGHT, buff=0.6)
        note2 = txt("odd tail already points at even_head; stitch is a no-op.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.65, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in n2],
                              lag_ratio=0.12, run_time=0.8),
                  Create(a2[0]), FadeIn(l2))
        self.say("Two nodes: one odd, one even — already in the right order.")
        self.wait(2.6)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)
        self.clear(head, VGroup(*n1), l1, note1, VGroup(*n2), VGroup(*a2),
                   l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Jump, step, stitch")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def oddEvenList(head):", YELLOW, 0),
            ("if not head: return head", MUTED, 1),
            ("odd, even = head, head.next", INK, 1),
            ("even_head = even", YELLOW, 1),
            ("while even and even.next:", ORANGE, 1),
            ("odd.next = even.next", BLUE, 2),
            ("odd = odd.next", BLUE, 2),
            ("even.next = odd.next", ORANGE, 2),
            ("even = even.next", ORANGE, 2),
            ("odd.next = even_head", GREEN, 1),
            ("return head", GREEN, 1),
        ], height=4.35, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Save even_head first — after rewiring, node two is hard "
                 "to reach.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.8)
        loop_box = SurroundingRectangle(VGroup(lines[4], lines[8]),
                                        color=ORANGE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(loop_box), run_time=0.55)
        self.say("Each round, odd jumps over one even node, then even jumps "
                 "over one odd node.")
        self.wait(3.2)
        self.mark("09")
        order_box = SurroundingRectangle(VGroup(lines[5], lines[7]),
                                         color=BLUE, buff=0.1,
                                         stroke_width=3.5,
                                         corner_radius=0.1)
        self.play(FadeTransform(loop_box, order_box), run_time=0.55)
        self.say("Order matters: rewire odd first, because even's jump reads "
                 "the new odd.next.")
        self.wait(3.2)
        stitch_box = SurroundingRectangle(VGroup(lines[9], lines[10]),
                                          color=GREEN, buff=0.1,
                                          stroke_width=3.5,
                                          corner_radius=0.1)
        self.play(FadeTransform(order_box, stitch_box), run_time=0.55)
        self.say("Finally the odd tail stitches to even_head, and head is "
                 "still node one.")
        self.wait(3.0)
        self.clear(head, card, lines, stitch_box)
