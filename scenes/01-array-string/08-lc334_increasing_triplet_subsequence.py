"""
334. Increasing Triplet Subsequence -- LeetCode 75 Manim series, Batch 1.

Render a draft (720p) from the folder containing this file:
    manim -qm 08-lc334_increasing_triplet_subsequence.py IncreasingTripletVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 08-lc334_increasing_triplet_subsequence.py IncreasingTripletVideo

No LaTeX and no voiceover/TTS dependency: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (Windows included). A placeholder-voice version is muxed
separately; see lc334_narration_script.md for the segment manifest.
"""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    PI,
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
BLUE = "#4DA3FF"    # first threshold / input
ORANGE = "#FF9F43"  # second threshold
GREEN = "#3DDC84"   # success / result
YELLOW = "#FFD166"  # accent / highlight

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.78
STEP = 0.94


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.13, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    letter = txt(char, size=int(38 * size / CHIP), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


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


def threshold_card(name, sub, value, color, center):
    """A labelled card holding one threshold value; returns (group, value)."""
    card = panel(3.5, 1.55).move_to(center)
    lab = txt(name, size=27, color=color, weight=BOLD, font=MONO)
    lab.move_to(center + UP * 0.48 + LEFT * 0.95)
    val = txt(value, size=44, weight=BOLD, font=MONO)
    val.move_to(center + RIGHT * 0.75)
    note = txt(sub, size=21, color=MUTED)
    note.move_to(center + DOWN * 0.48 + LEFT * 0.55)
    return VGroup(card, lab, val, note), val


class IncreasingTripletVideo(Scene):
    # -- timing bookkeeping: every play/wait passes an explicit duration,
    #    so caption timestamps print accurately for narration syncing.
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

    # -- helpers ---------------------------------------------------------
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
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def array_row(self, values, y, color=BLUE, size=CHIP, step=STEP):
        chips = VGroup()
        x0 = -(len(values) - 1) * step / 2
        for k, v in enumerate(values):
            c = chip(str(v), color, size)
            c.move_to([x0 + k * step, y, 0])
            chips.add(c)
        return chips

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   ARRAY / STRING",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("334.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Increasing Triplet Subsequence", size=52, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Can three numbers climb, in order, hiding in one list?",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(10.6, 2.15).move_to([0, -0.05, 0])
        nums = VGroup(*[chip(c, BLUE, 0.66) for c in "215046"]).arrange(
            RIGHT, buff=0.12)
        verdict = txt("True", size=38, color=GREEN, weight=BOLD, font=MONO)
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(nums, arrow, verdict).arrange(RIGHT, buff=0.45)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(
            txt("nums = [2, 1, 5, 0, 4, 6]", size=24, color=BLUE, font=MONO),
            txt("return True", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.6)
        labels.move_to(card.get_center() + DOWN * 0.62)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Three values, in order, each bigger than the last.")
        self.wait(2.2)
        self.play(FadeIn(card), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in nums],
                        lag_ratio=0.15, run_time=0.9),
            FadeIn(arrow), FadeIn(verdict), run_time=0.9,
        )
        self.play(FadeIn(labels, shift=UP * 0.1), run_time=0.5)
        self.say("nums = [2, 1, 5, 0, 4, 6]  →  True. Can you spot the triplet?")
        self.wait(3.4)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Find indices i < j < k with nums[i] < nums[j] < nums[k].",
                size=29),
            txt("A subsequence: order matters, neighbours are not required.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Order matters — but the three need not be neighbours.")
        self.wait(3.6)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- (2) intuition + (3) main animation ------------------------------
    def intuition_and_main(self):
        head = header("THE IDEA", "Two thresholds are enough")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        values = [2, 1, 5, 0, 4, 6]
        chips = self.array_row(values, 1.5)
        lab = txt("nums", size=30, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.45)
        self.play(FadeIn(lab, shift=RIGHT * 0.2),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.12, run_time=0.9),
                  run_time=0.9)
        self.say("Track two thresholds while scanning once, left to right.")
        self.wait(1.6)

        first_card, first_val = threshold_card(
            "first", "smallest seen", "∞", BLUE, [-2.6, -0.55, 0])
        second_card, second_val = threshold_card(
            "second", "smallest middle", "∞", ORANGE, [2.6, -0.55, 0])
        self.play(FadeIn(first_card, shift=UP * 0.2), run_time=0.7)
        self.wait(0.9)
        self.play(FadeIn(second_card, shift=UP * 0.2), run_time=0.7)
        self.say("first = smallest seen.  second = smallest possible middle.")
        self.wait(3.2)

        status = txt("Anything bigger than second completes a triplet.",
                     size=28, color=YELLOW, weight=BOLD)
        status.move_to([0, -2.15, 0])
        self.play(FadeIn(status, shift=UP * 0.15), run_time=0.6)
        self.wait(2.8)

        ptr = pointer("x", YELLOW)
        ptr.next_to(chips[0], DOWN, buff=0.14)
        self.play(FadeIn(ptr, shift=UP * 0.15), run_time=0.5)

        def set_status(text, color=INK):
            nonlocal status
            new = txt(text, size=28, color=color, weight=BOLD, font=MONO)
            new.move_to([0, -2.15, 0])
            self.play(FadeTransform(status, new), run_time=0.4)
            status = new

        def update(idx, card_group, old_val, new_text, color, msg):
            """Ring the scanned chip, fly a copy into the threshold card."""
            ring = SurroundingRectangle(
                chips[idx], color=YELLOW, buff=0.07, stroke_width=5,
                corner_radius=0.16)
            self.play(Create(ring), run_time=0.35)
            set_status(msg)
            flying = chip(str(values[idx]), color, 0.6)
            flying.move_to(chips[idx].get_center())
            self.add(flying)
            new_val = txt(new_text, size=44, weight=BOLD, font=MONO)
            new_val.move_to(old_val.get_center())
            self.play(
                flying.animate.move_to(old_val.get_center()),
                FadeOut(ring), run_time=0.8, path_arc=-0.4,
            )
            self.play(FadeOut(flying, scale=0.6),
                      FadeTransform(old_val, new_val), run_time=0.45)
            self.play(chips[idx].animate.set_opacity(0.45), run_time=0.3)
            card_group.add(new_val)
            return new_val

        def advance(idx):
            if idx + 1 < len(chips):
                self.play(ptr.animate.next_to(chips[idx + 1], DOWN, buff=0.14),
                          run_time=0.45)

        # 2 -> first, 1 -> first, 5 -> second
        self.say("x = 2 sets first.  x = 1 is smaller, so first drops.")
        first_val = update(0, first_card, first_val, "2", BLUE,
                           "2 ≤ first  →  first = 2")
        self.wait(0.7)
        advance(0)
        first_val = update(1, first_card, first_val, "1", BLUE,
                           "1 ≤ first  →  first = 1")
        self.wait(0.7)
        advance(1)
        self.say("x = 5 beats first, so it becomes the middle: second = 5.")
        second_val = update(2, second_card, second_val, "5", ORANGE,
                            "first < 5 ≤ second  →  second = 5")
        self.wait(1.2)
        advance(2)

        # 0 -> first (confusion beat), 4 -> second
        self.say("x = 0 drops first — but 0 came after 5: thresholds need "
                 "not form a real pair.")
        first_val = update(3, first_card, first_val, "0", BLUE,
                           "0 ≤ first  →  first = 0")
        self.wait(2.4)
        advance(3)
        self.say("x = 4 is a better middle than 5, so second drops to 4.")
        second_val = update(4, second_card, second_val, "4", ORANGE,
                            "first < 4 ≤ second  →  second = 4")
        self.wait(1.4)
        advance(4)

        # 6 > second -> triplet
        self.say("x = 6 beats second = 4. Triplet found!")
        ring = SurroundingRectangle(
            chips[5], color=GREEN, buff=0.07, stroke_width=5,
            corner_radius=0.16)
        self.play(Create(ring), run_time=0.35)
        set_status("6 > second  →  return True", color=GREEN)
        self.wait(1.0)
        self.play(FadeOut(ptr), run_time=0.4)

        # highlight a valid triplet 0, 4, 6 in the array
        rings = VGroup()
        tags = VGroup()
        for idx, tag in [(3, "i"), (4, "j"), (5, "k")]:
            r = SurroundingRectangle(
                chips[idx], color=GREEN, buff=0.07, stroke_width=5,
                corner_radius=0.16)
            t = txt(tag, size=26, color=GREEN, weight=BOLD, font=MONO)
            t.next_to(chips[idx], UP, buff=0.16)
            rings.add(r)
            tags.add(t)
        self.play(
            *[chips[i].animate.set_opacity(1) for i in (3, 4, 5)],
            FadeOut(ring), run_time=0.4,
        )
        self.play(
            LaggedStart(*[Create(r) for r in rings],
                        lag_ratio=0.25, run_time=0.9),
            LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in tags],
                        lag_ratio=0.25, run_time=0.9),
            run_time=0.9,
        )
        self.say("One valid triplet: 0 < 4 < 6, at indices 3, 4, 5.")
        self.wait(3.4)
        self.clear(head, lab, chips, first_card, second_card, status,
                   rings, tags)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        head = header("EDGE CASES", "Falling, or flat, means False")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        values = [5, 4, 3, 2, 1]
        chips = self.array_row(values, 1.5, color=ORANGE)
        lab = txt("nums", size=30, color=ORANGE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.45)
        self.play(FadeIn(lab, shift=RIGHT * 0.2),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.12, run_time=0.8),
                  run_time=0.8)
        self.say("Strictly decreasing: every x just lowers first.")
        self.wait(1.4)

        first_card, first_val = threshold_card(
            "first", "smallest seen", "∞", BLUE, [-2.6, -0.55, 0])
        second_card, second_val = threshold_card(
            "second", "smallest middle", "∞", ORANGE, [2.6, -0.55, 0])
        self.play(FadeIn(first_card, shift=UP * 0.2),
                  FadeIn(second_card, shift=UP * 0.2), run_time=0.6)

        ptr = pointer("x", YELLOW)
        ptr.next_to(chips[0], DOWN, buff=0.14)
        self.play(FadeIn(ptr, shift=UP * 0.15), run_time=0.4)
        for idx, v in enumerate(values):
            ring = SurroundingRectangle(
                chips[idx], color=YELLOW, buff=0.07, stroke_width=5,
                corner_radius=0.16)
            new_val = txt(str(v), size=44, weight=BOLD, font=MONO)
            new_val.move_to(first_val.get_center())
            self.play(Create(ring), run_time=0.25)
            self.play(FadeTransform(first_val, new_val), FadeOut(ring),
                      chips[idx].animate.set_opacity(0.45), run_time=0.45)
            first_card.add(new_val)
            first_val = new_val
            if idx + 1 < len(chips):
                self.play(ptr.animate.next_to(chips[idx + 1], DOWN, buff=0.14),
                          run_time=0.35)

        verdict = txt("second is still ∞  →  return False",
                      size=30, color=ORANGE, weight=BOLD, font=MONO)
        verdict.move_to([0, -2.0, 0])
        self.play(FadeIn(verdict, shift=UP * 0.15), FadeOut(ptr), run_time=0.6)
        self.say("second never gets set, so the answer is False.")
        self.wait(2.6)

        equal = VGroup(
            *[chip("2", MUTED, 0.6) for _ in range(3)]
        ).arrange(RIGHT, buff=0.12)
        equal_note = txt("equal values do not count — strictly increasing",
                         size=27, color=YELLOW, weight=BOLD)
        equal_row = VGroup(equal, equal_note).arrange(RIGHT, buff=0.5)
        equal_row.move_to([0, -2.62, 0])
        self.play(FadeIn(equal_row, shift=UP * 0.15), run_time=0.6)
        self.say("[2, 2, 2] is False too: the climb must be strict.")
        self.wait(3.0)
        self.clear(head, lab, chips, first_card, second_card, verdict,
                   equal_row)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Six lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(12.3, 3.9).move_to([0, 0.0, 0])
        lines_spec = [
            ("def increasingTriplet(nums):", YELLOW, 0),
            ('first = second = float("inf")', INK, 1),
            ("for x in nums:", INK, 1),
            ("if x <= first:", BLUE, 2),
            ("first = x", BLUE, 3),
            ("elif x <= second:", ORANGE, 2),
            ("second = x", ORANGE, 3),
            ("else:", GREEN, 2),
            ("return True", GREEN, 3),
            ("return False", INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.58
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.36, 0])
            line.shift(RIGHT * (-4.7 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Both thresholds start at infinity; one loop does it all.")
        self.play(
            LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                        lag_ratio=0.18, run_time=2.0),
            run_time=2.0,
        )
        self.wait(1.6)

        branch_ring = SurroundingRectangle(
            VGroup(lines[3], lines[6]), color=YELLOW, buff=0.12,
            stroke_width=3.5, corner_radius=0.1)
        self.play(Create(branch_ring), run_time=0.55)
        self.say("Each x lowers first, lowers second — or finishes.")
        self.wait(3.0)

        win_ring = SurroundingRectangle(
            VGroup(lines[7], lines[8]), color=GREEN, buff=0.12,
            stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(branch_ring, win_ring), run_time=0.55)
        self.say("Bigger than both thresholds? Return True at once.")
        self.wait(3.0)
        self.play(FadeOut(win_ring), run_time=0.4)
        self.say("The <= signs keep it strict: equals never advance.")
        self.wait(3.2)
        self.clear(head, card, lines)

    # -- (6) complexity + recap ------------------------------------------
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
                              "one pass over the list", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "just two threshold variables", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass, two variables: O(n) time, O(1) space.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)

        pattern = VGroup(
            *[chip(c, GREEN, 0.62) for c in "046"]
        ).arrange(RIGHT, buff=0.11)
        recap = txt("Keep the two smallest thresholds; anything bigger "
                    "completes a triplet.",
                    size=27, color=GREEN, weight=BOLD)
        if recap.width > 8.6:
            recap.scale_to_fit_width(8.6)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                        lag_ratio=0.12, run_time=0.8),
            FadeIn(recap, shift=LEFT * 0.15), run_time=0.8,
        )
        self.say("Keep the two smallest thresholds; anything bigger "
                 "completes a triplet.")
        self.wait(3.6)

        end = txt("334. Increasing Triplet Subsequence — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, pattern, recap, end,
                   run_time=0.9)
        self.wait(0.4)
