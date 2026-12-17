"""
2130. Maximum Twin Sum of a Linked List -- LeetCode 75, Batch 3 (Linked List), seq 32.

Render a draft (720p) from the folder containing this file:
    manim -qm 32-lc2130_maximum_twin_sum.py MaximumTwinSumVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 32-lc2130_maximum_twin_sum.py MaximumTwinSumVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2130_narration_script.md onto this render. That voice is not Megan's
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


class MaximumTwinSumVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("2130. Maximum Twin Sum — solved.",
                     "Fold the list in half;\nthe twins line up.",
                     [3, 7, 4, 6, 2, 5], [BLUE] * 3 + [ORANGE] * 3)

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   LINKED LIST", "2130.",
            "Maximum Twin Sum",
            "First pairs with last, second with second-last. Find the biggest sum.")
        self.say("Pair the list from both ends. Which twin pair sums highest?")
        self.wait(2.6)
        self.mark("02")
        card = panel(11.9, 2.7).move_to([0, -0.3, 0])
        xs = [-4.6 + 1.84 * k for k in range(6)]
        nodes, arrows = self.chain([3, 7, 4, 6, 2, 5],
                                   [BLUE] * 3 + [ORANGE] * 3, xs, 0.45)
        arcs = []
        for k, color in enumerate([YELLOW, GREEN, ORANGE]):
            arcs.append(CurvedArrow([xs[k], 0.95, 0], [xs[5 - k], 0.95, 0],
                                    color=color, stroke_width=4,
                                    angle=-(0.55 + 0.35 * k)))
        sums = VGroup(
            txt("3 + 5 = 8", size=26, color=YELLOW, weight=BOLD, font=MONO),
            txt("7 + 2 = 9", size=26, color=GREEN, weight=BOLD, font=MONO),
            txt("4 + 6 = 10", size=26, color=ORANGE, weight=BOLD, font=MONO),
        ).arrange(RIGHT, buff=1.1)
        sums.move_to([0, -1.05, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in nodes],
                              lag_ratio=0.08, run_time=0.8),
                  *[Create(a) for a in arrows])
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.25,
                              run_time=1.2), FadeIn(sums))
        self.say("Three plus five is eight, seven plus two is nine, four "
                 "plus six is ten.")
        self.wait(2.8)
        problem = VGroup(
            txt("The problem", size=30, color=YELLOW, weight=BOLD),
            txt("Even length guaranteed. Twins mirror around the centre.",
                size=29),
            txt("A list has no index from the end — so we fold it in half.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.28, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Answer here: ten. The trick is making the twins adjacent.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, VGroup(*nodes),
                   VGroup(*arrows), VGroup(*arcs), sums, problem)

    # -- (2)+(3) intuition + main animation -------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Find the middle, fold, compare")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        xs = [-4.6 + 1.84 * k for k in range(6)]
        y = 0.45
        nodes, arrows = self.chain([3, 7, 4, 6, 2, 5], [BLUE] * 6, xs, y)
        null_lab = txt("→ null", size=24, color=MUTED, font=MONO)
        null_lab.next_to(nodes[5], RIGHT, buff=0.25)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[Create(a) for a in arrows],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(null_lab))
        self.say("Step one: find the middle with slow and fast pointers.")
        self.wait(2.6)
        slow_ptr = pointer("slow", GREEN)
        slow_ptr.next_to(nodes[0], DOWN, buff=0.45)
        fast_ptr = pointer("fast", ORANGE, flip=True)
        fast_ptr.next_to(nodes[0], UP, buff=0.3)
        self.play(FadeIn(slow_ptr, shift=UP * 0.15),
                  FadeIn(fast_ptr, shift=DOWN * 0.15), run_time=0.6)
        self.say("Both start at head. fast moves two nodes per step, slow "
                 "moves one.")
        self.wait(2.8)

        def step(slow_i, fast_target, caption):
            self.say(caption)
            anims = [slow_ptr.animate.next_to(nodes[slow_i], DOWN, buff=0.45)]
            if fast_target is None:
                anims.append(fast_ptr.animate.next_to(null_lab, UP, buff=0.3))
            else:
                anims.append(fast_ptr.animate.next_to(nodes[fast_target], UP,
                                                      buff=0.3))
            self.play(*anims, run_time=0.8)
            self.wait(1.7)

        self.mark("04")
        step(1, 2, "slow steps to seven; fast hops to four.")
        step(2, 4, "slow to four; fast hops to two.")
        step(3, None, "slow lands on six; fast falls off the end. Six "
                      "starts the second half.")
        half1 = SurroundingRectangle(VGroup(*nodes[:3]), color=BLUE,
                                     buff=0.14, stroke_width=4,
                                     corner_radius=0.2)
        half2 = SurroundingRectangle(VGroup(*nodes[3:]), color=ORANGE,
                                     buff=0.14, stroke_width=4,
                                     corner_radius=0.2)
        half_labels = VGroup(
            txt("first half", size=24, color=BLUE, weight=BOLD),
            txt("second half", size=24, color=ORANGE, weight=BOLD),
        )
        half_labels[0].move_to([-2.76, -1.15, 0])
        half_labels[1].move_to([2.76, -1.15, 0])
        self.play(Create(half1), Create(half2), FadeIn(half_labels),
                  FadeOut(slow_ptr), FadeOut(fast_ptr), run_time=0.7)
        self.say("First half: three, seven, four. Second: six, two, five.")
        self.wait(2.6)

        self.mark("05")
        self.say("Step two: reverse the second half in place, like problem "
                 "206.")
        self.play(FadeOut(VGroup(*arrows)), FadeOut(null_lab),
                  FadeOut(half1), FadeOut(half2), FadeOut(half_labels),
                  run_time=0.55)
        col_xs = [-3.6, -1.2, 1.2]
        moves = [nodes[k].animate.move_to([col_xs[k], 1.35, 0])
                 for k in range(3)]
        # second half reversed: 5, 2, 6 under 3, 7, 4
        moves += [nodes[5].animate.move_to([col_xs[0], -0.75, 0]),
                  nodes[4].animate.move_to([col_xs[1], -0.75, 0]),
                  nodes[3].animate.move_to([col_xs[2], -0.75, 0])]
        self.play(*moves, run_time=1.4)
        top_ar = [link([col_xs[k] + 0.44, 1.35, 0],
                       [col_xs[k + 1] - 0.44, 1.35, 0], BLUE)
                  for k in range(2)]
        bot_ar = [link([col_xs[k + 1] - 0.44, -0.75, 0],
                       [col_xs[k] + 0.44, -0.75, 0], ORANGE)
                  for k in range(2)]
        row_labels = VGroup(txt("first half →", size=24, color=BLUE,
                                weight=BOLD),
                            txt("reversed half", size=24, color=ORANGE,
                                weight=BOLD))
        row_labels[0].move_to([-5.55, 1.35, 0])
        row_labels[1].move_to([-5.55, -0.75, 0])
        self.play(*[Create(a) for a in top_ar + bot_ar],
                  FadeIn(row_labels), run_time=0.8)
        self.say("Five, two, six now faces three, seven, four — twins in "
                 "columns.")
        self.wait(2.6)
        note = txt("Note: reversing mutates the list; re-reverse to restore "
                   "if needed.", size=24, color=MUTED)
        note.move_to([0.4, -1.95, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)

        self.mark("06")
        best = txt("best = 0", size=30, color=YELLOW, weight=BOLD, font=MONO)
        best.move_to([4.6, 0.3, 0])
        self.play(FadeIn(best), run_time=0.45)
        pairs = [(0, 5, "3 + 5 = 8", 8), (1, 4, "7 + 2 = 9", 9),
                 (2, 3, "4 + 6 = 10", 10)]
        badges = []
        for col, (top_i, bot_i, label, total) in enumerate(pairs):
            r_top = ring(nodes[top_i], YELLOW)
            r_bot = ring(nodes[bot_i], YELLOW)
            vline = Line([col_xs[col], 0.88, 0], [col_xs[col], -0.28, 0],
                         color=YELLOW, stroke_width=4)
            badge = txt(label, size=27, color=YELLOW, weight=BOLD, font=MONO)
            badge.move_to([col_xs[col], 0.3, 0])
            badges.append(badge)
            self.say(f"Pair {col + 1}: {label}. "
                     + ("best becomes eight." if col == 0 else
                        "Nine beats eight." if col == 1 else
                        "Ten beats nine — new best."))
            self.play(Create(r_top), Create(r_bot), Create(vline),
                      FadeIn(badge, shift=UP * 0.1), run_time=0.7)
            self.wait(1.1)
            new_best = txt(f"best = {total}", size=30, color=YELLOW,
                           weight=BOLD, font=MONO)
            new_best.move_to(best.get_center())
            self.play(FadeTransform(best, new_best), FadeOut(r_top),
                      FadeOut(r_bot), FadeOut(vline), run_time=0.5)
            best = new_best
            self.wait(1.0)
        done_ring = SurroundingRectangle(VGroup(nodes[2], nodes[3]),
                                         color=GREEN, buff=0.16,
                                         stroke_width=4, corner_radius=0.2)
        self.play(Create(done_ring), run_time=0.55)
        self.say("Maximum twin sum: ten, from the innermost pair.")
        self.wait(2.8)
        self.clear(head, VGroup(*nodes), VGroup(*top_ar), VGroup(*bot_ar),
                   row_labels, note, best, VGroup(*badges), done_ring)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Two nodes; max is not first")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        n1, a1 = self.chain([9, 4], [BLUE, ORANGE], [-3.9, -2.2], 1.15)
        l1 = txt("→  twin sum 13", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l1.next_to(n1[1], RIGHT, buff=0.6)
        note1 = txt("slow lands on four; reversing one node changes nothing.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in n1],
                              lag_ratio=0.12, run_time=0.8),
                  Create(a1[0]), FadeIn(l1))
        self.say("Shortest list: two nodes, one pair, nine plus four is "
                 "thirteen.")
        self.wait(2.8)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.8)

        mini, mini_ar = self.chain([1, 8, 2, 3], [BLUE, BLUE, ORANGE, ORANGE],
                                   [-4.4, -2.9, -1.4, 0.1], -0.85, 0.4)
        l2 = txt("1+3=4, 8+2=10 → 10", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l2.next_to(mini[3], RIGHT, buff=0.55)
        note2 = txt("Never stop at the first pair — scan every column.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.65, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in mini],
                              lag_ratio=0.12, run_time=0.8),
                  *[Create(a) for a in mini_ar], FadeIn(l2))
        self.say("And the maximum may hide in a later pair, so check them "
                 "all.")
        self.wait(2.6)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)
        self.clear(head, VGroup(*n1), VGroup(*a1), l1, note1, VGroup(*mini),
                   VGroup(*mini_ar), l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Middle, reverse, scan")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def pairSum(head):", YELLOW, 0),
            ("slow = fast = head", GREEN, 1),
            ("while fast and fast.next:", GREEN, 1),
            ("slow, fast = slow.next, fast.next.next", GREEN, 2),
            ("prev, curr = None, slow   # reverse 2nd half", ORANGE, 1),
            ("while curr:", ORANGE, 1),
            ("nxt = curr.next; curr.next = prev", ORANGE, 2),
            ("prev, curr = curr, nxt", ORANGE, 2),
            ("best, left, right = 0, head, prev", BLUE, 1),
            ("while right:", BLUE, 1),
            ("best = max(best, left.val + right.val)", BLUE, 2),
            ("left, right = left.next, right.next", BLUE, 2),
            ("return best", YELLOW, 1),
        ], height=4.45, size=23)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Three phases: slow and fast find the middle, then reverse "
                 "the second half.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.15, run_time=2.4))
        self.wait(1.8)
        mid_box = SurroundingRectangle(VGroup(lines[1], lines[3]),
                                       color=GREEN, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(Create(mid_box), run_time=0.55)
        self.say("When fast runs out, slow is the first node of the second "
                 "half.")
        self.wait(3.0)
        self.mark("09")
        scan_box = SurroundingRectangle(VGroup(lines[8], lines[11]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(mid_box, scan_box), run_time=0.55)
        self.say("Then walk both halves together, tracking the largest twin "
                 "sum.")
        self.wait(3.0)
        self.play(FadeOut(scan_box), run_time=0.4)
        self.say("A stack or array also works, but costs big O of n space. "
                 "This uses big O of one.")
        self.wait(3.2)
        self.clear(head, card, lines)
