"""2095. Delete the Middle Node of a Linked List -- LeetCode 75, Batch 3 (Linked List), seq 29.

Render a draft (720p) from the folder containing this file:
    manim -qm 29-lc2095_delete_the_middle_node.py DeleteMiddleNodeVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 29-lc2095_delete_the_middle_node.py DeleteMiddleNodeVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in the narration script manifest onto this render.
Problem wording and examples are paraphrased/original.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn,
    FadeOut, FadeTransform, LaggedStart, Line, Rectangle,
    RoundedRectangle, Scene, SurroundingRectangle, Text, Triangle, VGroup,
    Write,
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
CHIP = 0.92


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


def chip(value, color, size=CHIP, width=None, font_size=38):
    w = width if width else size
    box = RoundedRectangle(corner_radius=0.13, width=w, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=font_size, weight=BOLD, font=MONO)
    if lab.width > w - 0.12:
        lab.scale_to_fit_width(w - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def slot(size=CHIP, width=None):
    return RoundedRectangle(corner_radius=0.13, width=width or size,
                            height=size, stroke_color=PANEL_EDGE,
                            stroke_width=2.5, fill_color=PANEL,
                            fill_opacity=0.55)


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
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD),
                   txt(note, size=23, color=MUTED)).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)


class BaseScene(Scene):
    def setup_scene(self):
        self.camera.background_color = BG
        self.caption = None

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

    def title_block(self, badge_text, num, title, hook):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        n = txt(num, size=40, color=YELLOW, weight=BOLD, font=MONO)
        t = txt(title, size=54, weight=BOLD)
        if t.width > 10.5:
            t.scale_to_fit_width(10.5)
        row = VGroup(n, t).arrange(RIGHT, buff=0.35)
        row.move_to([0, 2.15, 0])
        h = txt(hook, size=31, color=MUTED)
        if h.width > 12.2:
            h.scale_to_fit_width(12.2)
        h.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(row), run_time=1.1)
        self.play(FadeIn(h, shift=UP * 0.15), run_time=0.6)
        return badge, row, h



class DeleteMiddleNodeVideo(BaseScene):
    def construct(self):
        self.setup_scene()
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

    def node_row(self, values, y, colors=None, size=0.85, gap=0.62):
        """Nodes with arrows; returns (group, centers)."""
        step = size + gap
        x0 = -(len(values) - 1) * step / 2
        centers = [x0 + i * step for i in range(len(values))]
        nodes, arrows = [], []
        for i, v in enumerate(values):
            c = colors[i] if colors else BLUE
            node = chip(v, c, size=size)
            node.move_to([centers[i], y, 0])
            nodes.append(node)
        for i in range(len(values) - 1):
            a = Arrow([centers[i] + size / 2 + 0.04, y, 0],
                      [centers[i + 1] - size / 2 - 0.04, y, 0],
                      color=MUTED, buff=0, stroke_width=5,
                      max_tip_length_to_length_ratio=0.35)
            arrows.append(a)
        return nodes, arrows, centers

    def title_scene(self):
        self.mark("01")
        badge, row, hook = self.title_block(
            "LEETCODE 75   •   MEDIUM   •   LINKED LIST", "2095.",
            "Delete the Middle Node",
            "Remove the middle of a linked list — without counting its length.")
        self.say("Delete the middle node, in one pass, no length count first.")
        self.wait(3.8)
        self.mark("02")
        card = panel(11.6, 2.3).move_to([0, -0.05, 0])
        nodes, arrows, _ = self.node_row([1, 2, 3, 4, 5], 0.42,
                                         colors=[BLUE, BLUE, RED, BLUE, BLUE],
                                         size=0.72, gap=0.55)
        for n in nodes:
            n.shift(LEFT * 2.2)
        for a in arrows:
            a.shift(LEFT * 2.2)
        mid_lab = txt("middle", size=21, color=RED, weight=BOLD)
        mid_lab.next_to(nodes[2], DOWN, buff=0.14)
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([1.55, 0.42, 0])
        out_nodes, out_arrows, _ = self.node_row([1, 2, 4, 5], 0.42,
                                                 colors=[GREEN] * 4,
                                                 size=0.72, gap=0.5)
        for n in out_nodes:
            n.shift(RIGHT * 4.05)
        for a in out_arrows:
            a.shift(RIGHT * 4.05)
        labels = VGroup(
            txt("1 → 2 → 3 → 4 → 5", size=24, color=BLUE, font=MONO),
            txt("1 → 2 → 4 → 5", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=3.4)
        labels.move_to([0, -0.72, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.1,
                              run_time=0.9),
                  FadeIn(mid_lab), FadeIn(arrow),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in out_nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(a) for a in out_arrows], lag_ratio=0.1,
                              run_time=0.9),
                  FadeIn(labels))
        self.say("Five nodes: the middle is 3. Splice it out, keep the rest.")
        self.wait(3.2)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Delete the node at index ⌊n / 2⌋ (0-based).", size=29),
            txt("Even length: that is the second of the two middles.", size=29),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.3, -2.2, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("A slow and a fast pointer find the middle in one pass.")
        self.wait(3.0)
        self.clear(badge, row, hook, card, VGroup(*nodes), VGroup(*arrows),
                   mid_lab, arrow, VGroup(*out_nodes), VGroup(*out_arrows),
                   labels, problem)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Fast runs twice as fast as slow")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        y = 0.55
        nodes, arrows, centers = self.node_row([1, 2, 3, 4, 5], y, gap=0.85)
        # shift right to make room for dummy
        for n in nodes:
            n.shift(RIGHT * 0.85)
        for a in arrows:
            a.shift(RIGHT * 0.85)
        centers = [c + 0.85 for c in centers]
        dummy = chip("0", MUTED, size=0.85)
        dummy.move_to([centers[0] - 1.7, y, 0])
        dummy_lab = txt("dummy", size=21, color=MUTED, weight=BOLD)
        dummy_lab.next_to(dummy, DOWN, buff=0.14)
        d_arrow = Arrow([centers[0] - 1.7 + 0.47, y, 0],
                        [centers[0] - 0.47, y, 0], color=MUTED, buff=0,
                        stroke_width=5, max_tip_length_to_length_ratio=0.35)
        null_lab = txt("→ None", size=24, color=MUTED, font=MONO)
        null_lab.next_to(nodes[-1], RIGHT, buff=0.35)

        self.play(FadeIn(dummy, shift=UP * 0.12), FadeIn(dummy_lab),
                  Create(d_arrow),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.1,
                              run_time=0.9),
                  FadeIn(null_lab))
        self.say("A dummy node sits before the head, so prev always exists.")
        self.wait(2.6)

        prev = pointer("prev", ORANGE)
        prev.next_to(dummy, DOWN, buff=0.42)
        slow = pointer("slow", GREEN)
        slow.next_to(nodes[0], DOWN, buff=0.42)
        fast = pointer("fast", YELLOW, flip=True)
        fast.next_to(nodes[0], UP, buff=0.3)
        self.play(FadeIn(prev, shift=UP * 0.12), FadeIn(slow, shift=UP * 0.12),
                  FadeIn(fast, shift=DOWN * 0.12), run_time=0.7)
        self.say("prev on dummy; slow and fast both start at the head.")
        self.wait(2.6)

        def move_ptrs(p_i, s_i, f_i, caption):
            # p_i = -1 means dummy
            self.say(caption)
            p_target = dummy if p_i < 0 else nodes[p_i]
            self.play(prev.animate.next_to(p_target, DOWN, buff=0.42),
                      slow.animate.next_to(nodes[s_i], DOWN, buff=0.42),
                      fast.animate.next_to(nodes[f_i], UP, buff=0.3),
                      run_time=1.0)
            self.wait(1.8)

        self.mark("04")
        move_ptrs(0, 1, 2, "Step: prev to 1, slow to 2, fast jumps two to 3.")
        self.wait(3.8)
        self.mark("05")
        move_ptrs(1, 2, 4, "Again: prev 2, slow 3, fast 5. Fast is at the end.")
        mid_ring = ring(nodes[2], RED)
        self.play(Create(mid_ring), run_time=0.5)
        self.say("fast cannot jump again, so slow is exactly on the middle.")
        self.wait(3.4)

        self.mark("06")
        self.say("Rewire: prev.next skips slow and points straight to 4.")
        bypass = Arrow([centers[1] + 0.2, y + 0.55, 0],
                       [centers[3] - 0.2, y + 0.55, 0], color=GREEN, buff=0,
                       stroke_width=6, max_tip_length_to_length_ratio=0.18)
        # arc it upward by using a curved path via path_arc on create is not
        # available; a straight raised arrow reads clearly.
        bypass_lab = txt("prev.next = slow.next", size=26, color=GREEN,
                         weight=BOLD, font=MONO)
        bypass_lab.move_to([(centers[1] + centers[3]) / 2, y + 1.05, 0])
        self.play(Create(bypass), FadeIn(bypass_lab), FadeOut(fast),
                  run_time=0.9)
        self.wait(1.4)
        self.play(nodes[2].animate.shift(DOWN * 1.15).set_opacity(0.3),
                  FadeOut(arrows[1]), FadeOut(arrows[2]), FadeOut(mid_ring),
                  slow.animate.shift(DOWN * 1.15).set_opacity(0.3),
                  run_time=1.0)
        gone = txt("3 is unlinked — garbage collected", size=25, color=RED)
        gone.move_to([centers[2], y - 2.05, 0])
        result = txt("return dummy.next  →  1 → 2 → 4 → 5", size=30,
                     color=GREEN, weight=BOLD, font=MONO)
        result.move_to([0.4, -2.35, 0])
        self.play(FadeIn(gone), run_time=0.5)
        self.say("Node 3 is unlinked. The list is 1, 2, 4, 5.")
        self.wait(1.6)
        self.play(FadeIn(result, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, dummy, dummy_lab, d_arrow, VGroup(*nodes),
                   VGroup(*arrows), null_lab, prev, slow, bypass, bypass_lab,
                   gone, result)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "One node, and even length")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        n1, a1, _ = self.node_row([7], 1.1, colors=[RED], size=0.8)
        for n in n1:
            n.shift(LEFT * 3.4)
        l1 = txt("single node → empty list (None)", size=29, color=ORANGE,
                 weight=BOLD, font=MONO)
        l1.move_to([1.6, 1.1, 0])
        note1 = txt("fast.next is None at once; prev (dummy) skips the only node.",
                    size=26, color=MUTED)
        note1.move_to([-0.3, 0.35, 0])
        self.play(FadeIn(n1[0], shift=UP * 0.12), FadeIn(l1), run_time=0.7)
        self.say("One node is its own middle: deleting it empties the list.")
        self.wait(2.6)
        self.play(n1[0].animate.set_opacity(0.25),
                  FadeIn(note1, shift=UP * 0.12), run_time=0.6)
        self.wait(1.6)

        n2, a2, _ = self.node_row([1, 2, 3, 4], -0.85,
                                  colors=[BLUE, BLUE, RED, BLUE], size=0.8,
                                  gap=0.6)
        for n in n2:
            n.shift(LEFT * 2.6)
        for a in a2:
            a.shift(LEFT * 2.6)
        l2 = txt("→ 1 → 2 → 4", size=29, color=GREEN, weight=BOLD, font=MONO)
        l2.move_to([3.4, -0.85, 0])
        note2 = txt("Even length: slow stops on 3, the second middle (index 2).",
                    size=26, color=MUTED)
        note2.move_to([-0.3, -1.65, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in n2],
                              lag_ratio=0.1, run_time=0.8),
                  LaggedStart(*[FadeIn(a) for a in a2], lag_ratio=0.1,
                              run_time=0.8),
                  FadeIn(l2))
        self.say("Four nodes: the target is 3, the second of the two middles.")
        self.wait(2.6)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)
        self.clear(head, VGroup(*n1), l1, note1, VGroup(*n2), VGroup(*a2),
                   l2, note2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Dummy, slow, fast, rewire")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def deleteMiddle(head):", YELLOW, 0),
            ("dummy = ListNode(0, head)", MUTED, 1),
            ("prev = dummy", ORANGE, 1),
            ("slow = fast = head", GREEN, 1),
            ("while fast and fast.next:", YELLOW, 1),
            ("prev = slow", ORANGE, 2),
            ("slow = slow.next", GREEN, 2),
            ("fast = fast.next.next", YELLOW, 2),
            ("prev.next = slow.next", GREEN, 1),
            ("return dummy.next", BLUE, 1),
        ], height=4.35, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Dummy first, then prev, slow and fast in their start spots.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[4], lines[5], lines[6],
                                          lines[7]), color=YELLOW, buff=0.1,
                                   stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Each loop: prev trails slow, fast jumps two nodes.")
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[8], lines[9]), color=GREEN,
                                    buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Then one rewiring line skips the middle. Return dummy.next.")
        self.wait(3.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("The dummy makes even the single-node case just work.")
        self.wait(2.8)
        self.clear(head, card, lines)

    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "one pass, fast visits each node", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "dummy plus three pointers", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, constant extra space, and only one pass.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)
        nodes, arrows, _ = self.node_row([1, 2, 4, 5], -1.35,
                                         colors=[GREEN] * 4, size=0.55,
                                         gap=0.45)
        for n in nodes:
            n.shift(LEFT * 3.4)
        for a in arrows:
            a.shift(LEFT * 3.4)
        recap = txt("Fast finds the middle;\nprev rewires around it.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in nodes],
                              lag_ratio=0.1, run_time=0.8),
                  LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.1,
                              run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Fast finds the middle; prev rewires around it.")
        self.wait(2.6)
        end = txt("2095. Delete the Middle Node — solved.", size=30,
                  color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, VGroup(*nodes),
                   VGroup(*arrows), recap, end, run_time=0.9)
        self.wait(0.4)
