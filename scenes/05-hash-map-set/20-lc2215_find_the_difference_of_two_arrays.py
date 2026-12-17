"""
2215. Find the Difference of Two Arrays -- LeetCode 75 Manim video (Batch 2, seq 20).

Render a draft (720p) from the folder containing this file:
    manim -qm 20-lc2215_find_the_difference_of_two_arrays.py DifferenceOfTwoArraysVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 20-lc2215_find_the_difference_of_two_arrays.py DifferenceOfTwoArraysVideo

No LaTeX and no voiceover/TTS in the scene: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (including Windows). The voiced final muxes the generic synthetic
narration segments (Kokoro af_heart) from narration_segments_kokoro/ onto
this render; see the narration script .md file beside it.
"""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, Rectangle, RoundedRectangle, Scene,
    SurroundingRectangle, Text, Triangle, VGroup, Write,
)

BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"; MUTED = "#9AA7C7"
BLUE = "#4DA3FF"; ORANGE = "#FF9F43"; GREEN = "#3DDC84"; YELLOW = "#FFD166"
SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"
CHIP = 0.92; STEP = 1.32

def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")

def panel(width, height):
    return RoundedRectangle(corner_radius=0.18, width=width, height=height,
        stroke_color=PANEL_EDGE, stroke_width=2, fill_color=PANEL,
        fill_opacity=0.92)

def caption_bar(text):
    bar = RoundedRectangle(corner_radius=0.16, width=12.4, height=0.66,
        stroke_color=PANEL_EDGE, stroke_width=1.5, fill_color="#0E1528",
        fill_opacity=0.95)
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

def num_chip(value, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.14, width=size, height=size,
        stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.16)
    label = txt(str(value), size=36 if len(str(value)) < 3 else 26,
                weight=BOLD, font=MONO)
    if label.width > size * 0.86:
        label.scale_to_fit_width(size * 0.86)
    label.move_to(box.get_center())
    return VGroup(box, label)

def make_row(label, values, color, y, x0, step=STEP, size=CHIP):
    chips = VGroup()
    for k, v in enumerate(values):
        c = num_chip(v, color, size); c.move_to([x0 + k * step, y, 0]); chips.add(c)
    lab = txt(label, size=29, color=color, weight=BOLD, font=MONO)
    lab.next_to(chips, LEFT, buff=0.45)
    return VGroup(lab, chips), chips

def var_pill(name, value, color):
    lab = txt(f"{name} = {value}", size=30, color=color, weight=BOLD, font=MONO)
    box = panel(max(2.35, lab.width + 0.55), 0.78); box.set_stroke(color, width=3)
    lab.move_to(box.get_center())
    return VGroup(box, lab)

class Base(Scene):
    def setup_scene(self):
        self.camera.background_color = BG; self.caption = None
    def mark(self, label):
        print(f"MARK {label} {self.renderer.time:.2f}", flush=True)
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
            anims.append(FadeOut(self.caption)); self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)
    def ring(self, mob, color=YELLOW):
        return SurroundingRectangle(mob, color=color, buff=0.08, stroke_width=5,
                                    corner_radius=0.18)

    def title_scene(self, kicker, number, title, hook, left_vals, left_label,
                    right_vals, right_label, rule_lines, cap1, cap2, cap3):
        self.mark("seg01")
        badge = txt(kicker, size=23, color=YELLOW, weight=BOLD).move_to([0, 2.95, 0])
        num = txt(number, size=40, color=YELLOW, weight=BOLD, font=MONO)
        ttl = txt(title, size=50, weight=BOLD)
        if ttl.width > 10.6: ttl.scale_to_fit_width(10.6)
        title_row = VGroup(num, ttl).arrange(RIGHT, buff=0.35).move_to([0, 2.15, 0])
        hook_t = txt(hook, size=31, color=MUTED).move_to([0, 1.38, 0])
        card = panel(11.6, 2.3).move_to([0, -0.1, 0])
        nums = VGroup(*[num_chip(v, BLUE, 0.72) for v in left_vals]).arrange(RIGHT, buff=0.14)
        res = VGroup(*[num_chip(v, GREEN, 0.72) for v in right_vals]).arrange(RIGHT, buff=0.14)
        arrow = Arrow(LEFT * 0.4, RIGHT * 0.4, color=YELLOW, buff=0, stroke_width=6)
        example = VGroup(nums, arrow, res).arrange(RIGHT, buff=0.5)
        if example.width > 11.0: example.scale_to_fit_width(11.0)
        example.move_to(card.get_center() + UP * 0.3)
        labels = VGroup(txt(left_label, size=24, color=BLUE, font=MONO),
                        txt(right_label, size=24, color=GREEN, font=MONO)
                        ).arrange(RIGHT, buff=1.6)
        labels.move_to(card.get_center() + DOWN * 0.68)
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook_t, shift=UP * 0.15), run_time=0.6)
        self.say(cap1); self.wait(2.6)
        self.mark("seg02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in nums],
                              lag_ratio=0.12, run_time=0.9), FadeIn(arrow))
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                              lag_ratio=0.12, run_time=0.9), FadeIn(labels, shift=UP * 0.1))
        self.say(cap2); self.wait(2.8)
        problem = VGroup(txt("The rule", size=30, color=YELLOW, weight=BOLD),
                         *[txt(s, size=29) for s in rule_lines]
                         ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.5, -2.15, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say(cap3); self.wait(2.8)
        self.clear(badge, title_row, hook_t, card, example, labels, problem)

    def code_scene(self, heading, lines_spec, highlights, cap_intro):
        self.mark("seg09")
        head = header("THE SOLUTION", heading)
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        step = 0.41
        card_h = min(4.55, len(lines_spec) * step + 1.1)
        card = panel(11.4, card_h).move_to([0, -0.45, 0])
        lines = VGroup(); top_y = card.get_center()[1] + card_h / 2 - 0.55
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * step, 0])
            line.shift(RIGHT * (-4.6 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say(cap_intro)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.12, run_time=2.2))
        self.wait(1.6)
        ring = None
        for idxs, color, cap in highlights:
            new_ring = SurroundingRectangle(VGroup(*[lines[i] for i in idxs]),
                color=color, buff=0.03, stroke_width=3.5, corner_radius=0.1)
            if ring is None:
                self.play(Create(new_ring), run_time=0.55)
            else:
                self.play(FadeTransform(ring, new_ring), run_time=0.55)
            ring = new_ring
            self.say(cap); self.wait(2.6)
        if ring is not None:
            self.play(FadeOut(ring), run_time=0.4)
        self.clear(head, card, lines)

    def complexity_scene(self, time_big, time_note, space_big, space_note,
                         pattern_vals, recap_text, end_text, cap_time, cap_space, cap_recap):
        self.mark("seg10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                           txt(big, size=44, weight=BOLD),
                           txt(note, size=23, color=MUTED)).arrange(DOWN, buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)
        time_card = cost_card("TIME", time_big, time_note, BLUE).move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", space_big, space_note, ORANGE).move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say(cap_time); self.wait(2.0)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say(cap_space); self.wait(2.4)
        pattern = VGroup(*[num_chip(v, GREEN, 0.68) for v in pattern_vals]).arrange(RIGHT, buff=0.14)
        recap = txt(recap_text, size=29, color=GREEN, weight=BOLD)
        recap.next_to(pattern, RIGHT, buff=0.55)
        VGroup(pattern, recap).move_to([0, -1.25, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say(cap_recap); self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED).move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.clear(head, time_card, space_card, pattern, recap, end, run_time=0.9)
        self.wait(0.4)


def difference_of_two_arrays(nums1, nums2):
    set1, set2 = set(nums1), set(nums2)
    return [list(set1 - set2), list(set2 - set1)]

class DifferenceOfTwoArraysVideo(Base):
    def construct(self):
        self.setup_scene()
        self.title_scene(
            "LEETCODE 75   •   EASY   •   HASH SET", "2215.", "Difference of Two Arrays",
            "What each array has that the other one doesn't.",
            [4, 2, 7, 2, 9], "nums1 = [4, 2, 7, 2, 9]",
            [2, 9, 3], "return [[2, 9], [3]]",
            ["First list: values in nums1 but not nums2.",
             "Second list: values in nums2 but not nums1. Order does not matter."],
            "Find what each array has that the other lacks.",
            "With nums2 equal to seven, three, four, three: answers are two-nine and three.",
            "Duplicates count once — this is set territory.")
        self.intuition_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene("Two sets, two subtractions", [
            ("def findDifference(nums1, nums2):", YELLOW, 0),
            ("set1 = set(nums1)", BLUE, 1),
            ("set2 = set(nums2)", ORANGE, 1),
            ("only1 = list(set1 - set2)", GREEN, 1),
            ("only2 = list(set2 - set1)", GREEN, 1),
            ("return [only1, only2]", INK, 1),
        ], [([1, 2], BLUE, "Build both sets; duplicates collapse automatically."),
            ([3, 4], GREEN, "Subtract each way to keep only the unshared values."),
            ([5], INK, "Return both lists; any order is accepted.")],
            "The code is two sets and two subtractions.")
        self.complexity_scene("O(n + m)", "build and subtract sets", "O(n + m)",
            "the two sets themselves", [2, 9, 3],
            "Shared values cancel;\nleftovers are the answer.",
            "2215. Difference of Two Arrays — solved.",
            "Linear in both array lengths combined.",
            "Space holds the two sets of distinct values.",
            "Cancel the shared, keep the leftovers.")

    def set_panel(self, label, values, color, centre):
        card = panel(5.3, 1.9); card.set_stroke(color, width=3)
        lab = txt(label, size=27, color=color, weight=BOLD, font=MONO)
        chips = VGroup(*[num_chip(v, color, 0.78) for v in values]).arrange(RIGHT, buff=0.16)
        grp = VGroup(card, lab, chips)
        card.move_to(centre); lab.move_to(centre + UP * 0.58)
        chips.move_to(centre + DOWN * 0.32)
        return grp, chips

    def intuition_scene(self):
        self.mark("seg03")
        head = header("THE IDEA", "Turn arrays into sets, cancel the shared")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row1, chips1 = make_row("nums1", [4, 2, 7, 2, 9], BLUE, 1.6, -2.64)
        row2, chips2 = make_row("nums2", [7, 3, 4, 3], ORANGE, 0.35, -2.64)
        self.play(FadeIn(row1, shift=RIGHT * 0.2), run_time=0.65)
        self.play(FadeIn(row2, shift=RIGHT * 0.2), run_time=0.65)
        self.say("Duplicates and order don't matter. Think sets, not lists.")
        self.wait(2.0)
        dup_ring = self.ring(chips1[3], YELLOW)
        self.play(Create(dup_ring), run_time=0.4)
        self.say("The second 2 adds nothing new to a set.")
        self.wait(1.8)
        self.mark("seg04")
        note = txt("set(nums1) = {4, 2, 7, 9}      set(nums2) = {7, 3, 4}",
                   size=30, color=GREEN, weight=BOLD, font=MONO).move_to([0, -1.25, 0])
        self.play(FadeIn(note, shift=UP * 0.15), FadeOut(dup_ring), run_time=0.6)
        self.say("As sets: four-two-seven-nine, and seven-three-four.")
        self.wait(2.2)
        plan = txt("Values in both sets cancel. Leftovers are the answer.",
                   size=29, color=MUTED).move_to([0, -2.0, 0])
        self.play(FadeIn(plan, shift=UP * 0.12), run_time=0.55)
        self.wait(2.6)
        self.clear(head, row1, row2, note, plan)

    def main_scene(self):
        self.mark("seg05")
        head = header("CANCEL AND COLLECT", "Shared values fade, leftovers stay")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        grp1, chips1 = self.set_panel("set1 = {4, 2, 7, 9}", [4, 2, 7, 9], BLUE, [-3.05, 1.35, 0])
        grp2, chips2 = self.set_panel("set2 = {7, 3, 4}", [7, 3, 4], ORANGE, [3.05, 1.35, 0])
        self.play(FadeIn(grp1, shift=UP * 0.15), FadeIn(grp2, shift=UP * 0.15), run_time=0.75)
        self.say("Four and seven live in both sets. Watch them cancel.")
        self.wait(2.0)
        # cross out shared: 4 (chips1[0], chips2[2]), 7 (chips1[2], chips2[0])
        crosses = VGroup()
        for c in [chips1[0], chips1[2], chips2[0], chips2[2]]:
            p = c.get_center()
            crosses.add(Line(p + LEFT * 0.3 + UP * 0.3, p + RIGHT * 0.3 + DOWN * 0.3,
                             color=YELLOW, stroke_width=6),
                        Line(p + LEFT * 0.3 + DOWN * 0.3, p + RIGHT * 0.3 + UP * 0.3,
                             color=YELLOW, stroke_width=6))
        self.play(Create(crosses), run_time=0.7)
        self.say("Cross out every value that appears on both sides.")
        self.wait(2.0)
        self.mark("seg06")
        faded = VGroup()
        for c, v, col in [(chips1[0], 4, MUTED), (chips1[2], 7, MUTED),
                          (chips2[0], 7, MUTED), (chips2[2], 4, MUTED)]:
            n = num_chip(v, col, 0.78); n.move_to(c.get_center()); faded.add(n)
        self.play(FadeOut(crosses),
                  FadeTransform(chips1[0], faded[0]), FadeTransform(chips1[2], faded[1]),
                  FadeTransform(chips2[0], faded[2]), FadeTransform(chips2[2], faded[3]),
                  run_time=0.7)
        self.say("What remains: two and nine on the left, three on the right.")
        self.wait(2.2)
        # answer panels + fly leftovers down
        ans1, _ = self.set_panel("only in nums1", [], GREEN, [-3.05, -1.55, 0])
        ans2, _ = self.set_panel("only in nums2", [], GREEN, [3.05, -1.55, 0])
        self.play(FadeIn(ans1), FadeIn(ans2), run_time=0.6)
        fly1 = num_chip(2, BLUE, 0.78).move_to(chips1[1].get_center())
        fly2 = num_chip(9, BLUE, 0.78).move_to(chips1[3].get_center())
        fly3 = num_chip(3, ORANGE, 0.78).move_to(chips2[1].get_center())
        self.add(fly1, fly2, fly3)
        self.play(FadeOut(chips1[1]), FadeOut(chips1[3]), FadeOut(chips2[1]),
                  fly1.animate(path_arc=0.5).move_to([-3.55, -1.87, 0]),
                  fly2.animate(path_arc=0.5).move_to([-2.55, -1.87, 0]),
                  fly3.animate(path_arc=-0.5).move_to([3.05, -1.87, 0]), run_time=1.1)
        self.say("Collect the leftovers into the two answer groups.")
        self.wait(2.2)
        self.mark("seg07")
        done = txt("Return [[2, 9], [3]] — order inside each list is free.",
                   size=31, color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.95, 0])
        # caption bar is at -3.42; keep done above it
        done.move_to([0, -2.78, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.6)
        self.say("Two-nine, and three. That is the whole answer.")
        self.wait(3.2)
        self.clear(head, grp1, grp2, faded, ans1, ans2, fly1, fly2, fly3, done)

    def edge_scene(self):
        self.mark("seg08")
        head = header("EDGE CASE", "Identical arrays — everything cancels")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        grp1, chips1 = self.set_panel("set1 = {5, 8}", [5, 8], BLUE, [-3.05, 0.95, 0])
        grp2, chips2 = self.set_panel("set2 = {5, 8}", [5, 8], ORANGE, [3.05, 0.95, 0])
        sub = txt("nums1 = [5, 5, 8]      nums2 = [8, 5, 5]",
                  size=28, color=MUTED, font=MONO).move_to([0, 2.3, 0])
        self.play(FadeIn(sub), FadeIn(grp1, shift=UP * 0.15),
                  FadeIn(grp2, shift=UP * 0.15), run_time=0.75)
        self.say("Same values both sides, duplicates included.")
        self.wait(2.0)
        crosses = VGroup()
        for c in list(chips1) + list(chips2):
            p = c.get_center()
            crosses.add(Line(p + LEFT * 0.3 + UP * 0.3, p + RIGHT * 0.3 + DOWN * 0.3,
                             color=YELLOW, stroke_width=6),
                        Line(p + LEFT * 0.3 + DOWN * 0.3, p + RIGHT * 0.3 + UP * 0.3,
                             color=YELLOW, stroke_width=6))
        self.play(Create(crosses), run_time=0.7)
        self.say("Every value is shared, so every value cancels.")
        self.wait(2.0)
        ans = txt("Return [[], []] — two empty lists, not an error.",
                  size=32, color=GREEN, weight=BOLD, font=MONO).move_to([0, -0.9, 0])
        self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.6)
        self.say("Nothing is left over: two empty lists.")
        self.wait(3.0)
        self.clear(head, sub, grp1, grp2, crosses, ans)
