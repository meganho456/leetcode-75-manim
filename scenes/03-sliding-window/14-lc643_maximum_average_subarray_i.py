"""
643. Maximum Average Subarray I -- LeetCode 75 Manim series, Batch 2.

Render a draft (720p) from the folder containing this file:
    manim -qm 14-lc643_maximum_average_subarray_i.py MaximumAverageSubarrayVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 14-lc643_maximum_average_subarray_i.py MaximumAverageSubarrayVideo

No LaTeX and no voiceover/TTS dependency: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (Windows included). A generic synthetic narration version
(Kokoro af_heart) is muxed separately; see lc643_narration_script.md for the segment manifest.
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


class MaximumAverageSubarrayVideo(Scene):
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

    def array_row(self, values, y, color=BLUE, size=0.85, step=1.05):
        chips = VGroup()
        x0 = -(len(values) - 1) * step / 2
        for k, v in enumerate(values):
            c = chip(str(v), color, size)
            c.move_to([x0 + k * step, y, 0]); chips.add(c)
        return chips

    def stat_card(self, title, value, color, center):
        card = panel(4.6, 1.7).move_to(center)
        lab = txt(title, size=25, color=color, weight=BOLD, font=MONO)
        lab.move_to(center + UP * 0.45)
        val = txt(value, size=40, weight=BOLD, font=MONO)
        if val.width > 4.2:
            val.scale_to_fit_width(4.2)
        val.move_to(center + DOWN * 0.35)
        return VGroup(card, lab, val), val

    # (1) title
    def title_scene(self):
        badge = txt("LEETCODE 75   •   EASY   •   SLIDING WINDOW",
                    size=23, color=YELLOW, weight=BOLD).move_to([0, 2.95, 0])
        num = txt("643.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Maximum Average Subarray I", size=52, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Which block of k neighbours has the highest average?",
                   size=31, color=MUTED).move_to([0, 1.38, 0])
        card = panel(11.2, 2.15).move_to([0, -0.05, 0])
        nums = VGroup(*[chip(c, BLUE, 0.66)
                        for c in ["6", "12", "3", "9", "15", "0"]]
                      ).arrange(RIGHT, buff=0.12)
        verdict = txt("9.0", size=38, color=GREEN, weight=BOLD, font=MONO)
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(nums, arrow, verdict).arrange(RIGHT, buff=0.45)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(
            txt("nums = [6, 12, 3, 9, 15, 0],  k = 3", size=24,
                color=BLUE, font=MONO),
            txt("return 9.0", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.4)
        labels.move_to(card.get_center() + DOWN * 0.62)
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Find the contiguous block of length k with the best average.")
        self.wait(2.4)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in nums],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(arrow), FadeIn(verdict), run_time=0.9)
        self.play(FadeIn(labels, shift=UP * 0.1), run_time=0.5)
        self.say("k = 3 here, and the best average is 9.0. Which block?")
        self.wait(3.4)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Pick exactly k neighbouring numbers — a subarray.", size=29),
            txt("Return the largest average. Values may be negative.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Exactly k neighbours, and values may be negative.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # (2)+(3) sliding window
    def intuition_and_main(self):
        head = header("THE IDEA", "Slide a window, update its sum")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        values = [6, 12, 3, 9, 15, 0]
        chips = self.array_row(values, 1.55)
        lab = txt("nums", size=30, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.4)
        ktag = txt("k = 3", size=32, color=YELLOW, weight=BOLD, font=MONO)
        ktag.next_to(chips, RIGHT, buff=0.45)
        self.play(FadeIn(lab), FadeIn(ktag),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.1, run_time=0.9), run_time=0.9)
        self.say("Every window has the same length, so compare sums, not averages.")
        self.wait(2.8)

        def bracket(start):
            return SurroundingRectangle(
                VGroup(chips[start], chips[start + 2]), color=YELLOW,
                buff=0.14, stroke_width=5, corner_radius=0.18)

        win = bracket(0)
        self.play(Create(win), run_time=0.6)
        sum_card, sum_val = self.stat_card(
            "window sum", "6 + 12 + 3 = 21", BLUE, [-2.85, -0.75, 0])
        best_card, best_val = self.stat_card(
            "best sum  (avg)", "21  (7.0)", GREEN, [2.85, -0.75, 0])
        self.play(FadeIn(sum_card, shift=UP * 0.2),
                  FadeIn(best_card, shift=UP * 0.2), run_time=0.7)
        self.say("First window: 6 + 12 + 3 = 21, average 7. Best so far.")
        self.wait(3.0)
        status = txt("slide:  subtract leaving, add entering",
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
            new = txt(text, size=40, weight=BOLD, font=MONO)
            new.move_to(old.get_center())
            self.play(FadeTransform(old, new), run_time=0.45)
            card_group.add(new); return new

        slides = [
            # start, leaving idx, entering idx, equation, sum, best, caption, is_best
            (1, 0, 3, "21 − 6 + 9 = 24", "24", "24  (8.0)",
             "Slide: 6 leaves, 9 enters. Sum 24 — a new best.", True),
            (2, 1, 4, "24 − 12 + 15 = 27", "27", "27  (9.0)",
             "Slide again: 12 leaves, 15 enters. Sum 27, average 9!", True),
            (3, 2, 5, "27 − 3 + 0 = 24", "24", "27  (9.0)",
             "Last slide: 3 leaves, 0 enters. Sum 24 — best stays 27.", False),
        ]
        for start, leave, enter, eq, s, b, cap, is_best in slides:
            self.say(cap)
            self.play(chips[leave].animate.set_color(ORANGE),
                      chips[enter].animate.set_color(GREEN), run_time=0.45)
            set_status(f"sum = {eq}", GREEN if is_best else ORANGE)
            self.play(win.animate.move_to(bracket(start).get_center()),
                      run_time=0.85)
            sum_val = set_val(sum_card, sum_val, s)
            if is_best:
                best_val = set_val(best_card, best_val, b)
            self.play(chips[leave].animate.set_opacity(0.4),
                      chips[enter].animate.set_color(BLUE), run_time=0.4)
            self.wait(1.7)

        self.say("Best sum 27 over k = 3 gives the answer: 9.0.")
        self.wait(3.0)
        self.clear(head, lab, ktag, chips, win, sum_card, best_card, status)

    # (4) edge: negatives (+ k = n note)
    def edge_scene(self):
        head = header("EDGE CASES", "All negative? And k = n")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        values = [-8, -2, -5, -1]
        chips = self.array_row(values, 1.55, color=ORANGE, step=1.15)
        lab = txt("nums", size=30, color=ORANGE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.4)
        ktag = txt("k = 2", size=32, color=YELLOW, weight=BOLD, font=MONO)
        ktag.next_to(chips, RIGHT, buff=0.45)
        self.play(FadeIn(lab), FadeIn(ktag),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.12, run_time=0.8), run_time=0.8)
        self.say("All negative: the best average is still negative.")
        self.wait(2.2)

        def bracket(start):
            return SurroundingRectangle(
                VGroup(chips[start], chips[start + 1]), color=YELLOW,
                buff=0.14, stroke_width=5, corner_radius=0.18)

        win = bracket(0)
        self.play(Create(win), run_time=0.5)
        best_card, best_val = self.stat_card(
            "best sum  (avg)", "−10  (−5.0)", GREEN, [0, -0.55, 0])
        self.play(FadeIn(best_card, shift=UP * 0.2), run_time=0.6)
        self.say("Start best from the first window — never from zero.")
        self.wait(2.6)
        for start, text in [(1, "−7  (−3.5)"), (2, "−6  (−3.0)")]:
            self.play(win.animate.move_to(bracket(start).get_center()),
                      run_time=0.8)
            new = txt(text, size=40, weight=BOLD, font=MONO)
            new.move_to(best_val.get_center())
            self.play(FadeTransform(best_val, new), run_time=0.45)
            best_card.add(new); best_val = new
            self.wait(1.1)
        verdict = txt("answer = −6 / 2 = −3.0", size=30, color=GREEN,
                      weight=BOLD, font=MONO).move_to([0, -1.95, 0])
        self.play(FadeIn(verdict, shift=UP * 0.15), run_time=0.5)
        self.say("Least-bad window wins: average minus three.")
        self.wait(2.6)
        kn = txt("k = n?  One window only — the loop simply never slides.",
                 size=28, color=YELLOW, weight=BOLD).move_to([0, -2.62, 0])
        self.play(FadeIn(kn, shift=UP * 0.15), run_time=0.5)
        self.say("And if k equals n, there is just one window to check.")
        self.wait(3.2)
        self.clear(head, lab, ktag, chips, win, best_card, verdict, kn)

    # (5) code
    def code_scene(self):
        head = header("THE SOLUTION", "Six lines of Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 3.55).move_to([0, 0.05, 0])
        lines_spec = [
            ("def findMaxAverage(nums, k):", YELLOW, 0),
            ("window = sum(nums[:k])", BLUE, 1),
            ("best = window", GREEN, 1),
            ("for i in range(k, len(nums)):", INK, 1),
            ("window += nums[i] - nums[i - k]", ORANGE, 2),
            ("best = max(best, window)", GREEN, 2),
            ("return best / k", INK, 1),
        ]
        lines = VGroup(); top_y = card.get_center()[1] + 1.32
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=26, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.44, 0])
            line.shift(RIGHT * (-4.9 + indent * 0.55 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Sum the first window, then slide it one step at a time.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.2, run_time=2.0), run_time=2.0)
        self.wait(1.8)
        ring1 = SurroundingRectangle(lines[4], color=ORANGE, buff=0.12,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring1), run_time=0.55)
        self.say("One line does the slide: add entering, subtract leaving.")
        self.wait(3.0)
        ring2 = SurroundingRectangle(VGroup(lines[5], lines[6]), color=GREEN,
                                     buff=0.12, stroke_width=3.5,
                                     corner_radius=0.1)
        self.play(FadeTransform(ring1, ring2), run_time=0.55)
        self.say("Track the best sum; divide by k only at the very end.")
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

        time_card = cost_card("TIME", "O(n)", "each element enters and leaves once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)", "just the sum and the best", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass, two variables: O(n) time, O(1) space.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        pattern = VGroup(*[chip(c, GREEN, 0.62)
                           for c in ["3", "9", "15"]]).arrange(RIGHT, buff=0.11)
        recap = txt("Slide the window; update the sum, never recount it.",
                    size=27, color=GREEN, weight=BOLD)
        if recap.width > 8.6:
            recap.scale_to_fit_width(8.6)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15), run_time=0.8)
        self.say("Slide the window; update the sum, never recount it.")
        self.wait(3.6)
        end = txt("643. Maximum Average Subarray I — solved.",
                  size=30, color=MUTED).move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)
