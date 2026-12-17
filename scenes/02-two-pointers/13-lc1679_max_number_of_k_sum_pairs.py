"""
1679. Max Number of K-Sum Pairs -- LeetCode 75 Manim series, Batch 2.

Render a draft (720p) from the folder containing this file:
    manim -qm 13-lc1679_max_number_of_k_sum_pairs.py MaxKSumPairsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 13-lc1679_max_number_of_k_sum_pairs.py MaxKSumPairsVideo

No LaTeX and no voiceover/TTS dependency: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (Windows included). A generic synthetic narration version
(Kokoro af_heart) is muxed separately; see lc1679_narration_script.md for the segment manifest.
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


class MaxKSumPairsVideo(Scene):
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

    def array_row(self, values, y, color=BLUE, size=CHIP, step=STEP):
        chips = VGroup()
        x0 = -(len(values) - 1) * step / 2
        for k, v in enumerate(values):
            c = chip(str(v), color, size)
            c.move_to([x0 + k * step, y, 0]); chips.add(c)
        return chips

    # (1) title
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   TWO POINTERS",
                    size=23, color=YELLOW, weight=BOLD).move_to([0, 2.95, 0])
        num = txt("1679.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Max Number of K-Sum Pairs", size=52, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("How many pairs can you remove that each add up to k?",
                   size=31, color=MUTED).move_to([0, 1.38, 0])
        card = panel(10.6, 2.15).move_to([0, -0.05, 0])
        nums = VGroup(*[chip(c, BLUE, 0.66) for c in "1234"]).arrange(RIGHT, buff=0.12)
        verdict = txt("2 pairs", size=38, color=GREEN, weight=BOLD, font=MONO)
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0, stroke_width=6)
        example = VGroup(nums, arrow, verdict).arrange(RIGHT, buff=0.45)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(txt("nums = [1, 2, 3, 4],  k = 5", size=24, color=BLUE, font=MONO),
                        txt("return 2", size=24, color=GREEN, font=MONO)
                        ).arrange(RIGHT, buff=1.6)
        labels.move_to(card.get_center() + DOWN * 0.62)
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Pair up numbers that sum to k — as many pairs as possible.")
        self.wait(2.4)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in nums],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(arrow), FadeIn(verdict), run_time=0.9)
        self.play(FadeIn(labels, shift=UP * 0.1), run_time=0.5)
        self.say("nums = [1, 2, 3, 4], k = 5  →  2 pairs. Which ones?")
        self.wait(3.4)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Repeatedly pick two numbers summing to k and remove them.",
                size=29),
            txt("Each number is used at most once. Maximise the pair count.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Each number is used once. Maximise the number of pairs.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # (2)+(3) intuition + main: complement hashmap
    def intuition_and_main(self):
        head = header("THE IDEA", "Remember who is still waiting")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        values = [1, 2, 3, 4]
        chips = self.array_row(values, 1.55)
        lab = txt("nums", size=30, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.45)
        ktag = txt("k = 5", size=32, color=YELLOW, weight=BOLD, font=MONO)
        ktag.next_to(chips, RIGHT, buff=0.55)
        self.play(FadeIn(lab), FadeIn(ktag),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.12, run_time=0.9), run_time=0.9)
        self.say("For x, the only partner that works is k − x, its complement.")
        self.wait(2.6)

        wait_card = panel(5.6, 2.1).move_to([-3.05, -0.75, 0])
        wait_title = txt("waiting  (hashmap counts)", size=24, color=ORANGE,
                         weight=BOLD, font=MONO).move_to([-3.05, 0.02, 0])
        pair_card = panel(5.6, 2.1).move_to([3.05, -0.75, 0])
        pair_title = txt("pairs formed", size=24, color=GREEN, weight=BOLD,
                         font=MONO).move_to([3.05, 0.02, 0])
        count = txt("count = 0", size=30, color=GREEN, weight=BOLD, font=MONO)
        count.move_to([3.05, -1.55, 0])
        empty = txt("(empty)", size=26, color=MUTED, font=MONO)
        empty.move_to([-3.05, -1.05, 0])
        self.play(FadeIn(wait_card), FadeIn(wait_title), FadeIn(empty),
                  FadeIn(pair_card), FadeIn(pair_title), FadeIn(count),
                  run_time=0.8)
        self.say("Store unmatched numbers. If the complement waits, pair them.")
        self.wait(3.2)

        ptr = pointer("x", YELLOW); ptr.next_to(chips[0], DOWN, buff=0.14)
        self.play(FadeIn(ptr, shift=UP * 0.15), run_time=0.5)
        status = txt("need = k − x", size=28, color=YELLOW, weight=BOLD, font=MONO)
        status.move_to([0, -2.35, 0])
        self.play(FadeIn(status), run_time=0.5)

        waiting = {}   # value -> chip in waiting panel
        pair_rows = []

        def set_status(text, color=INK):
            nonlocal status
            new = txt(text, size=28, color=color, weight=BOLD, font=MONO)
            new.move_to([0, -2.35, 0])
            self.play(FadeTransform(status, new), run_time=0.4); status = new

        def advance(idx):
            if idx + 1 < len(chips):
                self.play(ptr.animate.next_to(chips[idx + 1], DOWN, buff=0.14),
                          run_time=0.45)

        def ring(idx, color=YELLOW):
            r = SurroundingRectangle(chips[idx], color=color, buff=0.07,
                                     stroke_width=5, corner_radius=0.16)
            self.play(Create(r), run_time=0.35); return r

        def store(idx):
            v = values[idx]
            fly = chip(str(v), ORANGE, 0.62); fly.move_to(chips[idx].get_center())
            self.add(fly)
            slot = [-4.35 + 1.3 * len(waiting), -1.05, 0]
            self.play(fly.animate.move_to(slot), run_time=0.85, path_arc=0.35)
            waiting[v] = fly
            self.play(chips[idx].animate.set_opacity(0.4), run_time=0.3)

        def make_pair(idx, partner):
            v = values[idx]
            wchip = waiting.pop(partner)
            fly = chip(str(v), GREEN, 0.55); fly.move_to(chips[idx].get_center())
            self.add(fly)
            target = [1.05, -0.85, 0] if not pair_rows else [3.55, -0.85, 0]
            self.play(fly.animate.move_to([target[0] + 0.78, -0.85, 0]),
                      wchip.animate.move_to(target).set_color(GREEN),
                      run_time=0.9, path_arc=-0.3)
            plus = txt("+", size=28, color=GREEN, weight=BOLD, font=MONO)
            plus.move_to([target[0] + 0.39, -0.85, 0])
            eq = txt("= 5", size=24, color=GREEN, weight=BOLD, font=MONO)
            eq.move_to([target[0] + 1.32, -0.85, 0])
            self.play(FadeIn(plus), FadeIn(eq), run_time=0.4)
            pair_rows.append(VGroup(wchip, fly, plus, eq))
            self.play(chips[idx].animate.set_opacity(0.4), run_time=0.3)

        # x=1: need 4, store
        self.say("x = 1 needs 4. Nobody waits, so 1 starts waiting.")
        r = ring(0); set_status("x = 1,  need = 4  →  store 1", ORANGE)
        self.play(FadeOut(empty), FadeOut(r), run_time=0.35); store(0)
        self.wait(1.2); advance(0)
        # x=2: need 3, store
        self.say("x = 2 needs 3. Still no match — 2 waits beside 1.")
        r = ring(1); set_status("x = 2,  need = 3  →  store 2", ORANGE)
        self.play(FadeOut(r), run_time=0.35); store(1)
        self.wait(1.2); advance(1)
        # x=3: need 2 -> pair
        self.say("x = 3 needs 2 — and 2 is waiting. Pair formed!")
        r = ring(2, GREEN); set_status("x = 3,  need = 2  →  pair!  count = 1", GREEN)
        self.play(FadeOut(r), run_time=0.35); make_pair(2, 2)
        new_count = txt("count = 1", size=30, color=GREEN, weight=BOLD, font=MONO)
        new_count.move_to(count.get_center())
        self.play(FadeTransform(count, new_count), run_time=0.4); count = new_count
        self.wait(1.6); advance(2)
        # x=4: need 1 -> pair
        self.say("x = 4 needs 1, the first waiter. Second pair!")
        r = ring(3, GREEN); set_status("x = 4,  need = 1  →  pair!  count = 2", GREEN)
        self.play(FadeOut(r), run_time=0.35); make_pair(3, 1)
        new_count = txt("count = 2", size=30, color=GREEN, weight=BOLD, font=MONO)
        new_count.move_to(count.get_center())
        self.play(FadeTransform(count, new_count), FadeOut(ptr), run_time=0.4)
        count = new_count
        self.say("Waiting room empty, count = 2. That is the maximum.")
        self.wait(3.2)
        extras = [g for g in pair_rows] + list(waiting.values())
        self.clear(head, lab, ktag, chips, wait_card, wait_title, pair_card,
                   pair_title, count, status, *extras)

    # (4) edge: x == k/2
    def edge_scene(self):
        head = header("EDGE CASE", "When x is its own complement")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        values = [3, 3, 3]
        chips = self.array_row(values, 1.55, color=ORANGE)
        lab = txt("nums", size=30, color=ORANGE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.45)
        ktag = txt("k = 6", size=32, color=YELLOW, weight=BOLD, font=MONO)
        ktag.next_to(chips, RIGHT, buff=0.55)
        self.play(FadeIn(lab), FadeIn(ktag),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.12, run_time=0.8), run_time=0.8)
        self.say("k = 6, and every value is 3 — exactly k over 2.")
        self.wait(2.2)
        note = txt("need = 6 − 3 = 3:  a 3 can only pair with another 3.",
                   size=29, color=YELLOW, weight=BOLD).move_to([0, 0.55, 0])
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.6)
        self.wait(2.4)
        # first waits, second pairs, third left over -- chips travel down
        wait_lab = txt("waiting:", size=27, color=ORANGE, weight=BOLD, font=MONO)
        wait_lab.move_to([-2.6, -0.75, 0])
        self.play(FadeIn(wait_lab), run_time=0.4)
        fly1 = chip("3", ORANGE, 0.62); fly1.move_to(chips[0].get_center()); self.add(fly1)
        self.play(fly1.animate.move_to([-1.35, -0.75, 0]),
                  chips[0].animate.set_opacity(0.4), run_time=0.8, path_arc=0.3)
        self.say("First 3 waits. It cannot pair with itself.")
        self.wait(2.0)
        fly2 = chip("3", GREEN, 0.62); fly2.move_to(chips[1].get_center()); self.add(fly2)
        self.play(fly2.animate.move_to([-0.55, -0.75, 0]),
                  fly1.animate.set_color(GREEN), run_time=0.8, path_arc=0.3)
        self.play(chips[1].animate.set_opacity(0.4), run_time=0.3)
        pair_lab = txt("= 6  ✓   count = 1", size=29, color=GREEN,
                       weight=BOLD, font=MONO).move_to([2.05, -0.75, 0])
        self.play(FadeIn(pair_lab, shift=LEFT * 0.15), run_time=0.5)
        self.say("Second 3 finds the waiting 3: one pair.")
        self.wait(2.2)
        fly3 = chip("3", ORANGE, 0.62); fly3.move_to(chips[2].get_center()); self.add(fly3)
        self.play(fly3.animate.move_to([-1.35, -1.85, 0]),
                  chips[2].animate.set_opacity(0.4), run_time=0.8, path_arc=0.3)
        left_lab = txt("third 3 waits forever — no partner left",
                       size=28, color=ORANGE, weight=BOLD).move_to([1.55, -1.85, 0])
        self.play(FadeIn(left_lab, shift=LEFT * 0.15), run_time=0.5)
        self.say("The third 3 is left over. Counts, not just presence, matter.")
        self.wait(3.4)
        self.clear(head, lab, ktag, chips, note, wait_lab, fly1, fly2, fly3,
                   pair_lab, left_lab)

    # (5) code
    def code_scene(self):
        head = header("THE SOLUTION", "One pass with a hashmap")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card = panel(12.3, 4.15).move_to([0, -0.05, 0])
        lines_spec = [
            ("def maxOperations(nums, k):", YELLOW, 0),
            ("waiting = {}", INK, 1),
            ("count = 0", INK, 1),
            ("for x in nums:", INK, 1),
            ("need = k - x", BLUE, 2),
            ("if waiting.get(need, 0) > 0:", GREEN, 2),
            ("waiting[need] -= 1", GREEN, 3),
            ("count += 1", GREEN, 3),
            ("else:", ORANGE, 2),
            ("waiting[x] = waiting.get(x, 0) + 1", ORANGE, 3),
            ("return count", INK, 1),
        ]
        lines = VGroup(); top_y = card.get_center()[1] + 1.75
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=24, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.35, 0])
            line.shift(RIGHT * (-4.2 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("The dictionary counts how many of each value are waiting.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.0), run_time=2.0)
        self.wait(1.8)
        ring1 = SurroundingRectangle(VGroup(lines[4], lines[7]), color=GREEN,
                                     buff=0.12, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring1), run_time=0.55)
        self.say("Complement waiting? Spend one copy and count the pair.")
        self.wait(3.0)
        ring2 = SurroundingRectangle(VGroup(lines[8], lines[9]), color=ORANGE,
                                     buff=0.12, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring1, ring2), run_time=0.55)
        self.say("Otherwise, x itself joins the waiting counts.")
        self.wait(2.8)
        self.play(FadeOut(ring2), run_time=0.4)
        self.say("Sorting plus two pointers also works, in O(n log n).")
        self.wait(3.0)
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

        time_card = cost_card("TIME", "O(n)", "one pass, constant-time lookups", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)", "the waiting-count hashmap", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass: O(n) time, O(n) space for the hashmap.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        pattern = VGroup(*[chip(c, GREEN, 0.62) for c in "14"]).arrange(RIGHT, buff=0.11)
        recap = txt("For each x, look for k − x among the waiting numbers.",
                    size=27, color=GREEN, weight=BOLD)
        if recap.width > 8.6:
            recap.scale_to_fit_width(8.6)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15), run_time=0.8)
        self.say("For each x, look for k minus x among the waiting numbers.")
        self.wait(3.6)
        end = txt("1679. Max Number of K-Sum Pairs — solved.",
                  size=30, color=MUTED).move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)
