"""
151. Reverse Words in a String -- LeetCode 75 Manim video (Batch 1, seq 6).

Render a draft (720p) from the folder containing this file:
    manim -qm 06-lc151_reverse_words_in_a_string.py ReverseWordsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 06-lc151_reverse_words_in_a_string.py ReverseWordsVideo

No LaTeX and no voiceover/TTS in the scene: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (including Windows). The voiced final muxes the Aria placeholder
segments from narration_segments_placeholder/ onto this render; see
lc151_narration_script.md.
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
    VGroup,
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

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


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


def word_chip(word, color, height=0.78):
    width = max(0.95, 0.34 * len(word) + 0.45)
    box = RoundedRectangle(
        corner_radius=0.14, width=width, height=height,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    label = txt(word, size=32, weight=BOLD, font=MONO)
    label.move_to(box.get_center())
    return VGroup(box, label)


def row_positions(widths, gap=0.35):
    total = sum(widths) + gap * (len(widths) - 1)
    x = -total / 2
    centers = []
    for w in widths:
        centers.append(x + w / 2)
        x += w + gap
    return centers


class ReverseWordsVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

    def mark(self, label):
        print(f"MARK {label} {self.renderer.time:.2f}")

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

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        self.mark("title_start")
        badge = txt("LEETCODE 75   •   MEDIUM   •   STRINGS",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("151.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Reverse Words in a String", size=56, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Flip the word order. Keep each word spelled the same.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.2, 2.3).move_to([0, -0.1, 0])
        in_lab = txt("s =", size=28, color=BLUE, weight=BOLD, font=MONO)
        raw = txt('"··the·sky···is·blue·"', size=38, color=BLUE, font=MONO)
        in_row = VGroup(in_lab, raw).arrange(RIGHT, buff=0.3)
        in_row.move_to([0, 0.42, 0])
        arrow = Arrow(UP * 0.22, DOWN * 0.22, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0, -0.18, 0])
        out_lab = txt("return", size=28, color=GREEN, weight=BOLD, font=MONO)
        out = txt('"blue is sky the"', size=38, color=GREEN, font=MONO)
        out_row = VGroup(out_lab, out).arrange(RIGHT, buff=0.3)
        out_row.move_to([0, -0.78, 0])
        note = txt("dots show spaces — notice the messy spacing",
                   size=22, color=MUTED)
        note.move_to([0, 0.88, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Reverse the order of the words in a string.")
        self.wait(1.8)
        self.play(FadeIn(card), run_time=0.5)
        self.play(FadeIn(in_row, shift=UP * 0.15), run_time=0.7)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
        self.play(Create(arrow), run_time=0.45)
        self.play(FadeIn(out_row, shift=DOWN * 0.15), run_time=0.7)
        self.say('"the sky is blue" becomes "blue is sky the".')
        self.wait(2.4)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Words trade places; letters inside a word do not.",
                size=29),
            txt("One space between words — none at either end.",
                size=29),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.6, -2.15, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Extra spaces must disappear. That is the tricky part.")
        self.wait(2.6)
        self.mark("title_end")
        self.clear(badge, title_row, hook, card, in_row, note, arrow,
                   out_row, problem)

    # -- (2)+(3) intuition + main animation -------------------------------
    def main_scene(self):
        self.mark("main_start")
        head = header("THE IDEA", "Split, reverse, join")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        pills = VGroup()
        for i, name in enumerate(["1  Split", "2  Reverse", "3  Join"]):
            p = panel(2.5, 0.62)
            lab = txt(name, size=27, color=MUTED, weight=BOLD)
            lab.move_to(p.get_center())
            pills.add(VGroup(p, lab))
        pills.arrange(RIGHT, buff=0.45).move_to([0, 1.82, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.12) for p in pills],
                              lag_ratio=0.18, run_time=0.9))
        self.say("Three steps: split into words, reverse, then join.")
        self.wait(2.0)

        def light_pill(idx, color):
            new = panel(2.5, 0.62)
            new.set_stroke(color, width=3.5)
            new.set_fill(color, opacity=0.18)
            lab = txt(["1  Split", "2  Reverse", "3  Join"][idx],
                      size=27, color=INK, weight=BOLD)
            g = VGroup(new, lab)
            g.move_to(pills[idx].get_center())
            lab.move_to(new.get_center())
            self.play(FadeTransform(pills[idx], g), run_time=0.45)
            pills[idx] = g

        # Raw string with dotted spaces.
        raw = txt("··the·sky···is·blue·", size=44, color=BLUE, font=MONO)
        raw.move_to([0, 0.78, 0])
        s_lab = txt("s", size=30, color=BLUE, weight=BOLD, font=MONO)
        s_lab.next_to(raw, LEFT, buff=0.4)
        self.play(FadeIn(raw, shift=UP * 0.12), FadeIn(s_lab), run_time=0.6)
        light_pill(0, BLUE)
        self.say("Split on whitespace: every run of spaces is one cut.")
        self.wait(2.0)

        words = ["the", "sky", "is", "blue"]
        starts = [2, 6, 12, 15]  # index of each word in the raw string
        char_w = raw.width / 20
        left_x = raw.get_center()[0] - raw.width / 2
        chips = VGroup(*[word_chip(w, BLUE) for w in words])
        centers = row_positions([c.width for c in chips], gap=0.4)
        # Word labels start exactly over the raw string, then fly to chips.
        flyers = VGroup()
        for w, st in zip(words, starts):
            lab = txt(w, size=36, color=YELLOW, weight=BOLD, font=MONO)
            lab.move_to([left_x + char_w * (st + len(w) / 2), 0.78, 0])
            flyers.add(lab)
        self.play(FadeIn(flyers), run_time=0.5)
        self.say("The words lift out; the spaces are simply discarded.")
        self.play(
            *[f.animate(path_arc=-0.5).move_to([centers[i], -0.52, 0])
              for i, f in enumerate(flyers)],
            raw.animate.set_opacity(0.18),
            s_lab.animate.set_opacity(0.18),
            run_time=1.3,
        )
        for i, c in enumerate(chips):
            c.move_to([centers[i], -0.52, 0])
        self.play(FadeIn(chips), FadeOut(flyers), run_time=0.55)
        words_lab = txt('words = ["the", "sky", "is", "blue"]',
                        size=28, color=BLUE, font=MONO)
        words_lab.move_to([0, -1.42, 0])
        self.play(FadeIn(words_lab, shift=UP * 0.12), run_time=0.55)
        self.wait(2.0)

        light_pill(1, ORANGE)
        self.say("Now reverse the list — whole words swap places.")
        self.wait(1.2)
        order = [3, 2, 1, 0]  # chip i moves to slot order[i]
        arcs = [-1.1, -0.55, 0.55, 1.1]
        self.play(
            *[chips[i].animate(path_arc=arcs[i]).move_to(
                [centers[order[i]], -0.52, 0]) for i in range(4)],
            run_time=1.6,
        )
        rev_lab = txt('reversed: ["blue", "is", "sky", "the"]',
                      size=28, color=ORANGE, font=MONO)
        rev_lab.move_to(words_lab.get_center())
        self.play(FadeTransform(words_lab, rev_lab), run_time=0.5)
        words_lab = rev_lab
        self.wait(2.0)

        light_pill(2, GREEN)
        self.say("Join with exactly one space between neighbours.")
        self.wait(1.0)
        # Re-colour chips green and squeeze together with space dots.
        green_chips = VGroup(*[word_chip(w, GREEN)
                               for w in ["blue", "is", "sky", "the"]])
        tight = row_positions([c.width for c in green_chips], gap=0.62)
        for i, c in enumerate(green_chips):
            c.move_to([tight[i], -0.52, 0])
        dots = VGroup()
        for i in range(3):
            d = txt("·", size=44, color=YELLOW, weight=BOLD, font=MONO)
            d.move_to([(tight[i] + tight[i + 1]) / 2, -0.52, 0])
            dots.add(d)
        # chips currently sit blue, is, sky, the left-to-right
        current = VGroup(chips[3], chips[2], chips[1], chips[0])
        self.play(FadeTransform(current, green_chips),
                  LaggedStart(*[FadeIn(d, scale=0.4) for d in dots],
                              lag_ratio=0.25, run_time=0.9),
                  run_time=1.0)
        self.wait(1.4)
        result = txt('"blue is sky the"', size=42, color=GREEN,
                     weight=BOLD, font=MONO)
        result.move_to([0, -0.52, 0])
        self.play(FadeTransform(VGroup(green_chips, dots), result),
                  run_time=0.9)
        done = txt("Messy spacing in, clean spacing out.",
                   size=30, color=GREEN, weight=BOLD)
        done.move_to([0, -1.9, 0])
        self.play(FadeTransform(words_lab, done), run_time=0.55)
        self.say("No leading space, no trailing space, no doubles.")
        self.wait(2.6)
        self.mark("main_end")
        self.clear(head, pills, raw, s_lab, result, done)

    # -- (4) edge case -----------------------------------------------------
    def edge_scene(self):
        self.mark("edge_start")
        head = header("EDGE CASE", "One word, lots of padding")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        raw = txt("··hello··", size=46, color=BLUE, font=MONO)
        raw.move_to([0, 1.35, 0])
        s_lab = txt('s =', size=30, color=BLUE, weight=BOLD, font=MONO)
        s_lab.next_to(raw, LEFT, buff=0.4)
        self.play(FadeIn(raw, shift=UP * 0.12), FadeIn(s_lab), run_time=0.6)
        self.say('What if there is only one word, buried in spaces?')
        self.wait(2.0)

        chip = word_chip("hello", BLUE)
        chip.move_to([0, 0.05, 0])
        flyer = txt("hello", size=38, color=YELLOW, weight=BOLD, font=MONO)
        flyer.move_to(raw.get_center())
        self.play(FadeIn(flyer), run_time=0.4)
        self.play(flyer.animate(path_arc=-0.45).move_to(chip.get_center()),
                  raw.animate.set_opacity(0.18),
                  s_lab.animate.set_opacity(0.18), run_time=1.0)
        self.play(FadeIn(chip), FadeOut(flyer), run_time=0.5)
        split_lab = txt('split gives ["hello"] — padding gone',
                        size=29, color=BLUE, font=MONO)
        split_lab.move_to([0, -0.85, 0])
        self.play(FadeIn(split_lab, shift=UP * 0.12), run_time=0.55)
        self.say("Split drops the padding; reversing one word changes nothing.")
        self.wait(2.4)

        ring = SurroundingRectangle(chip, color=YELLOW, buff=0.1,
                                    stroke_width=4, corner_radius=0.18)
        self.play(Create(ring), run_time=0.45)
        self.play(chip.animate.shift(UP * 0.35), run_time=0.45)
        self.play(chip.animate.shift(DOWN * 0.35), run_time=0.45)
        self.play(FadeOut(ring), run_time=0.35)
        result = txt('"hello"', size=42, color=GREEN, weight=BOLD, font=MONO)
        result.move_to([0, -1.85, 0])
        self.play(FadeIn(result, shift=UP * 0.15), run_time=0.6)
        self.say('Join adds no spaces around a single word: just "hello".')
        self.wait(2.4)

        extra = txt('"a···good···example"  →  "example good a"',
                    size=28, color=MUTED, font=MONO)
        extra.move_to([0, -2.55, 0])
        self.play(FadeIn(extra, shift=UP * 0.12), run_time=0.55)
        self.wait(2.2)
        self.mark("edge_end")
        self.clear(head, raw, s_lab, chip, split_lab, result, extra)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("code_start")
        head = header("THE SOLUTION", "Split, reverse, join — in Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(10.9, 3.9).move_to([0, -0.15, 0])
        lines_spec = [
            ("def reverseWords(s):", YELLOW, 0),
            ("words = s.split()", BLUE, 1),
            ("words.reverse()", ORANGE, 1),
            ('return " ".join(words)', GREEN, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.45
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=30, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.58, 0])
            line.shift(RIGHT * (-4.05 + indent * 0.55 + line.width / 2))
            lines.add(line)
        divider = Line(LEFT * 4.9, RIGHT * 4.9, color=PANEL_EDGE,
                       stroke_width=2)
        divider.move_to([0, top_y - 3 * 0.58 - 0.52, 0])
        oneliner_lab = txt("one line:", size=24, color=MUTED, weight=BOLD)
        oneliner = txt('return " ".join(reversed(s.split()))',
                       size=29, color=INK, font=MONO)
        oneliner_row = VGroup(oneliner_lab, oneliner).arrange(RIGHT, buff=0.35)
        oneliner_row.move_to([0, divider.get_center()[1] - 0.5, 0])

        self.play(FadeIn(card), run_time=0.5)
        self.say("The code is the animation, line for line.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.25, run_time=1.8))
        self.wait(1.2)

        ring = SurroundingRectangle(lines[1], color=BLUE, buff=0.12,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring), run_time=0.5)
        self.say("split() with no argument cuts on any whitespace run.")
        self.wait(2.6)
        note = txt('"··a···b·".split()  →  ["a", "b"]   (no empty strings)',
                   size=26, color=MUTED, font=MONO)
        note.move_to([0, -2.55, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.55)
        self.wait(2.2)

        ring2 = SurroundingRectangle(VGroup(lines[2], lines[3]),
                                     color=GREEN, buff=0.12,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, ring2), run_time=0.55)
        self.say("Reverse the list, then join with a single space.")
        self.wait(2.6)
        self.play(FadeOut(ring2), FadeIn(divider),
                  FadeIn(oneliner_row, shift=UP * 0.12), run_time=0.7)
        self.say("Or all at once: join the reversed split.")
        self.wait(2.4)
        self.mark("code_end")
        self.clear(head, card, lines, divider, oneliner_row, note)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("wrap_start")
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
                              "scan and copy each character once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "the word list plus the new string", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass over n characters: linear time.")
        self.wait(2.0)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Split and join allocate, so extra space is linear too.")
        self.wait(2.4)

        pattern = VGroup(*[word_chip(w, GREEN, height=0.62)
                           for w in ["blue", "is", "sky", "the"]]
                         ).arrange(RIGHT, buff=0.18)
        recap = txt("Split on whitespace, reverse the words, join with one space.",
                    size=27, color=GREEN, weight=BOLD)
        pattern.move_to([0, -0.95, 0])
        recap.move_to([0, -1.72, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Split, reverse, join — that is the whole trick.")
        self.wait(2.8)

        end = txt("151. Reverse Words in a String — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.45, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.mark("wrap_end")
        self.clear(head, time_card, space_card, pattern, recap, end,
                   run_time=0.9)
        self.wait(0.4)
