"""
1456. Maximum Number of Vowels in a Substring of Given Length
LeetCode 75 Manim series, Batch 2.

Render a draft (720p) from the folder containing this file:
    manim -qm 15-lc1456_maximum_number_of_vowels.py MaximumVowelsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 15-lc1456_maximum_number_of_vowels.py MaximumVowelsVideo

No LaTeX and no voiceover/TTS dependency: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (Windows included). A generic synthetic narration version
(Kokoro af_heart) is muxed separately; see lc1456_narration_script.md for the segment manifest.
"""
from manim import (BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn,
                   FadeOut, FadeTransform, LaggedStart, Line,
                   RoundedRectangle, Scene, SurroundingRectangle, Text,
                   Triangle, VGroup, Write)

BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"; MUTED = "#9AA7C7"
BLUE = "#4DA3FF"; ORANGE = "#FF9F43"; GREEN = "#3DDC84"; YELLOW = "#FFD166"
SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"; CHIP = 0.78; STEP = 0.94


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    letter = txt(char, size=int(38 * size / CHIP), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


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


def pointer(label, color):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


VOWELS = set("aeiou")


class MaximumVowelsVideo(Scene):
    def play(self, *args, **kwargs):
        self._clock = getattr(self, "_clock", 0.0) + kwargs.get("run_time", 1.0)
        super().play(*args, **kwargs)

    def wait(self, duration=1.0, **kwargs):
        self._clock = getattr(self, "_clock", 0.0) + duration
        super().wait(duration, **kwargs)

    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self._clock = 0.0
        self.title_scene()
        self.intuition_and_main()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()
        print(f"TOTAL t={self._clock:.2f}")

    def say(self, text, run_time=0.45):
        print(f"CAPTION t={self._clock:.2f} rt={getattr(self.renderer, 'time', -1):.2f} {text}")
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

    def letter_row(self, s, y, size=CHIP, step=STEP):
        chips = VGroup()
        x0 = -(len(s) - 1) * step / 2
        for k, ch in enumerate(s):
            c = chip(ch, GREEN if ch in VOWELS else BLUE, size)
            c.move_to([x0 + k * step, y, 0]); chips.add(c)
        return chips

    def stat_card(self, title, value, color, center):
        card = panel(4.6, 1.7).move_to(center)
        lab = txt(title, size=25, color=color, weight=BOLD, font=MONO)
        lab.move_to(center + UP * 0.45)
        val = txt(value, size=42, weight=BOLD, font=MONO)
        val.move_to(center + DOWN * 0.35)
        return VGroup(card, lab, val), val

    # (1) title
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   SLIDING WINDOW",
                    size=23, color=YELLOW, weight=BOLD).move_to([0, 2.95, 0])
        num = txt("1456.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Maximum Number of Vowels", size=52, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("In a substring of length k, how many vowels can you catch?",
                   size=31, color=MUTED).move_to([0, 1.38, 0])
        card = panel(11.2, 2.15).move_to([0, -0.05, 0])
        letters = self.letter_row("education", 0, size=0.62, step=0.74)
        verdict = txt("3", size=40, color=GREEN, weight=BOLD, font=MONO)
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(letters, arrow, verdict).arrange(RIGHT, buff=0.45)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(
            txt('s = "education",  k = 4', size=24, color=BLUE, font=MONO),
            txt("return 3", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.6)
        labels.move_to(card.get_center() + DOWN * 0.62)
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Catch as many vowels as possible in a window of length k.")
        self.wait(2.4)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in letters],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(arrow), FadeIn(verdict), run_time=0.9)
        self.play(FadeIn(labels, shift=UP * 0.1), run_time=0.5)
        self.say('s = "education", k = 4  →  3 vowels. Which substring?')
        self.wait(3.4)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Pick any substring of exactly k letters (contiguous).",
                size=29),
            txt("Vowels are a, e, i, o, u. Return the largest vowel count.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Exactly k neighbouring letters; vowels are a, e, i, o, u.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # (2)+(3) sliding window
    def intuition_and_main(self):
        head = header("THE IDEA", "Slide the window, adjust the count")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        s = "education"
        chips = self.letter_row(s, 1.55)
        lab = txt("s", size=30, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.4)
        ktag = txt("k = 4", size=32, color=YELLOW, weight=BOLD, font=MONO)
        ktag.next_to(chips, RIGHT, buff=0.4)
        legend = VGroup(chip("a", GREEN, 0.5),
                        txt("vowel", size=24, color=GREEN, weight=BOLD),
                        chip("b", BLUE, 0.5),
                        txt("consonant", size=24, color=BLUE, weight=BOLD),
                        ).arrange(RIGHT, buff=0.22).move_to([0, 0.68, 0])
        self.play(FadeIn(lab), FadeIn(ktag), FadeIn(legend),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.08, run_time=0.9), run_time=0.9)
        self.say("Green letters are vowels. Count them inside the window.")
        self.wait(2.6)

        def bracket(start):
            return SurroundingRectangle(
                VGroup(chips[start], chips[start + 3]), color=YELLOW,
                buff=0.14, stroke_width=5, corner_radius=0.18)

        win = bracket(0)
        self.play(Create(win), run_time=0.6)
        count_card, count_val = self.stat_card(
            "vowels in window", "2", BLUE, [-2.85, -0.75, 0])
        best_card, best_val = self.stat_card(
            "best so far", "2", GREEN, [2.85, -0.75, 0])
        self.play(FadeIn(count_card, shift=UP * 0.2),
                  FadeIn(best_card, shift=UP * 0.2), run_time=0.7)
        self.say('First window "educ": e and u — count 2, best 2.')
        self.wait(3.0)
        status = txt("slide:  +1 if a vowel enters, −1 if one leaves",
                     size=28, color=YELLOW, weight=BOLD, font=MONO)
        status.move_to([0, -2.35, 0])
        self.play(FadeIn(status), run_time=0.5)
        self.wait(1.8)

        def set_status(text, color=INK):
            nonlocal status
            new = txt(text, size=28, color=color, weight=BOLD, font=MONO)
            new.move_to([0, -2.35, 0])
            self.play(FadeTransform(status, new), run_time=0.4); status = new

        def set_val(card_group, old, text):
            new = txt(text, size=42, weight=BOLD, font=MONO)
            new.move_to(old.get_center())
            self.play(FadeTransform(old, new), run_time=0.45)
            card_group.add(new); return new

        slides = [
            (1, 0, 4, "e leaves (−1), a enters (+1)  →  count 2", "2", None,
             "e leaves, a enters: minus one, plus one. Still 2."),
            (2, 1, 5, "d leaves (0), c enters (0)  →  count 2", "2", None,
             "d and c are consonants: nothing changes."),
            (3, 2, 6, "u leaves (−1), i enters (+1)  →  count 2", "2", None,
             "u leaves, i enters. The count holds at 2."),
            (4, 3, 7, "c leaves (0), o enters (+1)  →  count 3", "3", "3",
             'c leaves, o enters — "atio" has three vowels. New best!'),
            (5, 4, 8, "a leaves (−1), n enters (0)  →  count 2", "2", None,
             "a leaves, n enters: back to 2. Best stays 3."),
        ]
        for start, leave, enter, eq, c, b, cap in slides:
            self.say(cap)
            self.play(chips[leave].animate.set_opacity(0.45),
                      chips[enter].animate.scale(1.12), run_time=0.4)
            set_status(eq, GREEN if b else INK)
            self.play(win.animate.move_to(bracket(start).get_center()),
                      chips[enter].animate.scale(1 / 1.12), run_time=0.8)
            count_val = set_val(count_card, count_val, c)
            if b:
                best_val = set_val(best_card, best_val, b)
            self.wait(1.4)

        self.say('Best is 3, from "atio". That is the answer.')
        self.wait(3.0)
        self.clear(head, lab, ktag, legend, chips, win, count_card,
                   best_card, status)

    # (4) edge: all vowels / no vowels
    def edge_scene(self):
        head = header("EDGE CASES", "All vowels, or none at all")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        rows = []
        specs = [("aeiou", 1.55, "k = 3  →  count 3, the most possible",
                  GREEN),
                 ("bcdfg", -0.35, "k = 3  →  count 0, and best stays 0",
                  ORANGE)]
        for s, y, note, color in specs:
            chips = self.letter_row(s, y, size=0.72, step=0.88)
            chips.shift(LEFT * 2.9)
            win = SurroundingRectangle(
                VGroup(chips[0], chips[2]), color=YELLOW, buff=0.13,
                stroke_width=5, corner_radius=0.16)
            label = txt(note, size=24, color=color, weight=BOLD, font=MONO)
            label.move_to([3.3, y, 0])
            rows.append((chips, win, label))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15)
                                for c in rows[0][0]],
                              lag_ratio=0.12, run_time=0.8), run_time=0.8)
        self.say('All vowels: any window of 3 is full — count 3.')
        self.play(Create(rows[0][1]), FadeIn(rows[0][2], shift=LEFT * 0.15),
                  run_time=0.7)
        self.wait(2.4)
        # slide the all-vowel window to show it stays 3
        target = SurroundingRectangle(
            VGroup(rows[0][0][2], rows[0][0][4]), color=YELLOW, buff=0.13,
            stroke_width=5, corner_radius=0.16)
        self.play(rows[0][1].animate.move_to(target.get_center()), run_time=0.8)
        self.say("Sliding swaps one vowel for another: still 3.")
        self.wait(2.4)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15)
                                for c in rows[1][0]],
                              lag_ratio=0.12, run_time=0.8), run_time=0.8)
        self.say("No vowels at all: the count never leaves zero.")
        self.play(Create(rows[1][1]), FadeIn(rows[1][2], shift=LEFT * 0.15),
                  run_time=0.7)
        self.wait(2.6)
        note = txt("Either way, no special-casing: the same slide handles both.",
                   size=28, color=YELLOW, weight=BOLD).move_to([0, -1.85, 0])
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.5)
        self.say("No special cases needed — the same slide handles both.")
        self.wait(3.2)
        self.clear(head, note,
                   *[g for row in rows for g in row])

    # (5) code
    def code_scene(self):
        head = header("THE SOLUTION", "Seven lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 3.9).move_to([0, 0.0, 0])
        lines_spec = [
            ("def maxVowels(s, k):", YELLOW, 0),
            ('vowels = set("aeiou")', GREEN, 1),
            ("count = sum(c in vowels for c in s[:k])", BLUE, 1),
            ("best = count", GREEN, 1),
            ("for i in range(k, len(s)):", INK, 1),
            ("count += (s[i] in vowels) - (s[i-k] in vowels)", ORANGE, 2),
            ("best = max(best, count)", GREEN, 2),
            ("return best", INK, 1),
        ]
        lines = VGroup(); top_y = card.get_center()[1] + 1.52
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.42, 0])
            line.shift(RIGHT * (-5.1 + indent * 0.55 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Count the first window, then slide it letter by letter.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.0), run_time=2.0)
        self.wait(1.8)
        ring1 = SurroundingRectangle(lines[5], color=ORANGE, buff=0.12,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring1), run_time=0.55)
        self.say("Booleans act as 1 and 0: entering minus leaving.")
        self.wait(3.0)
        ring2 = SurroundingRectangle(VGroup(lines[6], lines[7]), color=GREEN,
                                     buff=0.12, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(FadeTransform(ring1, ring2), run_time=0.55)
        self.say("Track the best count seen at any window position.")
        self.wait(3.0)
        self.play(FadeOut(ring2), run_time=0.4)
        self.clear(head, card, lines)

    # (6) complexity
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            c = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=23, color=MUTED)).arrange(DOWN, buff=0.2)
            inner.move_to(c.get_center()); return VGroup(c, inner)

        time_card = cost_card("TIME", "O(n)", "each letter enters and leaves once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)", "a five-vowel set and two counts", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass, two counters: O(n) time, O(1) space.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        pattern = VGroup(*[chip(c, GREEN, 0.62)
                           for c in "atio"]).arrange(RIGHT, buff=0.11)
        recap = txt("Slide the window; vowels entering add, leaving subtract.",
                    size=27, color=GREEN, weight=BOLD)
        if recap.width > 8.6:
            recap.scale_to_fit_width(8.6)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15), run_time=0.8)
        self.say("Slide the window; vowels entering add, leaving subtract.")
        self.wait(3.6)
        end = txt("1456. Maximum Number of Vowels — solved.",
                  size=30, color=MUTED).move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)
