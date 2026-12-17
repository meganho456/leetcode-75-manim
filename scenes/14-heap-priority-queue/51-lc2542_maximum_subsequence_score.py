"""
2542. Maximum Subsequence Score -- LeetCode 75, Batch 5 (Heap), seq 51.

Render a draft (720p) from the folder containing this file:
    manim -qm 51-lc2542_maximum_subsequence_score.py MaximumSubsequenceScoreVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 51-lc2542_maximum_subsequence_score.py MaximumSubsequenceScoreVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2542_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""

import heapq
import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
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


def max_subsequence_score(nums1, nums2, k):
    """Sort pairs by nums2 descending; sweep, treating the current nums2 as
    the minimum, while a min-heap keeps the k largest nums1 seen so far."""
    pairs = sorted(zip(nums1, nums2), key=lambda p: -p[1])
    heap, total, best = [], 0, 0
    for a, b in pairs:  # b = minimum of any choice judged at this step
        heapq.heappush(heap, a)
        total += a
        if len(heap) > k:
            total -= heapq.heappop(heap)
        if len(heap) == k:
            best = max(best, total * b)
    return best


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


def pair_card(a, b, width=1.72):
    """One index as a card: nums1 (blue, feeds the sum) over nums2 (orange,
    feeds the minimum)."""
    box = RoundedRectangle(corner_radius=0.14, width=width, height=1.62,
                           stroke_color=PANEL_EDGE, stroke_width=2.5,
                           fill_color=PANEL, fill_opacity=0.95)
    ta = txt(str(a), size=38, color=BLUE, weight=BOLD, font=MONO)
    tb = txt(str(b), size=38, color=ORANGE, weight=BOLD, font=MONO)
    div = Line(LEFT * (width / 2 - 0.18), RIGHT * (width / 2 - 0.18),
               color=PANEL_EDGE, stroke_width=2)
    ta.move_to([0, 0.42, 0])
    div.move_to([0, 0.0, 0])
    tb.move_to([0, -0.42, 0])
    return VGroup(box, ta, div, tb)


def code_card(lines_spec, width=11.6, height=4.3, size=25):
    card = panel(width, height).move_to([0, -0.25, 0])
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
                   txt(big, size=42, weight=BOLD),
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
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.4, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([2.7, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)


# Our own example, k = 3. Pairs are (nums1, nums2) per index.
PAIRS = [(2, 5), (4, 1), (3, 4), (5, 2), (1, 3)]
SORTED = sorted(PAIRS, key=lambda p: -p[1])  # (2,5)(3,4)(1,3)(5,2)(4,1)
K = 3
CARD_X = [-4.3, -2.15, 0.0, 2.15, 4.3]


class MaximumSubsequenceScoreVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.sweep_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "2542. Maximum Subsequence Score — solved.",
            "Sort by the minimum;\nthe heap keeps the best partners.",
            [2, 3, 5], [BLUE] * 3,
            "O(n log n)", "sorting dominates; heap ops are O(log k)",
            "O(n)", "the sorted pairs (heap itself is O(k))",
            "Sorting dominates the cost; the heap stays size k.")

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   HEAP / PRIORITY QUEUE", "2542.",
            "Maximum Subsequence Score",
            "Pick k indices: maximize  sum(nums1) × min(nums2).")
        self.say("Pick k pairs: big sum from nums1, but the smallest "
                 "nums2 taxes everything.")
        self.wait(4.4)
        self.mark("02")
        cards = [pair_card(a, b) for a, b in PAIRS]
        for card, x in zip(cards, CARD_X):
            card.move_to([x, -0.55, 0])
        lab1 = txt("nums1: sum", size=20, color=BLUE, weight=BOLD,
                   font=MONO)
        lab1.move_to([-6.15, -0.13, 0])
        lab2 = txt("nums2: min", size=20, color=ORANGE, weight=BOLD,
                   font=MONO)
        lab2.move_to([-6.15, -0.97, 0])
        k_lab = txt("k = 3", size=30, color=YELLOW, weight=BOLD, font=MONO)
        k_lab.move_to([5.9, -0.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards],
                              lag_ratio=0.12, run_time=1.0),
                  FadeIn(lab1), FadeIn(lab2), FadeIn(k_lab))
        self.say("Five pairs, choose three. Each card is one index: "
                 "nums1 on top, nums2 below.")
        self.wait(3.0)
        # Winning choice: indices 0, 2, 3 -> (2,5) (3,4) (5,2).
        rings = []
        for idx in (0, 2, 3):
            ring = SurroundingRectangle(cards[idx], color=GREEN, buff=0.09,
                                        stroke_width=4, corner_radius=0.16)
            rings.append(ring)
            self.play(Create(ring), run_time=0.45)
        formula = txt("(2 + 3 + 5) × min(5, 4, 2)  =  10 × 2  =  20",
                      size=34, color=GREEN, weight=BOLD, font=MONO)
        formula.move_to([0, -2.15, 0])
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.7)
        self.say("Best choice: sum ten, minimum two, score twenty. "
                 "How do we find it without trying everything?")
        self.wait(3.6)
        self.clear(badge, title_row, hook, VGroup(*cards), lab1, lab2,
                   k_lab, VGroup(*rings), formula)

    # -- (2)+(3) intuition + sweep ----------------------------------------
    def sweep_scene(self):
        head = header("THE IDEA", "Fix the minimum, then grab the best sum")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cards = [pair_card(a, b) for a, b in PAIRS]
        for card, x in zip(cards, CARD_X):
            card.move_to([x, 1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cards],
                              lag_ratio=0.08, run_time=0.8))
        self.say("Key move: sort the pairs by nums2, largest first.")
        self.wait(1.6)
        order = [PAIRS.index(p) for p in SORTED]
        self.play(*[cards[old].animate.move_to([CARD_X[new], 1.35, 0])
                    for new, old in enumerate(order)], run_time=1.2)
        sorted_cards = [cards[old] for old in order]
        arrow = Arrow([-5.2, 0.28, 0], [5.2, 0.28, 0], color=ORANGE,
                      stroke_width=4, buff=0)
        arrow_lab = txt("nums2:  5 → 4 → 3 → 2 → 1   (the minimum only "
                        "falls as we sweep)", size=25, color=ORANGE,
                        weight=BOLD)
        arrow_lab.move_to([0, -0.12, 0])
        self.play(Create(arrow), FadeIn(arrow_lab), run_time=0.7)
        self.say("Sweep left to right: the current nums2 is the smallest "
                 "seen so far — it can play the minimum.")
        self.wait(3.8)
        self.play(FadeOut(arrow), FadeOut(arrow_lab), run_time=0.5)

        # Heap panel (left) and score board (right).
        heap_panel = panel(5.9, 2.7).move_to([-3.35, -1.35, 0])
        heap_title = txt("min-heap: kept nums1  (top = smallest, evict it)",
                         size=23, color=YELLOW, weight=BOLD)
        if heap_title.width > 5.5:
            heap_title.scale_to_fit_width(5.5)
        heap_title.move_to([-3.35, -0.42, 0])
        score_panel = panel(5.9, 2.7).move_to([3.35, -1.35, 0])
        self.play(FadeIn(heap_panel), FadeIn(heap_title),
                  FadeIn(score_panel), run_time=0.6)
        pointer = Triangle(color=YELLOW, fill_color=YELLOW,
                           fill_opacity=1).scale(0.16).rotate(3.14159)
        pointer.move_to([CARD_X[0], 2.42, 0])
        self.play(FadeIn(pointer, shift=DOWN * 0.15), run_time=0.4)

        heap = []          # list of (value, chip), kept sorted ascending
        board = [None]     # current score-board VGroup
        slot_x = [-4.75, -3.35, -1.95]
        slot_x4 = [-5.35, -4.05, -2.75, -1.45]  # brief overflow pre-eviction

        def set_board(lines):
            grp = VGroup(*[txt(s, size=29, color=c, weight=BOLD, font=MONO)
                           for s, c in lines]).arrange(DOWN, buff=0.3)
            grp.move_to([3.35, -1.35, 0])
            if board[0] is None:
                self.play(FadeIn(grp, shift=UP * 0.12), run_time=0.5)
            else:
                self.play(FadeTransform(board[0], grp), run_time=0.5)
            board[0] = grp

        def push_value(value, from_card):
            """Fly a nums1 chip into the heap; evict smallest if over k.
            Returns (evicted_value or None, kept_sum)."""
            new_chip = chip(value, BLUE, 0.72)
            new_chip.move_to(from_card.get_center() + UP * 0.42)
            heap.append((value, new_chip))
            heap.sort(key=lambda t: t[0])
            slots = slot_x4 if len(heap) > K else slot_x
            anims = []
            for pos, (_, c) in enumerate(heap):
                anims.append(c.animate.move_to([slots[pos], -1.55, 0]))
            self.play(FadeIn(new_chip, scale=0.6), run_time=0.35)
            self.play(*anims, run_time=0.65)
            evicted = None
            if len(heap) > K:
                evicted, ev_chip = heap.pop(0)
                cross = txt("✕", size=44, color=RED, weight=BOLD)
                cross.move_to(ev_chip.get_center())
                self.play(FadeIn(cross, scale=0.6), run_time=0.35)
                self.play(FadeOut(ev_chip, shift=DOWN * 0.5),
                          FadeOut(cross, shift=DOWN * 0.5),
                          *[c.animate.move_to([slot_x[pos], -1.55, 0])
                            for pos, (_, c) in enumerate(heap)],
                          run_time=0.65)
            return evicted, sum(v for v, _ in heap)

        # Steps 1-3: heap fills, first score.
        self.mark("04")
        steps = [
            (0, "Pair (2, 5): keep nums1 = 2. Heap not full yet, "
                "so no score."),
            (1, "Pair (3, 4): keep 3. Still only two kept — "
                "we need exactly k = 3."),
            (2, "Pair (1, 3): heap full. Sum 6, minimum 3, "
                "score 6 × 3 = 18."),
        ]
        best = 0
        for idx, caption in steps:
            a, b = SORTED[idx]
            self.say(caption)
            self.play(pointer.animate.move_to([CARD_X[idx], 2.42, 0]),
                      run_time=0.45)
            _, total = push_value(a, sorted_cards[idx])
            if len(heap) == K:
                best = max(best, total * b)
                set_board([(f"sum = {total}    min = {b}", INK),
                           (f"score = {total} × {b} = {total * b}", GREEN),
                           (f"best = {best}", YELLOW)])
            else:
                set_board([(f"kept {len(heap)} of {K}", MUTED),
                           ("no score yet", MUTED),
                           (f"best = {best}", YELLOW)])
            self.wait(2.2)

        # Step 4: the winner.
        self.mark("05")
        a, b = SORTED[3]
        self.say("Pair (5, 2): push 5, evict the smallest kept, 1. "
                 "Sum jumps to 10.")
        self.play(pointer.animate.move_to([CARD_X[3], 2.42, 0]),
                  run_time=0.45)
        _, total = push_value(a, sorted_cards[3])
        best = max(best, total * b)
        set_board([(f"sum = {total}    min = {b}", INK),
                   (f"score = {total} × {b} = {total * b}", GREEN),
                   (f"best = {best}", YELLOW)])
        self.say("Minimum fell to 2, but 10 × 2 = 20 beats 18. "
                 "New best — the choice we saw at the start.")
        self.wait(3.4)

        # Step 5: bigger sum, crushed minimum.
        self.mark("06")
        a, b = SORTED[4]
        self.say("Pair (4, 1): push 4, evict 2. Sum grows to 12, "
                 "but the minimum is now 1.")
        self.play(pointer.animate.move_to([CARD_X[4], 2.42, 0]),
                  run_time=0.45)
        _, total = push_value(a, sorted_cards[4])
        set_board([(f"sum = {total}    min = {b}", INK),
                   (f"score = {total} × {b} = {total * b}", RED),
                   (f"best = {best}", YELLOW)])
        self.say("12 × 1 = 12. Every choice is judged exactly when the "
                 "sweep reaches its smallest nums2 — none is missed.")
        self.wait(3.8)
        self.clear(head, VGroup(*sorted_cards), heap_panel, heap_title,
                   score_panel, pointer, board[0],
                   VGroup(*[c for _, c in heap]))

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "k = n, equal minimums, a tiny newcomer")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        rows = [
            ("k = n", GREEN,
             "Only one possible choice: the heap keeps everything\nand the score is computed once, at the last pair."),
            ("equal nums2", BLUE,
             "Ties can sweep in any order — the minimum is the\nsame value either way, so no choice is judged unfairly."),
            ("tiny new nums1", ORANGE,
             "If the newcomer is the smallest kept, it pops straight\nback out: sum unchanged, minimum lower, no improvement."),
        ]
        groups = []
        for i, (label, color, note) in enumerate(rows):
            y = 1.35 - i * 1.55
            tag = txt(label, size=30, color=color, weight=BOLD, font=MONO)
            tag.move_to([-4.55, y, 0])
            body = txt(note, size=26, color=MUTED)
            if body.width > 8.2:
                body.scale_to_fit_width(8.2)
            body.move_to([1.8, y, 0])
            grp = VGroup(tag, body)
            groups.append(grp)
            self.play(FadeIn(grp, shift=RIGHT * 0.15), run_time=0.65)
            if i == 0:
                self.say("Edge cases first: k equals n means one choice "
                         "only.")
                self.wait(2.4)
            elif i == 1:
                self.say("Equal minimums are safe in any order.")
                self.wait(2.2)
            else:
                self.say("And a tiny newcomer evicts itself — the heap "
                         "protects the sum automatically.")
                self.wait(3.0)
        self.clear(head, *groups)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Sort, sweep, evict, score")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def maxScore(nums1, nums2, k):", YELLOW, 0),
            ("pairs = sorted(zip(nums1, nums2),", BLUE, 1),
            ("               key=lambda p: -p[1])", BLUE, 1),
            ("heap, total, best = [], 0, 0", INK, 1),
            ("for a, b in pairs:  # b = current minimum", ORANGE, 1),
            ("heappush(heap, a); total += a", INK, 2),
            ("if len(heap) > k:", RED, 2),
            ("total -= heappop(heap)  # evict smallest", RED, 3),
            ("if len(heap) == k:", GREEN, 2),
            ("best = max(best, total * b)", GREEN, 3),
            ("return best", YELLOW, 1),
        ], height=4.5, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Sort pairs by nums2 descending — that ordering is the "
                 "whole trick.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.4)
        sort_box = SurroundingRectangle(VGroup(lines[1], lines[2]),
                                        color=BLUE, buff=0.09,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(sort_box), run_time=0.55)
        self.wait(2.6)
        heap_box = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7]),
                                        color=RED, buff=0.09,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(sort_box, heap_box), run_time=0.55)
        self.say("Push each nums1; whenever the heap exceeds k, pop the "
                 "smallest back out.")
        self.wait(3.2)
        self.mark("09")
        score_box = SurroundingRectangle(VGroup(lines[8], lines[9]),
                                         color=GREEN, buff=0.09,
                                         stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(heap_box, score_box), run_time=0.55)
        self.say("With k kept, score is the running sum times the current "
                 "nums2. Keep the best you ever see.")
        self.wait(3.6)
        self.play(FadeOut(score_box), run_time=0.4)
        self.say("One sweep, one heap — no combination is ever enumerated.")
        self.wait(2.8)
        self.clear(head, card, lines)
