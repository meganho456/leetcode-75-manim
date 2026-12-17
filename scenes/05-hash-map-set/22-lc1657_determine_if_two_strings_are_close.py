"""
1657. Determine if Two Strings Are Close -- LeetCode 75 Manim series, Batch 2.

Render a draft (720p) from the folder containing this file:
    manim -qm 22-lc1657_determine_if_two_strings_are_close.py CloseStringsVideo

Render the final at 1080p30:
    manim -qh --frame_rate 30 22-lc1657_determine_if_two_strings_are_close.py CloseStringsVideo

Self-contained: no LaTeX, Text only. English captions on every beat, so the
silent render still teaches; Kokoro af_heart narration is muxed on afterwards
(see lc1657_narration_script.md). Beat windows are padded to fixed lengths
so the 10 narration segments stay in sync.
"""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, GrowFromEdge, LaggedStart, Line, Rectangle,
    RoundedRectangle, Scene, SurroundingRectangle, Text, VGroup, Write,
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
CHIP = 0.78
STEP = 0.94

LETTER_COLOR = {"a": BLUE, "b": ORANGE, "c": YELLOW, "d": RED}
# Seconds per narration beat (segment duration + breathing room).
WINDOWS = [9.7, 12.2, 10.9, 10.4, 12.2, 10.8, 12.5, 9.0, 9.0, 11.0]


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.13, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    letter = txt(char, size=int(size * 48), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


def word_chips(word, size=CHIP, step=STEP, colored=True, mono_color=BLUE):
    chips = VGroup()
    for k, char in enumerate(word):
        color = LETTER_COLOR.get(char, mono_color) if colored else mono_color
        c = chip(char, color, size)
        c.move_to([k * step, 0, 0])
        chips.add(c)
    return chips


def panel(width, height):
    return RoundedRectangle(
        corner_radius=0.18, width=width, height=height,
        stroke_color=PANEL_EDGE, stroke_width=2,
        fill_color=PANEL, fill_opacity=0.92,
    )


def caption_bar(text):
    bar = RoundedRectangle(
        corner_radius=0.16, width=12.4, height=0.66,
        stroke_color=PANEL_EDGE, stroke_width=1.5,
        fill_color="#0E1528", fill_opacity=0.95,
    )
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


def freq_bar(letter, count, base_y):
    """Bar group: rectangle + count label above + letter below."""
    color = LETTER_COLOR[letter]
    h = 0.62 * count
    rect = Rectangle(width=0.72, height=h, stroke_color=color,
                     stroke_width=3, fill_color=color, fill_opacity=0.35)
    rect.move_to([0, base_y + h / 2, 0])
    cnt = txt(str(count), size=30, color=color, weight=BOLD, font=MONO)
    cnt.move_to([0, base_y + h + 0.32, 0])
    lab = txt(letter, size=30, color=color, weight=BOLD, font=MONO)
    lab.move_to([0, base_y - 0.34, 0])
    return VGroup(rect, cnt, lab)


class CloseStringsVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.t_end = 0.6  # first narration segment starts at 0.6s
        self.beat = 0

        self.title_scene()       # 01
        self.example_scene()     # 02
        self.moves_scene()       # 03
        self.checks_scene()      # 04
        self.count_scene()       # 05 + 06 (bars, then sort)
        self.edge_scene()        # 07
        self.code_scene()        # 08 + 09
        self.complexity_scene()  # 10

    # -- helpers ---------------------------------------------------------
    def say(self, text, run_time=0.45):
        new = caption_bar(text)
        if self.caption is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self.caption, new), run_time=run_time)
        self.caption = new

    def pad(self):
        """Hold until this narration beat's window ends."""
        self.t_end += WINDOWS[self.beat]
        self.beat += 1
        remaining = self.t_end - self.time
        if remaining > 0.05:
            self.wait(remaining)

    def clear(self, *groups, run_time=0.6):
        anims = [FadeOut(g, shift=UP * 0.2) for g in groups if g is not None]
        if self.caption is not None:
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    # -- 01 title ---------------------------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   HASH MAP / SET",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("1657.", size=38, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Determine if Two Strings Are Close", size=44, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Can swaps and relabeling turn one word into the other?",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.15, 0])
        w1 = word_chips("aabbc", 0.66, 0.78)
        w2 = word_chips("bccaa", 0.66, 0.78)
        arrow = Arrow(LEFT * 0.4, RIGHT * 0.4, color=YELLOW, buff=0,
                      stroke_width=6)
        verdict = txt("close?  True", size=34, color=GREEN, weight=BOLD,
                      font=MONO)
        example = VGroup(w1, arrow, w2, verdict).arrange(RIGHT, buff=0.45)
        example.move_to(card.get_center() + UP * 0.32)
        labels = VGroup(
            txt('word1 = "aabbc"', size=24, color=BLUE, font=MONO),
            txt('word2 = "bccaa"', size=24, color=ORANGE, font=MONO),
        ).arrange(RIGHT, buff=2.4)
        labels.move_to(card.get_center() + DOWN * 0.68)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Two words are close if the allowed moves turn one into the other.")
        self.play(FadeIn(card), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w1],
                        lag_ratio=0.12, run_time=0.8),
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w2],
                        lag_ratio=0.12, run_time=0.8),
            FadeIn(arrow), FadeIn(verdict, shift=LEFT * 0.15),
        )
        self.play(FadeIn(labels, shift=UP * 0.1), run_time=0.5)
        self.say('"aabbc" and "bccaa" are close — here is why.')
        self.pad()
        self.clear(badge, title_row, hook, card, example, labels)

    # -- 02 example -------------------------------------------------------
    def example_scene(self):
        head = header("THE EXAMPLE", "Two words that look unrelated")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        rows = []
        for word, label, color, y in [("aabbc", "word1", BLUE, 1.45),
                                      ("bccaa", "word2", ORANGE, 0.15)]:
            chips = word_chips(word)
            chips.move_to([0.55, y, 0])
            lab = txt(label, size=30, color=color, weight=BOLD, font=MONO)
            lab.next_to(chips, LEFT, buff=0.5)
            rows.append((VGroup(lab, chips), chips))
        self.play(FadeIn(rows[0][0], shift=RIGHT * 0.2), run_time=0.7)
        self.say('word1 = "aabbc" — two a\'s, two b\'s, one c.')
        self.play(FadeIn(rows[1][0], shift=RIGHT * 0.2), run_time=0.7)
        self.say('word2 = "bccaa" — the same letters, shuffled and relabeled.')

        q = txt("closeStrings(word1, word2)  →  ?", size=34, color=MUTED,
                font=MONO)
        q.move_to([0, -1.35, 0])
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
        self.wait(1.2)
        ans = txt("closeStrings(word1, word2)  →  True", size=34,
                  color=GREEN, weight=BOLD, font=MONO)
        ans.move_to(q.get_center())
        ring = SurroundingRectangle(ans, color=GREEN, buff=0.18,
                                    stroke_width=3.5, corner_radius=0.12)
        self.play(FadeTransform(q, ans), Create(ring), run_time=0.7)
        self.say("The answer is True. The moves explain how.")
        self.pad()
        self.clear(head, rows[0][0], rows[1][0], ans, ring)

    # -- 03 the two moves ---------------------------------------------------
    def moves_scene(self):
        head = header("THE IDEA", "Two moves are allowed")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        chips = word_chips("aabbc", 0.85, 1.05)
        chips.move_to([0, 0.95, 0])
        start = txt('start: "aabbc"', size=27, color=MUTED, font=MONO)
        start.next_to(chips, UP, buff=0.45)
        self.play(FadeIn(chips, shift=UP * 0.15), FadeIn(start), run_time=0.7)
        self.say("Move 1: swap any two letters — order is free.")

        move1 = txt("1  swap positions", size=28, color=BLUE, weight=BOLD)
        move1.move_to([-3.4, -0.55, 0])
        self.play(FadeIn(move1, shift=UP * 0.15), run_time=0.5)
        p1, p4 = chips[1].get_center(), chips[4].get_center()
        self.play(chips[1].animate.move_to(p4), chips[4].animate.move_to(p1),
                  run_time=1.0, path_arc=0.7)
        self.say("Swapping only reorders: counts never change.")
        self.wait(0.7)
        self.play(chips[1].animate.move_to(p1), chips[4].animate.move_to(p4),
                  run_time=0.9, path_arc=0.7)

        move2 = txt("2  relabel b ↔ c everywhere", size=28, color=ORANGE,
                    weight=BOLD)
        move2.move_to([2.6, -0.55, 0])
        self.play(FadeIn(move2, shift=UP * 0.15), run_time=0.5)
        self.say("Move 2: trade two letters' identities, everywhere at once.")
        anims = []
        for c, old, new in [(chips[2], "b", "c"), (chips[3], "b", "c"),
                            (chips[4], "c", "b")]:
            letter = txt(new, size=41, weight=BOLD)
            letter.move_to(c[1].get_center())
            anims.append(FadeTransform(c[1], letter))
            anims.append(c[0].animate.set_stroke(LETTER_COLOR[new]))
            c[1] = letter
        self.play(*anims, run_time=1.0)
        now = txt('now: "aaccb"', size=27, color=YELLOW, font=MONO)
        now.next_to(chips, UP, buff=0.45)
        self.play(FadeTransform(start, now), run_time=0.5)
        self.say("b and c traded counts: now two c's, one b.")
        self.wait(0.6)

        slots = [chips[k].get_center() for k in range(5)]
        order = [4, 2, 3, 0, 1]  # b c c a a
        self.play(*[chips[src].animate.move_to(slots[dst])
                    for dst, src in enumerate(order)],
                  run_time=1.2, path_arc=0.45)
        done = txt('reorder freely  →  "bccaa" = word2  ✓', size=30,
                   color=GREEN, weight=BOLD, font=MONO)
        done.move_to([0, -1.75, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("One relabel plus reordering reaches word2 exactly.")
        self.pad()
        self.clear(head, chips, now, move1, move2, done)

    # -- 04 checks 1 and 2 --------------------------------------------------
    def checks_scene(self):
        head = header("THREE CHECKS", "What the moves preserve")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        items = [
            ("1", "same length", "5  =  5", GREEN),
            ("2", "same set of letters", "{a,b,c} = {a,b,c}", GREEN),
            ("3", "same frequency pattern", "counts = ?", YELLOW),
        ]
        rows = VGroup()
        for num, name, detail, color in items:
            card = panel(10.8, 1.05)
            badge = chip(num, color, 0.62)
            badge.move_to(card.get_center() + LEFT * 4.7)
            name_t = txt(name, size=31, weight=BOLD)
            name_t.next_to(badge, RIGHT, buff=0.45)
            det = txt(detail, size=29, color=color, font=MONO)
            det.move_to([5.05 - det.width / 2, card.get_center()[1], 0])
            rows.add(VGroup(card, badge, name_t, det))
        rows.arrange(DOWN, buff=0.35)
        rows.move_to([0, 0.35, 0])

        self.say("Neither move can change length, letter set, or count pattern.")
        self.play(FadeIn(rows[0], shift=RIGHT * 0.25), run_time=0.7)
        self.say("Check 1: both words have length 5.  ✓")
        self.wait(0.9)
        self.play(FadeIn(rows[1], shift=RIGHT * 0.25), run_time=0.7)
        self.say("Check 2: both use exactly {a, b, c}.  ✓")
        self.wait(0.9)
        self.play(FadeIn(rows[2], shift=RIGHT * 0.25), run_time=0.7)
        ring = SurroundingRectangle(rows[2], color=YELLOW, buff=0.08,
                                    stroke_width=4, corner_radius=0.16)
        self.play(Create(ring), run_time=0.5)
        self.say("Check 3 is the interesting one: the frequency pattern.")
        self.pad()
        self.clear(head, rows, ring)

    # -- 05 count + 06 sort -------------------------------------------------
    def count_scene(self):
        head = header("CHECK 3", "Count every letter, then sort")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        base_y = -1.55
        groups = []
        specs = [("word1  \"aabbc\"", BLUE, -3.1, [("a", 2), ("b", 2), ("c", 1)]),
                 ("word2  \"bccaa\"", ORANGE, 3.1, [("a", 2), ("b", 1), ("c", 2)])]
        for label, color, cx, counts in specs:
            lab = txt(label, size=28, color=color, weight=BOLD, font=MONO)
            lab.move_to([cx, 1.85, 0])
            axis = Line([cx - 1.9, base_y, 0], [cx + 1.9, base_y, 0],
                        color=PANEL_EDGE, stroke_width=3)
            bars = VGroup()
            for k, (letter, count) in enumerate(counts):
                bar = freq_bar(letter, count, base_y)
                bar.shift(RIGHT * (cx - 1.15 + k * 1.15))
                bars.add(bar)
            groups.append((lab, axis, bars))

        self.say("Count each letter in both words.")
        self.play(FadeIn(groups[0][0]), FadeIn(groups[0][1]),
                  FadeIn(groups[1][0]), FadeIn(groups[1][1]), run_time=0.6)
        for gi in range(2):
            self.play(
                LaggedStart(*[GrowFromEdge(bar[0], DOWN) for bar in groups[gi][2]],
                            lag_ratio=0.25, run_time=1.1),
                LaggedStart(*[FadeIn(VGroup(bar[1], bar[2]))
                              for bar in groups[gi][2]],
                            lag_ratio=0.25, run_time=1.1),
            )
            if gi == 0:
                self.say("word1: a×2, b×2, c×1.")
            else:
                self.say("word2: a×2, b×1, c×2 — b and c traded counts.")
            self.wait(1.0)
        self.pad()  # end of beat 05

        # 06: sort bars within each group
        self.say("Sort the counts: the pattern is what matters, not the letter.")
        anims = []
        for gi, order in enumerate([[2, 0, 1], [1, 0, 2]]):  # ascending
            bars = groups[gi][2]
            slots = [bars[k].get_center() for k in range(3)]
            for dst, src in enumerate(order):
                target = slots[dst].copy()
                target[1] = bars[src].get_center()[1]
                anims.append(bars[src].animate.move_to(target))
        self.play(*anims, run_time=1.4, path_arc=0.35)

        left = txt("sorted: [1, 2, 2]", size=30, color=BLUE, weight=BOLD,
                   font=MONO)
        left.move_to([-3.1, -2.45, 0])
        right = txt("sorted: [1, 2, 2]", size=30, color=ORANGE, weight=BOLD,
                    font=MONO)
        right.move_to([3.1, -2.45, 0])
        eq = txt("=", size=40, color=GREEN, weight=BOLD)
        eq.move_to([0, -2.45, 0])
        self.play(FadeIn(left, shift=UP * 0.15), FadeIn(right, shift=UP * 0.15),
                  FadeIn(eq), run_time=0.7)
        self.say("[1, 2, 2] on both sides — check 3 passes.  True  ✓")
        verdict = txt("True", size=36, color=GREEN, weight=BOLD, font=MONO)
        verdict.move_to([0, 0.05, 0])
        ring = SurroundingRectangle(verdict, color=GREEN, buff=0.16,
                                    stroke_width=3.5, corner_radius=0.12)
        self.play(FadeIn(verdict, shift=DOWN * 0.15), Create(ring),
                  run_time=0.7)
        self.pad()  # end of beat 06
        self.clear(head, groups[0][0], groups[0][1], groups[0][2],
                   groups[1][0], groups[1][1], groups[1][2],
                   left, right, eq, verdict, ring)

    # -- 07 edge cases --------------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASES", "When the answer is False")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def case_card(cx, title, word_a, word_b, detail, note):
            card = panel(5.9, 3.5).move_to([cx, 0.15, 0])
            t = txt(title, size=27, color=YELLOW, weight=BOLD)
            t.move_to([cx, 1.55, 0])
            ca = word_chips(word_a, 0.58, 0.7)
            ca.move_to([cx, 0.85, 0])
            cb = word_chips(word_b, 0.58, 0.7)
            cb.move_to([cx, 0.05, 0])
            det = txt(detail, size=25, color=RED, font=MONO)
            det.move_to([cx, -0.72, 0])
            nt = txt(note, size=24, color=MUTED)
            nt.move_to([cx, -1.22, 0])
            return VGroup(card, t, ca, cb, det, nt)

        left = case_card(-3.25, "same letters, wrong pattern",
                         "aaabc", "aabbc",
                         "[1, 1, 3]  ≠  [1, 2, 2]",
                         "counts cannot change shape  →  False")
        right = case_card(3.25, "a letter in only one word",
                          "aabbd", "aabbc",
                          "{a, b, d}  ≠  {a, b, c}",
                          "relabeling cannot invent d  →  False")
        self.say("Same letters are not enough — the pattern must match too.")
        self.play(FadeIn(left, shift=UP * 0.2), run_time=0.8)
        self.say('"aaabc" has counts [1, 1, 3], never [1, 2, 2]. False.')
        self.wait(1.4)
        self.play(FadeIn(right, shift=UP * 0.2), run_time=0.8)
        self.say('And "aabbd" brings a d that word2 does not have. False.')
        self.wait(1.4)
        self.say("Fail any one of the three checks, and the words are not close.")
        self.pad()
        self.clear(head, left, right)

    # -- 08 + 09 code ---------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Counters and sorted values")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(12.3, 3.9).move_to([0, 0.0, 0])
        lines_spec = [
            ("from collections import Counter", MUTED, 0),
            ("def closeStrings(word1, word2):", YELLOW, 0),
            ("if len(word1) != len(word2):", INK, 1),
            ("return False", RED, 2),
            ("c1, c2 = Counter(word1), Counter(word2)", INK, 1),
            ("if set(c1) != set(c2):", INK, 1),
            ("return False", RED, 2),
            ("return sorted(c1.values()) == sorted(c2.values())", GREEN, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.55
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.44, 0])
            line.shift(RIGHT * (-5.15 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Reject different lengths, then build two counters.")
        self.play(
            LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                        lag_ratio=0.18, run_time=2.0)
        )
        ring = SurroundingRectangle(VGroup(lines[2], lines[5]), color=YELLOW,
                                    buff=0.12, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(Create(ring), run_time=0.55)
        self.say("Length check first, letter-set check second.")
        self.pad()  # end of beat 08

        ret_ring = SurroundingRectangle(lines[7], color=GREEN, buff=0.12,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, ret_ring), run_time=0.55)
        self.say("Finally compare the sorted frequency values.")
        example = txt("[1, 2, 2]  =  [1, 2, 2]    →    return True", size=28,
                      color=GREEN, font=MONO)
        example.move_to([0, -2.45, 0])
        self.play(FadeIn(example, shift=UP * 0.15), run_time=0.6)
        self.say("Equal patterns mean the words are close.")
        self.pad()  # end of beat 09
        self.clear(head, card, lines, ret_ring, example)

    # -- 10 complexity + recap ------------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            t = txt(title, size=27, color=color, weight=BOLD)
            b = txt(big, size=46, weight=BOLD)
            n = txt(note, size=23, color=MUTED)
            inner = VGroup(t, b, n).arrange(DOWN, buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n)",
                              "count each character once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "at most 26 letters to count", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Counting is one linear pass over each word.")
        self.wait(1.2)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Only 26 possible letters, so extra space is constant.")
        self.wait(1.2)

        recap = txt("Same length  •  Same letters  •  Same count pattern",
                    size=30, color=GREEN, weight=BOLD)
        recap.move_to([0, -1.15, 0])
        self.play(FadeIn(recap, shift=UP * 0.15), run_time=0.7)
        self.say("That three-check pattern is the takeaway.")
        end = txt("1657. Determine if Two Strings Are Close — solved.",
                  size=29, color=MUTED)
        end.move_to([0, -1.95, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.pad()
        self.clear(head, time_card, space_card, recap, end, run_time=0.9)
        self.wait(0.4)
