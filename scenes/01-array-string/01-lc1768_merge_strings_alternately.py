"""
1768. Merge Strings Alternately -- LeetCode 75, seq 1 (Array / String).

Render a draft (720p) from the folder containing this file:
    manim -qm 01-lc1768_merge_strings_alternately.py MergeStringsAlternatelyVideo

Render the final at 1080p:
    manim -qh 01-lc1768_merge_strings_alternately.py MergeStringsAlternatelyVideo

No LaTeX and no voiceover/TTS: English narration is shown as on-screen
captions, so this renders anywhere Manim + FFmpeg are installed.
"""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    FadeTransform,
    LaggedStart,
    Line,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)

BG = "#0B1020"
PANEL = "#151D33"
PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"
MUTED = "#9AA7C7"
BLUE = "#4DA3FF"    # word1
ORANGE = "#FF9F43"  # word2
GREEN = "#3DDC84"   # result
YELLOW = "#FFD166"  # accent / highlight

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.78
STEP = 0.94
ROW_X0 = -1.15  # centre x of the first chip in every row


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.13, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    letter = txt(char, size=38, weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


def empty_slot():
    return RoundedRectangle(
        corner_radius=0.13, width=CHIP, height=CHIP,
        stroke_color=MUTED, stroke_width=2, stroke_opacity=0.35,
        fill_opacity=0,
    )


def make_row(label, word, color, y):
    """Label + chips for `word`, first chip centred at (ROW_X0, y)."""
    chips = VGroup()
    for k, char in enumerate(word):
        c = chip(char, color)
        c.move_to([ROW_X0 + k * STEP, y, 0])
        chips.add(c)
    lab = txt(label, size=30, color=color, weight=BOLD, font=MONO)
    lab.next_to(chips, LEFT, buff=0.45)
    return VGroup(lab, chips), chips


def make_slots(n, y):
    slots = VGroup()
    for k in range(n):
        s = empty_slot()
        s.move_to([ROW_X0 + k * STEP, y, 0])
        slots.add(s)
    lab = txt("result", size=30, color=GREEN, weight=BOLD, font=MONO)
    lab.next_to(slots, LEFT, buff=0.45)
    return VGroup(lab, slots), slots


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


def pointer(label, color):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


class MergeStringsAlternatelyVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None

        self.title_scene()
        self.intuition_and_main()
        self.unequal_scene()
        self.code_scene()
        self.complexity_scene()

    # -- helpers ---------------------------------------------------------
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

    def take(self, source_chip, slot, char, color, run_time=0.8):
        """Highlight a source chip and fly a copy into a result slot."""
        ring = SurroundingRectangle(
            source_chip, color=YELLOW, buff=0.07, stroke_width=5,
            corner_radius=0.16,
        )
        self.play(Create(ring), run_time=0.3)
        flying = chip(char, GREEN)
        flying.move_to(source_chip.get_center())
        self.add(flying)
        self.play(
            flying.animate.move_to(slot.get_center()),
            FadeOut(ring),
            run_time=run_time, path_arc=-0.55,
        )
        self.play(source_chip.animate.set_opacity(0.32), run_time=0.25)
        return flying

    # -- (a) title / hook / problem --------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   STRINGS",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("1768.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Merge Strings Alternately", size=58, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Two words go in. One interleaved word comes out.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(10.6, 2.15).move_to([0, -0.05, 0])
        w1 = VGroup(*[chip(c, BLUE, 0.66) for c in "abc"]).arrange(RIGHT, buff=0.12)
        w2 = VGroup(*[chip(c, ORANGE, 0.66) for c in "pqr"]).arrange(RIGHT, buff=0.12)
        res = VGroup(*[chip(c, GREEN, 0.66) for c in "apbqcr"]).arrange(RIGHT, buff=0.12)
        plus = txt("+", size=40, color=MUTED, weight=BOLD)
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(w1, plus, w2, arrow, res).arrange(RIGHT, buff=0.38)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(
            txt('word1 = "abc"', size=24, color=BLUE, font=MONO),
            txt('word2 = "pqr"', size=24, color=ORANGE, font=MONO),
            txt('return "apbqcr"', size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.05)
        labels.move_to(card.get_center() + DOWN * 0.62)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Merge two strings by taking letters in alternating order.")
        self.wait(1.6)
        self.play(FadeIn(card), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w1],
                        lag_ratio=0.15, run_time=0.7),
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in w2],
                        lag_ratio=0.15, run_time=0.7),
            FadeIn(plus), FadeIn(arrow),
        )
        self.play(
            LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                        lag_ratio=0.12, run_time=0.9),
            FadeIn(labels, shift=UP * 0.1),
        )
        self.say('Start with word1: a, then p, then b, then q …')
        self.wait(2.2)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Alternate letters, starting with word1.", size=29),
            txt("If one word is longer, append what is left of it.", size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("That is the whole problem. Now let's watch it happen.")
        self.wait(2.4)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- (b) intuition + (c) main animation ------------------------------
    def intuition_and_main(self):
        head = header("THE IDEA", "Two pointers, taking turns")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        row1, chips1 = make_row("word1", "abc", BLUE, 1.55)
        row2, chips2 = make_row("word2", "pqr", ORANGE, 0.35)
        slots_group, slots = make_slots(6, -1.15)
        self.play(FadeIn(row1, shift=RIGHT * 0.2),
                  FadeIn(row2, shift=RIGHT * 0.2), run_time=0.7)
        self.say("Keep one pointer in each word: i for word1, j for word2.")
        self.wait(1.4)

        pi = pointer("i", BLUE)
        pi.next_to(chips1[0], DOWN, buff=0.12)
        pj = pointer("j", ORANGE)
        pj.next_to(chips2[0], DOWN, buff=0.12)
        self.play(FadeIn(pi, shift=UP * 0.15), FadeIn(pj, shift=UP * 0.15),
                  run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(slots_group), run_time=0.6)
        self.say("Each turn, copy the pointed letter into the result.")
        self.wait(1.8)

        built = ""
        result_text = txt('result = ""', size=30, color=GREEN, font=MONO)
        result_text.move_to([0.35, -2.25, 0])
        self.play(FadeIn(result_text), run_time=0.5)

        landed = VGroup()
        plan = [("word1", chips1, 0, "a", BLUE, pi, "i"),
                ("word2", chips2, 0, "p", ORANGE, pj, "j"),
                ("word1", chips1, 1, "b", BLUE, pi, "i"),
                ("word2", chips2, 1, "q", ORANGE, pj, "j"),
                ("word1", chips1, 2, "c", BLUE, pi, "i"),
                ("word2", chips2, 2, "r", ORANGE, pj, "j")]
        for turn, (name, chips, idx, char, color, ptr, plabel) in enumerate(plan):
            self.say(f"{name}'s turn — take '{char}'  ({plabel} = {idx}).")
            flying = self.take(chips[idx], slots[turn], char, color)
            landed.add(flying)
            built += char
            new_text = txt(f'result = "{built}"', size=30,
                           color=GREEN, font=MONO)
            new_text.move_to(result_text.get_center())
            self.play(FadeTransform(result_text, new_text), run_time=0.35)
            result_text = new_text
            if idx + 1 < len(chips):
                self.play(
                    ptr.animate.next_to(chips[idx + 1], DOWN, buff=0.12),
                    run_time=0.45,
                )
            self.wait(0.55)

        done = txt('Done:  "abc" + "pqr"  →  "apbqcr"',
                   size=34, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([0.35, -2.25, 0])
        self.play(FadeTransform(result_text, done),
                  FadeOut(pi), FadeOut(pj), run_time=0.6)
        self.say("Every letter used exactly once, in alternating order.")
        self.wait(2.6)
        self.clear(head, row1, row2, slots_group, landed, done)

    # -- (d) unequal lengths ---------------------------------------------
    def unequal_scene(self):
        head = header("EDGE CASE", "What if the words differ in length?")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        row1, chips1 = make_row("word1", "ab", BLUE, 1.55)
        row2, chips2 = make_row("word2", "pqrs", ORANGE, 0.35)
        slots_group, slots = make_slots(6, -1.15)
        self.play(FadeIn(row1, shift=RIGHT * 0.2),
                  FadeIn(row2, shift=RIGHT * 0.2),
                  FadeIn(slots_group), run_time=0.7)
        self.say('Now word1 = "ab" runs out first. Watch the tail of word2.')
        self.wait(1.8)

        landed = VGroup()
        plan = [(chips1, 0, "a", BLUE), (chips2, 0, "p", ORANGE),
                (chips1, 1, "b", BLUE), (chips2, 1, "q", ORANGE)]
        for turn, (chips, idx, char, color) in enumerate(plan):
            landed.add(self.take(chips[idx], slots[turn], char, color,
                                 run_time=0.6))
            self.wait(0.3)

        tail = VGroup(chips2[2], chips2[3])
        brace_ring = SurroundingRectangle(
            tail, color=YELLOW, buff=0.1, stroke_width=4, corner_radius=0.16)
        tail_label = txt("leftover tail", size=25, color=YELLOW, weight=BOLD)
        tail_label.next_to(brace_ring, RIGHT, buff=0.35)
        self.play(Create(brace_ring), FadeIn(tail_label, shift=LEFT * 0.15),
                  run_time=0.6)
        self.say("word1 is empty, so append the rest of word2 as-is: r, s.")
        self.wait(1.6)
        for k, char in enumerate("rs"):
            landed.add(self.take(chips2[2 + k], slots[4 + k], char, ORANGE,
                                 run_time=0.6))
            self.wait(0.3)
        self.play(FadeOut(brace_ring), FadeOut(tail_label), run_time=0.4)

        done = txt('Done:  "ab" + "pqrs"  →  "apbqrs"',
                   size=34, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([0.35, -2.25, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("No padding, no gaps — the tail simply follows.")
        self.wait(2.6)
        self.clear(head, row1, row2, slots_group, landed, done)

    # -- (e) code ----------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Four lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(12.3, 3.55).move_to([0, 0.05, 0])
        lines_spec = [
            ("from itertools import zip_longest", MUTED, 0),
            ("def mergeAlternately(word1, word2):", YELLOW, 0),
            ("result = []", INK, 1),
            ("for a, b in zip_longest(word1, word2,", INK, 1),
            ('fillvalue=""):', INK, 3),
            ("result.append(a + b)", GREEN, 2),
            ('return "".join(result)', INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.38
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=26, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.46, 0])
            line.shift(RIGHT * (-4.55 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("zip_longest pairs up the letters from both words.")
        self.play(
            LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                        lag_ratio=0.22, run_time=2.2)
        )
        self.wait(1.4)

        loop_ring = SurroundingRectangle(
            VGroup(lines[3], lines[4]), color=YELLOW, buff=0.12,
            stroke_width=3.5,
            corner_radius=0.1)
        self.play(Create(loop_ring), run_time=0.55)
        self.say('fillvalue="" lets the longer word keep going on its own.')
        self.wait(2.6)

        append_ring = SurroundingRectangle(
            lines[5], color=GREEN, buff=0.12, stroke_width=3.5,
            corner_radius=0.1)
        self.play(FadeTransform(loop_ring, append_ring), run_time=0.55)
        self.say("a + b keeps the order: word1's letter, then word2's.")
        self.wait(2.6)
        self.play(FadeOut(append_ring), run_time=0.4)
        self.say("Join the pieces, and that is the merged string.")
        self.wait(2.2)
        self.clear(head, card, lines)

    # -- (f) complexity + recap ------------------------------------------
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

        time_card = cost_card("TIME", "O(n + m)",
                              "visit each character once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n + m)",
                               "the result holds every character", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("n and m are the two word lengths. One pass, no re-reads.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)

        pattern = VGroup(
            *[chip(c, BLUE if k % 2 == 0 else ORANGE, 0.62)
              for k, c in enumerate("apbqcr")]
        ).arrange(RIGHT, buff=0.11)
        recap = txt("Interleave the pair, then append the tail.",
                    size=28, color=GREEN, weight=BOLD)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                        lag_ratio=0.1, run_time=0.9),
            FadeIn(recap, shift=LEFT * 0.15),
        )
        self.say("That interleave-then-append pattern is the takeaway.")
        self.wait(2.8)

        end = txt("1768. Merge Strings Alternately — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.clear(head, time_card, space_card, pattern, recap, end,
                   run_time=0.9)
        self.wait(0.4)
