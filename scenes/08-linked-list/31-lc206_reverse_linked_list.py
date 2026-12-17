"""
206. Reverse Linked List -- LeetCode 75, Batch 3 (Linked List), seq 31.

Render a draft (720p) from the folder containing this file:
    manim -qm 31-lc206_reverse_linked_list.py ReverseLinkedListVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 31-lc206_reverse_linked_list.py ReverseLinkedListVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc206_narration_script.md onto this render. That voice is not Megan's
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


class ReverseLinkedListVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up("206. Reverse Linked List — solved.",
                     "Save next, flip the arrow,\nstep both pointers.",
                     [5, 4, 3, 2, 1], [GREEN] * 5)

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   LINKED LIST", "206.",
            "Reverse Linked List",
            "Every arrow turns around. The tail becomes the head.")
        self.say("Reverse a linked list by flipping every next arrow.")
        self.wait(2.6)
        self.mark("02")
        card = panel(11.9, 2.5).move_to([0, -0.2, 0])
        xs = [-5.3 + 0.95 * k for k in range(5)]
        src, src_ar = self.chain([1, 2, 3, 4, 5], [BLUE] * 5, xs, 0.35, 0.36)
        dst, dst_ar = self.chain([5, 4, 3, 2, 1], [GREEN] * 5,
                                 [x + 6.9 for x in xs], 0.35, 0.36)
        labels = VGroup(
            txt("head → 1 → 2 → 3 → 4 → 5", size=24, color=BLUE, font=MONO),
            txt("head → 5 → 4 → 3 → 2 → 1", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.6)
        labels.move_to([0, -0.85, 0])
        mid_arrow = Arrow(LEFT * 0.25, RIGHT * 0.25, color=YELLOW, buff=0,
                          stroke_width=6)
        mid_arrow.move_to([-0.05, 0.35, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in src],
                              lag_ratio=0.08, run_time=0.8),
                  *[Create(a) for a in src_ar],
                  FadeIn(mid_arrow), FadeIn(labels))
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.12) for n in dst],
                              lag_ratio=0.08, run_time=0.8),
                  *[Create(a) for a in dst_ar])
        self.say("One through five becomes five, four, three, two, one.")
        self.wait(2.8)
        problem = VGroup(
            txt("The catch", size=30, color=YELLOW, weight=BOLD),
            txt("Flip an arrow too early and the rest of the list is lost.",
                size=29),
            txt("So we save the next node before every flip.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.3, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Three pointers keep us from losing the list mid-flip.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, VGroup(*src), VGroup(*dst),
                   VGroup(*src_ar), VGroup(*dst_ar), mid_arrow, labels,
                   problem)

    # -- (2)+(3) intuition + main animation -------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "prev, curr, and a saved next")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        xs = [-3.7 + 1.85 * k for k in range(5)]
        y = 0.45
        nodes, arrows = self.chain([1, 2, 3, 4, 5], [BLUE] * 5, xs, y)
        null_lab = txt("→ null", size=24, color=MUTED, font=MONO)
        null_lab.next_to(nodes[4], RIGHT, buff=0.25)
        prev_null = node("∅", MUTED, 0.4)
        prev_null.move_to([-5.75, y, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in nodes],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[Create(a) for a in arrows],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(null_lab), FadeIn(prev_null))
        self.say("prev starts as null — the new tail will point there.")
        self.wait(2.6)
        prev_ptr = pointer("prev", ORANGE)
        prev_ptr.next_to(prev_null, DOWN, buff=0.45)
        curr_ptr = pointer("curr", GREEN, flip=True)
        curr_ptr.next_to(nodes[0], UP, buff=0.3)
        next_ptr = pointer("next", YELLOW)
        next_ptr.next_to(nodes[1], DOWN, buff=0.45)
        self.play(FadeIn(prev_ptr, shift=UP * 0.15),
                  FadeIn(curr_ptr, shift=DOWN * 0.15),
                  FadeIn(next_ptr, shift=UP * 0.15), run_time=0.6)
        self.say("curr is node one. next saves node two before we flip.")
        self.wait(2.8)

        flipped = []

        def flip_step(k, caption, mark=None):
            """Flip nodes[k].next to point back at prev (k-1 or null)."""
            if mark:
                self.mark(mark)
            self.say(caption)
            self.wait(0.8)
            if k == 0:
                target_x, target_y = -5.75, y
                old = None
            else:
                target_x, target_y = xs[k - 1], y
                old = arrows[k - 1]
            arc = CurvedArrow([xs[k] - 0.25, y + 0.42, 0],
                              [target_x + 0.25, target_y + 0.42, 0],
                              color=GREEN, stroke_width=4.5, angle=0.85)
            anims = [Create(arc)]
            if old is not None:
                anims.append(old.animate.set_opacity(0.15))
            self.play(*anims, run_time=0.95)
            flipped.append(arc)
            self.wait(1.3)

        def advance(k, caption):
            """prev=curr (node k), curr=next (node k+1), next=k+2 or null."""
            self.say(caption)
            anims = [prev_ptr.animate.next_to(nodes[k], DOWN, buff=0.45)]
            if k + 1 < 5:
                anims.append(curr_ptr.animate.next_to(nodes[k + 1], UP,
                                                      buff=0.3))
            else:
                anims.append(curr_ptr.animate.next_to(null_lab, UP,
                                                      buff=0.3))
            if k + 2 < 5:
                anims.append(next_ptr.animate.next_to(nodes[k + 2], DOWN,
                                                      buff=0.45))
            elif k + 2 == 5:
                anims.append(next_ptr.animate.next_to(null_lab, DOWN,
                                                      buff=0.45))
            else:
                anims.append(FadeOut(next_ptr))
            self.play(*anims, run_time=0.65)
            self.wait(1.5)

        self.mark("04")
        flip_step(0, "Flip: node one's arrow now points back to null.")
        advance(0, "prev steps to one, curr to two, next saves three.")
        flip_step(1, "Flip: node two now points back to node one.")
        advance(1, "Same rhythm — save, flip, step. prev is two, curr three.")

        self.mark("05")
        flip_step(2, "Node three flips back to node two.")
        advance(2, "prev steps to three, curr to four, next saves five.")
        flip_step(3, "Node four flips back to node three.")
        advance(3, "prev is four, curr is five, and next is null.")

        self.mark("06")
        flip_step(4, "Last flip: node five points back to node four.")
        self.play(FadeOut(VGroup(*arrows)), FadeOut(null_lab),
                  FadeOut(prev_null), run_time=0.55)
        advance(4, "curr falls off the end to null. The loop stops.")
        head_ptr = pointer("head", YELLOW, flip=True)
        head_ptr.next_to(nodes[4], UP, buff=0.3)
        self.play(FadeOut(curr_ptr), FadeIn(head_ptr, shift=DOWN * 0.15),
                  run_time=0.55)
        self.say("prev is the new head: five, four, three, two, one, null.")
        self.wait(2.4)
        # Reorder nodes into reading order for the payoff frame.
        final_xs = [-3.7 + 1.85 * k for k in range(5)]
        order = [4, 3, 2, 1, 0]
        self.play(FadeOut(VGroup(*flipped)), FadeOut(prev_ptr),
                  FadeOut(head_ptr), run_time=0.5)
        self.play(*[nodes[order[k]].animate.move_to([final_xs[k], 0.35, 0])
                    for k in range(5)], run_time=1.3)
        final_ar = [link([final_xs[k] + 0.44, 0.35, 0],
                         [final_xs[k + 1] - 0.44, 0.35, 0], GREEN)
                    for k in range(4)]
        new_null = txt("→ null", size=24, color=MUTED, font=MONO)
        new_null.next_to(nodes[0], RIGHT, buff=0.25)
        done_ring = SurroundingRectangle(
            VGroup(*[nodes[i] for i in order]), color=GREEN, buff=0.16,
            stroke_width=4, corner_radius=0.2)
        self.play(*[Create(a) for a in final_ar], FadeIn(new_null),
                  run_time=0.8)
        self.play(Create(done_ring), run_time=0.55)
        self.say("Reversed in place — same five nodes, every arrow flipped.")
        self.wait(2.8)
        self.clear(head, VGroup(*nodes), VGroup(*final_ar), new_null,
                   done_ring)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Empty list, single node")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        empty = txt("head → null", size=30, color=MUTED, weight=BOLD,
                    font=MONO)
        empty.move_to([-2.6, 1.15, 0])
        l1 = txt("→  return null", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l1.next_to(empty, RIGHT, buff=0.6)
        note1 = txt("curr is null immediately; prev (null) is returned.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.35, 0])
        self.play(FadeIn(empty, shift=UP * 0.12), FadeIn(l1), run_time=0.8)
        self.say("Empty list: the loop never runs, and null comes back.")
        self.wait(2.6)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.8)

        n2, _ = self.chain([9], [BLUE], [-3.4], -0.85)
        l2 = txt("→  [9]  unchanged", size=27, color=GREEN, weight=BOLD,
                 font=MONO)
        l2.next_to(n2[0], RIGHT, buff=0.6)
        note2 = txt("One flip to null, prev lands on the node, done.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.65, 0])
        self.play(FadeIn(n2[0], shift=UP * 0.12), FadeIn(l2), run_time=0.8)
        self.say("Single node: flip its arrow to null, return it as head.")
        self.wait(2.6)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)
        self.clear(head, empty, l1, note1, VGroup(*n2), l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Save, flip, step")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def reverseList(head):", YELLOW, 0),
            ("prev = None", ORANGE, 1),
            ("curr = head", GREEN, 1),
            ("while curr:", INK, 1),
            ("nxt = curr.next      # save", YELLOW, 2),
            ("curr.next = prev     # flip", GREEN, 2),
            ("prev = curr          # step", ORANGE, 2),
            ("curr = nxt           # step", GREEN, 2),
            ("return prev", YELLOW, 1),
        ], height=4.1, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("prev starts null, curr starts at head, loop while curr "
                 "exists.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.4))
        self.wait(1.8)
        save_box = SurroundingRectangle(VGroup(lines[4], lines[5]),
                                        color=YELLOW, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(save_box), run_time=0.55)
        self.say("Save nxt before the flip — that one line protects the "
                 "rest of the list.")
        self.wait(3.2)
        self.mark("09")
        step_box = SurroundingRectangle(VGroup(lines[6], lines[7]),
                                        color=GREEN, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(save_box, step_box), run_time=0.55)
        self.say("Then both pointers step: prev takes curr, curr takes the "
                 "saved nxt.")
        self.wait(3.2)
        self.play(FadeOut(step_box), run_time=0.4)
        self.say("When curr is null, prev is the old tail — the new head.")
        self.wait(3.0)
        self.clear(head, card, lines)
