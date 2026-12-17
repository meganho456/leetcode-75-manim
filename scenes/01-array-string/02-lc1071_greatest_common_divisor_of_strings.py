"""
1071. Greatest Common Divisor of Strings -- LeetCode 75 Manim series, Batch 1.

Render a draft (720p) from the folder containing this file:
    manim -qm 02-lc1071_greatest_common_divisor_of_strings.py GreatestCommonDivisorOfStringsVideo

Render the final at 1080p30:
    manim -qh --frame_rate 30 02-lc1071_greatest_common_divisor_of_strings.py GreatestCommonDivisorOfStringsVideo

Self-contained: no LaTeX, Text only. English captions on every beat, so the
silent render still teaches; placeholder narration is muxed on afterwards
(see lc1071_narration_script.md).
"""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, DashedLine, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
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
RED = "#FF6B6B"

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.78
STEP = 0.94
ROW_X0 = -1.15


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    letter = txt(char, size=int(size * 48), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


def make_row(label, word, color, y, x0=ROW_X0, step=STEP, size=CHIP):
    chips = VGroup()
    for k, char in enumerate(word):
        c = chip(char, color, size)
        c.move_to([x0 + k * step, y, 0])
        chips.add(c)
    lab = txt(label, size=28, color=color, weight=BOLD, font=MONO)
    lab.next_to(chips, LEFT, buff=0.45)
    return VGroup(lab, chips), chips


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


class GreatestCommonDivisorOfStringsVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.commute_scene()
        self.gcd_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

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

    # -- title / hook / problem in our own words -------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   STRINGS", size=23,
                    color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("1071.", size=38, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Greatest Common Divisor of Strings", size=48, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.scale_to_fit_width(12.6)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Two strings, both tiled by repeats of one smaller block.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.15).move_to([0, -0.05, 0])
        w1 = VGroup(*[chip(c, BLUE, 0.6) for c in "ABABAB"]).arrange(RIGHT, buff=0.1)
        w2 = VGroup(*[chip(c, ORANGE, 0.6) for c in "ABAB"]).arrange(RIGHT, buff=0.1)
        res = VGroup(*[chip(c, GREEN, 0.6) for c in "AB"]).arrange(RIGHT, buff=0.1)
        plus = txt("+", size=36, color=MUTED, weight=BOLD)
        arrow = Arrow(LEFT * 0.32, RIGHT * 0.32, color=YELLOW, buff=0, stroke_width=6)
        example = VGroup(w1, plus, w2, arrow, res).arrange(RIGHT, buff=0.34)
        example.move_to(card.get_center() + UP * 0.3)
        labels = VGroup(
            txt('str1 = "ABABAB"', size=23, color=BLUE, font=MONO),
            txt('str2 = "ABAB"', size=23, color=ORANGE, font=MONO),
            txt('return "AB"', size=23, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=0.9)
        labels.move_to(card.get_center() + DOWN * 0.62)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Find the largest block that tiles both strings exactly.")
        self.wait(5.2)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w1],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w2],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(plus), FadeIn(arrow))
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                              lag_ratio=0.15, run_time=0.7),
                  FadeIn(labels, shift=UP * 0.1))
        self.say('"AB" repeated tiles both — and no longer block does.')
        self.wait(5.4)
        problem = VGroup(
            txt("The task", size=30, color=YELLOW, weight=BOLD),
            txt("Return the longest string that can be repeated to build both inputs.",
                size=28),
            txt("If no such block exists, return the empty string.", size=28),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.2, -2.05, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("That is the whole problem. Now the key insight.")
        self.wait(3.85)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- intuition: tiling + commutativity -------------------------------
    def commute_scene(self):
        head = header("THE IDEA", "If they share a tile, order cannot matter")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row1, chips1 = make_row("str1", "ABABAB", BLUE, 1.55)
        row2, chips2 = make_row("str2", "ABAB", ORANGE, 0.45)
        self.play(FadeIn(row1, shift=RIGHT * 0.2), FadeIn(row2, shift=RIGHT * 0.2),
                  run_time=0.7)
        self.say("Group each string into its repeating tiles.")
        self.wait(2.2)
        rings = VGroup()
        for chips, count in ((chips1, 3), (chips2, 2)):
            for k in range(count):
                rings.add(SurroundingRectangle(
                    VGroup(chips[2 * k], chips[2 * k + 1]), color=YELLOW,
                    buff=0.08, stroke_width=3.5, corner_radius=0.16))
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.18,
                              run_time=1.4))
        tile_lab = txt('tile = "AB"', size=28, color=YELLOW, weight=BOLD, font=MONO)
        tile_lab.move_to([4.6, 1.0, 0])
        self.play(FadeIn(tile_lab, shift=LEFT * 0.15), run_time=0.5)
        self.say("Both are just copies of the same tile, side by side.")
        self.wait(3.6)
        self.play(FadeOut(rings), FadeOut(tile_lab), run_time=0.5)

        # concatenations, built chip by chip in the two orders
        self.say("So str1 + str2 must equal str2 + str1. Let's check.")
        self.wait(0.8)
        concat1 = VGroup()
        colors1 = [BLUE] * 6 + [ORANGE] * 4
        for k, c in enumerate("ABABABABAB"):
            cc = chip(c, colors1[k], 0.54)
            cc.move_to([-2.75 + k * 0.64, -0.85, 0])
            concat1.add(cc)
        lab1 = txt("str1+str2", size=24, color=BLUE, weight=BOLD, font=MONO)
        lab1.next_to(concat1, LEFT, buff=0.35)
        concat2 = VGroup()
        colors2 = [ORANGE] * 4 + [BLUE] * 6
        for k, c in enumerate("ABABABABAB"):
            cc = chip(c, colors2[k], 0.54)
            cc.move_to([-2.75 + k * 0.64, -1.75, 0])
            concat2.add(cc)
        lab2 = txt("str2+str1", size=24, color=ORANGE, weight=BOLD, font=MONO)
        lab2.next_to(concat2, LEFT, buff=0.35)
        self.play(FadeIn(lab1),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.12) for c in concat1],
                              lag_ratio=0.07, run_time=1.0))
        self.play(FadeIn(lab2),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in concat2],
                              lag_ratio=0.07, run_time=1.0))
        # compare column by column
        for k in range(0, 10, 2):
            pair = VGroup(concat1[k], concat1[k + 1], concat2[k], concat2[k + 1])
            ring = SurroundingRectangle(pair, color=GREEN, buff=0.06,
                                        stroke_width=3, corner_radius=0.12)
            self.play(Create(ring), run_time=0.28)
            self.play(FadeOut(ring), run_time=0.18)
        eq = txt("identical  ✓", size=32, color=GREEN, weight=BOLD)
        eq.move_to([4.55, -1.3, 0])
        self.play(FadeIn(eq, shift=LEFT * 0.15), run_time=0.5)
        self.say('Both read "AB" five times. They commute — a tile exists.')
        self.wait(4.15)
        self.clear(head, row1, row2, lab1, lab2, concat1, concat2, eq)

    # -- gcd of lengths, prefix, verify ----------------------------------
    def gcd_scene(self):
        head = header("THE MECHANISM", "The tile length is gcd(6, 4) = 2")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def len_card(label, value, color):
            card = panel(2.6, 1.55)
            inner = VGroup(txt(label, size=24, color=color, weight=BOLD, font=MONO),
                           txt(value, size=44, weight=BOLD)).arrange(DOWN, buff=0.14)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        c1 = len_card("len(str1)", "6", BLUE).move_to([-3.6, 1.35, 0])
        c2 = len_card("len(str2)", "4", ORANGE).move_to([-0.55, 1.35, 0])
        gcd_card = panel(3.3, 1.55).move_to([3.15, 1.35, 0])
        gcd_inner = VGroup(txt("gcd(6, 4)", size=26, color=YELLOW, weight=BOLD, font=MONO),
                           txt("2", size=44, color=GREEN, weight=BOLD)).arrange(DOWN, buff=0.14)
        gcd_inner.move_to(gcd_card.get_center())
        gcd_group = VGroup(gcd_card, gcd_inner)
        self.play(FadeIn(c1, shift=UP * 0.2), FadeIn(c2, shift=UP * 0.2), run_time=0.7)
        self.say("A tile length must divide both lengths: 6 and 4.")
        self.wait(3.2)
        self.play(FadeIn(gcd_group, shift=UP * 0.2), run_time=0.7)
        self.say("The greatest common divisor is 2 — the longest possible tile.")
        self.wait(4.0)

        row1, chips1 = make_row("str1", "ABABAB", BLUE, -0.15)
        self.play(FadeIn(row1, shift=RIGHT * 0.2), run_time=0.6)
        ring = SurroundingRectangle(VGroup(chips1[0], chips1[1]), color=GREEN,
                                    buff=0.09, stroke_width=4.5, corner_radius=0.16)
        self.play(Create(ring), run_time=0.5)
        self.say("Take the first 2 characters as the candidate tile.")
        self.wait(1.4)
        # candidate flies down to a result slot
        cand = VGroup(chip("A", GREEN), chip("B", GREEN)).arrange(RIGHT, buff=0.16)
        cand.move_to(VGroup(chips1[0], chips1[1]).get_center())
        cand_lab = txt("candidate", size=26, color=GREEN, weight=BOLD)
        self.add(cand)
        self.play(cand.animate.move_to([0.35, -1.35, 0]), FadeOut(ring), run_time=0.9)
        cand_lab.next_to(cand, LEFT, buff=0.4)
        self.play(FadeIn(cand_lab), run_time=0.4)
        self.wait(2.6)

        # verify tiling both strings with AB blocks
        self.say('Verify: "AB" × 3 rebuilds str1, "AB" × 2 rebuilds str2.')
        blocks1 = VGroup()
        for k in range(3):
            b = VGroup(chip("A", GREEN, 0.6), chip("B", GREEN, 0.6)).arrange(RIGHT, buff=0.08)
            b.move_to([-1.15 + (2 * k + 0.5) * STEP, -2.25, 0])
            blocks1.add(b)
        lab_v = txt('"AB"×3 = str1', size=25, color=GREEN, weight=BOLD, font=MONO)
        lab_v.next_to(blocks1, RIGHT, buff=0.45)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.12) for b in blocks1],
                              lag_ratio=0.2, run_time=1.0), FadeIn(lab_v))
        self.wait(3.4)
        done = txt('return "AB"', size=32, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([4.7, -1.35, 0])
        self.play(FadeIn(done, shift=LEFT * 0.15), run_time=0.5)
        self.say("It tiles both perfectly, so it is the answer.")
        self.wait(2.8)
        self.clear(head, c1, c2, gcd_group, row1, cand, cand_lab, blocks1, lab_v, done)

    # -- edge case ---------------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASE", "No shared tile: return the empty string")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row1, _ = make_row("str1", "LEET", BLUE, 1.55)
        row2, _ = make_row("str2", "CODE", ORANGE, 0.55)
        self.play(FadeIn(row1, shift=RIGHT * 0.2), FadeIn(row2, shift=RIGHT * 0.2),
                  run_time=0.7)
        self.say('Try str1 = "LEET" and str2 = "CODE". Run the same check.')
        self.wait(1.0)

        def concat(word_colors, y):
            g = VGroup()
            for k, (c, col) in enumerate(word_colors):
                cc = chip(c, col, 0.58)
                cc.move_to([-2.2 + k * 0.68, y, 0])
                g.add(cc)
            return g

        c1 = concat([(c, BLUE) for c in "LEET"] + [(c, ORANGE) for c in "CODE"], -0.55)
        c2 = concat([(c, ORANGE) for c in "CODE"] + [(c, BLUE) for c in "LEET"], -1.45)
        lab1 = txt("str1+str2", size=24, color=BLUE, weight=BOLD, font=MONO)
        lab1.next_to(c1, LEFT, buff=0.35)
        lab2 = txt("str2+str1", size=24, color=ORANGE, weight=BOLD, font=MONO)
        lab2.next_to(c2, LEFT, buff=0.35)
        self.play(FadeIn(lab1), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in c1],
                                            lag_ratio=0.07, run_time=0.9))
        self.play(FadeIn(lab2), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in c2],
                                            lag_ratio=0.07, run_time=0.9))
        ring = SurroundingRectangle(VGroup(c1[0], c2[0]), color=RED, buff=0.07,
                                    stroke_width=4, corner_radius=0.12)
        self.play(Create(ring), run_time=0.5)
        neq = txt('"LEETCODE" ≠ "CODELEET"', size=30, color=RED, weight=BOLD, font=MONO)
        neq.move_to([0.4, -2.3, 0])
        self.play(FadeIn(neq, shift=UP * 0.12), run_time=0.5)
        self.say("They differ from the very first letter — no tile can work.")
        self.wait(1.2)
        ret = txt('return ""', size=34, color=YELLOW, weight=BOLD, font=MONO)
        ret.move_to([4.9, -1.0, 0])
        self.play(FadeIn(ret, shift=LEFT * 0.15), run_time=0.5)
        self.wait(1.2)
        self.clear(head, row1, row2, lab1, lab2, c1, c2, ring, neq, ret)

    # -- code --------------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Five lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 3.4).move_to([0, 0.1, 0])
        lines_spec = [
            ("import math", MUTED, 0),
            ("def gcdOfStrings(str1, str2):", YELLOW, 0),
            ("if str1 + str2 != str2 + str1:", INK, 1),
            ('return ""', RED, 2),
            ("return str1[:math.gcd(len(str1), len(str2))]", GREEN, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.15
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=27, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.55, 0])
            line.shift(RIGHT * (-5.3 + indent * 0.55 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("First the commutativity check; fail it, return empty.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.22, run_time=2.0))
        self.wait(0.6)
        ring = SurroundingRectangle(VGroup(lines[2], lines[3]), color=YELLOW,
                                    buff=0.12, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring), run_time=0.55)
        self.say("This one comparison rules out every impossible pair.")
        self.wait(1.2)
        ring2 = SurroundingRectangle(lines[4], color=GREEN, buff=0.12,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, ring2), run_time=0.55)
        self.say("Otherwise slice the gcd-length prefix. That is the tile.")
        self.wait(1.0)
        self.play(FadeOut(ring2), run_time=0.4)
        self.wait(0.6)
        self.clear(head, card, lines)

    # -- complexity + recap ------------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=22, color=MUTED)).arrange(DOWN, buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n + m)",
                              "compare the concatenations", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n + m)",
                               "the two concatenated strings", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("n and m are the two lengths; the comparison dominates.")
        self.wait(1.2)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.2)
        pattern = VGroup(*[chip(c, GREEN, 0.62) for c in "AB"]).arrange(RIGHT, buff=0.11)
        recap = txt("If they commute, the answer is the gcd-length prefix.",
                    size=28, color=GREEN, weight=BOLD)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Commute, then take the gcd-length prefix. That is the pattern.")
        self.wait(1.55)
        end = txt("1071. Greatest Common Divisor of Strings — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)
