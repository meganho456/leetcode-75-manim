"""
345. Reverse Vowels of a String -- LeetCode 75, Batch 1 (Array / String).

Render a draft (720p) from the folder containing this file:
    manim -qm 05-lc345_reverse_vowels_of_a_string.py ReverseVowelsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 05-lc345_reverse_vowels_of_a_string.py ReverseVowelsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the placeholder narration segments listed in
lc345_narration_script.md onto this render.
"""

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
SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
VOWELS = set("aeiouAEIOU")
CHIP = 0.82
STEP = 0.98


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


def chip(char, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    letter = txt(char, size=38, weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


def make_word(word, y=0.55):
    """Chips coloured by vowel/consonant, plus fixed slot positions."""
    x0 = -(len(word) - 1) * STEP / 2
    positions = [[x0 + k * STEP, y, 0] for k in range(len(word))]
    chips = []
    for k, c in enumerate(word):
        ch = chip(c, ORANGE if c in VOWELS else BLUE)
        ch.move_to(positions[k])
        chips.append(ch)
    idx = VGroup()
    for k in range(len(word)):
        t = txt(str(k), size=20, color=MUTED, font=MONO)
        t.move_to([positions[k][0], y - 0.72, 0])
        idx.add(t)
    return chips, positions, idx


def pointer(label, color):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


def ring(obj, color):
    return SurroundingRectangle(obj, color=color, buff=0.07, stroke_width=5,
                                corner_radius=0.16)


class ReverseVowelsVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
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

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   ARRAY / STRING",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("345.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Reverse Vowels of a String", size=52, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Only the vowels trade places. Consonants stay put.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.1, 0])
        src = VGroup(*[chip(c, ORANGE if c in VOWELS else BLUE, 0.52)
                       for c in "education"]).arrange(RIGHT, buff=0.07)
        src.move_to([-3.0, 0.18, 0])
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0, 0.18, 0])
        dst = VGroup(*[chip(c, GREEN if c in VOWELS else BLUE, 0.52)
                       for c in "odicatuen"]).arrange(RIGHT, buff=0.07)
        dst.move_to([3.0, 0.18, 0])
        labels = VGroup(
            txt('s = "education"', size=24, color=ORANGE, font=MONO),
            txt('return "odicatuen"', size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=2.6)
        labels.move_to([0.3, -0.72, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Reverse only the vowels of a string; leave the rest alone.")
        self.wait(2.2)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in src],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(arrow),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in dst],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(labels))
        self.say('"education" becomes "odicatuen" — same consonants, same spots.')
        self.wait(2.8)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Vowels are a, e, i, o, u — upper or lower case.", size=29),
            txt("Reverse their order; every other letter stays fixed.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.35, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("That is the whole problem. Two pointers will do it.")
        self.wait(2.8)
        self.clear(badge, title_row, hook, card, src, arrow, dst, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Two pointers, swapping vowels")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        chips, pos, idx = make_word("education", y=0.75)
        legend = VGroup(
            txt("■ vowel", size=25, color=ORANGE, weight=BOLD),
            txt("■ consonant", size=25, color=BLUE, weight=BOLD),
        ).arrange(RIGHT, buff=0.7)
        legend.move_to([0, 1.95, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.08, run_time=0.9),
                  FadeIn(idx), FadeIn(legend))
        self.say("Orange letters are vowels. Blue consonants will never move.")
        self.wait(2.6)

        left = pointer("left", GREEN)
        left.next_to(chips[0], DOWN, buff=0.55)
        right = pointer("right", YELLOW)
        right.next_to(chips[8], DOWN, buff=0.55)
        self.play(FadeIn(left, shift=UP * 0.15),
                  FadeIn(right, shift=UP * 0.15), run_time=0.6)
        self.say("Start one pointer at each end and walk them inward.")
        self.wait(2.4)

        result = txt('s = "education"', size=31, color=GREEN, weight=BOLD,
                     font=MONO)
        result.move_to([0, -1.95, 0])
        self.play(FadeIn(result), run_time=0.45)

        def set_result(text):
            nonlocal result
            new = txt(f's = "{text}"', size=31, color=GREEN, weight=BOLD,
                      font=MONO)
            new.move_to(result.get_center())
            self.play(FadeTransform(result, new), run_time=0.4)
            result = new

        def move_ptr(ptr, i):
            self.play(ptr.animate.next_to(chips[i], DOWN, buff=0.55),
                      run_time=0.45)

        def skip(ptr, i, caption):
            move_ptr(ptr, i)
            r = ring(chips[i], BLUE)
            self.say(caption)
            self.play(Create(r), run_time=0.35)
            self.play(chips[i].animate.set_opacity(0.35), FadeOut(r),
                      run_time=0.45)
            self.wait(0.9)

        def swap(i, j, caption, after):
            ri, rj = ring(chips[i], GREEN), ring(chips[j], GREEN)
            self.say(caption)
            self.play(Create(ri), Create(rj), run_time=0.4)
            self.wait(0.8)
            ci, cj = chips[i], chips[j]
            self.play(ci.animate.move_to(pos[j]), cj.animate.move_to(pos[i]),
                      FadeOut(ri), FadeOut(rj), run_time=1.15, path_arc=0.5)
            chips[i], chips[j] = cj, ci
            set_result(after)
            self.wait(1.4)

        # left=0 'e' vowel; right skips 'n', lands on 'o' -> swap
        r0 = ring(chips[0], GREEN)
        self.say("left finds 'e' immediately. Now hunt from the right.")
        self.play(Create(r0), run_time=0.4)
        self.wait(1.6)
        self.play(FadeOut(r0), run_time=0.3)
        skip(right, 8, "right sees 'n', a consonant — skip it and step left.")
        move_ptr(right, 7)
        swap(0, 7, "right finds 'o'. Swap the pair: 'e' and 'o' trade places.",
             "oducatien")
        # left skips 'd', lands 'u'; right already at 'i' after stepping in
        self.play(left.animate.next_to(chips[1], DOWN, buff=0.55),
                  right.animate.next_to(chips[6], DOWN, buff=0.55),
                  run_time=0.5)
        self.say("Both pointers step inward, past the letters we just placed.")
        self.wait(1.8)
        skip(left, 1, "'d' is a consonant — left keeps walking.")
        move_ptr(left, 2)
        swap(2, 6, "left has 'u', right has 'i'. Swap them too.", "odicatuen")
        # meet in the middle: 'a' stays
        self.play(left.animate.next_to(chips[3], DOWN, buff=0.55),
                  right.animate.next_to(chips[5], DOWN, buff=0.55),
                  run_time=0.5)
        self.say("Inward again. 'c' and 't' are consonants, so both skip.")
        self.play(chips[3].animate.set_opacity(0.35),
                  chips[5].animate.set_opacity(0.35), run_time=0.5)
        self.wait(1.4)
        self.play(left.animate.next_to(chips[4], DOWN, buff=0.55),
                  right.animate.next_to(chips[4], DOWN, buff=0.55),
                  run_time=0.55)
        mid = ring(chips[4], YELLOW)
        self.say("The pointers meet on the middle vowel 'a' — it stays put.")
        self.play(Create(mid), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(mid), FadeOut(left), FadeOut(right), run_time=0.45)
        self.say('Done: "education" is now "odicatuen".')
        self.wait(2.6)
        self.clear(head, VGroup(*chips), idx, legend, result)

    # -- (4) edge case: no vowels ------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASE", "What if there are no vowels?")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        chips, pos, idx = make_word("rhythm", y=0.75)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(idx))
        self.say('Try "rhythm": not a single vowel in the whole word.')
        self.wait(2.4)
        left = pointer("left", GREEN)
        left.next_to(chips[0], DOWN, buff=0.55)
        right = pointer("right", YELLOW)
        right.next_to(chips[5], DOWN, buff=0.55)
        self.play(FadeIn(left, shift=UP * 0.15),
                  FadeIn(right, shift=UP * 0.15), run_time=0.55)
        self.say("Both pointers just keep skipping consonants toward the middle.")
        self.wait(1.6)
        for i, j in [(1, 4), (2, 3)]:
            self.play(left.animate.next_to(chips[i], DOWN, buff=0.55),
                      right.animate.next_to(chips[j], DOWN, buff=0.55),
                      chips[i - 1].animate.set_opacity(0.35),
                      chips[j + 1].animate.set_opacity(0.35), run_time=0.65)
            self.wait(0.7)
        self.play(chips[2].animate.set_opacity(0.35),
                  chips[3].animate.set_opacity(0.35),
                  FadeOut(left), FadeOut(right), run_time=0.55)
        done = txt('"rhythm"  →  "rhythm"  (unchanged)', size=34, color=GREEN,
                   weight=BOLD, font=MONO)
        done.move_to([0, -1.6, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.55)
        self.say("No vowels, no swaps — the string comes back unchanged.")
        self.wait(2.4)
        note = txt("Uppercase vowels count too: A E I O U are in the set.",
                   size=28, color=YELLOW, weight=BOLD)
        note.move_to([0, -2.35, 0])
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.55)
        self.say("And remember, uppercase vowels count exactly the same.")
        self.wait(2.6)
        self.clear(head, VGroup(*chips), idx, done, note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Two pointers in Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 4.15).move_to([0, -0.15, 0])
        lines_spec = [
            ("def reverseVowels(s):", YELLOW, 0),
            ("chars = list(s)", INK, 1),
            ('vowels = set("aeiouAEIOU")', ORANGE, 1),
            ("left, right = 0, len(chars) - 1", INK, 1),
            ("while left < right:", INK, 1),
            ("while left < right and chars[left] not in vowels:", BLUE, 2),
            ("left += 1", BLUE, 3),
            ("while left < right and chars[right] not in vowels:", BLUE, 2),
            ("right -= 1", BLUE, 3),
            ("chars[left], chars[right] = chars[right], chars[left]",
             GREEN, 2),
            ("left += 1;  right -= 1", INK, 2),
            ('return "".join(chars)', INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.80
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=21, color=color, font=MONO)
            if line.width > 11.2:
                line.scale_to_fit_width(11.2)
            line.move_to([0, top_y - k * 0.35, 0])
            line.shift(RIGHT * (-5.75 + indent * 0.42 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Strings are immutable, so first turn s into a list of chars.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.6)

        vset = SurroundingRectangle(lines[2], color=ORANGE, buff=0.1,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(Create(vset), run_time=0.55)
        self.say("The vowel set holds both cases, so membership is one check.")
        self.wait(2.8)
        skips = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7],
                                            lines[8]),
                                     color=BLUE, buff=0.1, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(FadeTransform(vset, skips), run_time=0.55)
        self.say("The inner loops skip consonants from each side.")
        self.wait(2.8)
        swap = SurroundingRectangle(lines[9], color=GREEN, buff=0.1,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(skips, swap), run_time=0.55)
        self.say("One tuple swap trades the vowels, then both pointers step in.")
        self.wait(2.8)
        self.play(FadeOut(swap), run_time=0.4)
        self.say("Join the list back into a string, and we are done.")
        self.wait(2.4)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=46, weight=BOLD),
                           txt(note, size=23, color=MUTED)).arrange(DOWN,
                                                                    buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n)",
                              "each pointer only moves inward", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "the mutable list of characters", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time, and linear space for the list we swap in.")
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(2.2)

        word = VGroup(*[chip(c, GREEN if c in VOWELS else BLUE, 0.5)
                        for c in "odicatuen"]).arrange(RIGHT, buff=0.09)
        word.move_to([-3.3, -1.35, 0])
        recap = txt("Swap vowels from the outside in;\nconsonants never move.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.1, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in word],
                              lag_ratio=0.08, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Swap vowels from the outside in; consonants never move.")
        self.wait(3.0)
        end = txt("345. Reverse Vowels of a String — solved.", size=30,
                  color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        self.clear(head, time_card, space_card, word, recap, end, run_time=0.9)
        self.wait(0.4)
