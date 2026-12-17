"""
1207. Unique Number of Occurrences -- LeetCode 75 Manim video (Batch 2, seq 21).

Render a draft (720p) from the folder containing this file:
    manim -qm 21-lc1207_unique_number_of_occurrences.py UniqueOccurrencesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 21-lc1207_unique_number_of_occurrences.py UniqueOccurrencesVideo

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


from collections import Counter

def unique_occurrences(arr):
    counts = list(Counter(arr).values())
    return len(counts) == len(set(counts))

class UniqueOccurrencesVideo(Base):
    def construct(self):
        self.setup_scene()
        self.title_scene(
            "LEETCODE 75   •   EASY   •   HASH MAP / SET", "1207.", "Unique Number of Occurrences",
            "Do any two values appear the same number of times?",
            [5, 8, 8, 3, 3, 3], "arr = [5, 8, 8, 3, 3, 3]",
            ["true"], "return true",
            ["Count how often each distinct value occurs.",
             "Return true only if all of those counts are different."],
            "Are all occurrence counts different from each other?",
            "Five appears once, eight twice, three three times: true.",
            "The counts themselves must not repeat.")
        self.intuition_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene("Count, then check the counts", [
            ("from collections import Counter", YELLOW, 0),
            ("def uniqueOccurrences(arr):", YELLOW, 0),
            ("counts = list(Counter(arr).values())", BLUE, 1),
            ("return len(counts) == len(set(counts))", GREEN, 1),
        ], [([2], BLUE, "Counter tallies each value; keep just the counts."),
            ([3], GREEN, "A set shrinks only if two counts collide.")],
            "Two lines: count everything, then compare lengths.")
        self.complexity_scene("O(n)", "one counting pass", "O(n)",
            "one entry per distinct value", [1, 2, 3],
            "Counts must be unique,\nnot just the values.",
            "1207. Unique Number of Occurrences — solved.",
            "Linear time to count every element once.",
            "Space grows with the distinct values.",
            "Check the counts for duplicates, with a set.")

    def freq_bars(self, pairs, base_y=-0.9, x0=-3.3, step=2.2, highlight=None):
        # pairs: [(value, count, color)] vertical bars with value labels
        grp = VGroup(); bars = []
        axis = Line([x0 - 0.9, base_y, 0], [x0 + step * (len(pairs) - 1) + 0.9, base_y, 0],
                    color=PANEL_EDGE, stroke_width=3)
        grp.add(axis)
        for k, (v, c, col) in enumerate(pairs):
            h = 0.55 * c
            bar = Rectangle(width=0.95, height=h, stroke_color=col, stroke_width=3,
                            fill_color=col, fill_opacity=0.35)
            bar.move_to([x0 + k * step, base_y + h / 2, 0])
            cnt = txt(str(c), size=34, color=col, weight=BOLD, font=MONO)
            cnt.move_to([x0 + k * step, base_y + h + 0.38, 0])
            lab = txt(f"value {v}", size=25, color=MUTED, font=MONO)
            lab.move_to([x0 + k * step, base_y - 0.42, 0])
            grp.add(bar, cnt, lab); bars.append((bar, cnt))
        return grp, bars

    def intuition_scene(self):
        self.mark("seg03")
        head = header("THE IDEA", "Two levels of uniqueness")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row, chips = make_row("arr", [5, 8, 8, 3, 3, 3], BLUE, 1.7, -3.3)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.7)
        self.say("First, group equal values together and count each group.")
        self.wait(2.0)
        groups = VGroup(
            txt("5 → 1 time", size=30, color=BLUE, weight=BOLD, font=MONO),
            txt("8 → 2 times", size=30, color=ORANGE, weight=BOLD, font=MONO),
            txt("3 → 3 times", size=30, color=GREEN, weight=BOLD, font=MONO),
        ).arrange(RIGHT, buff=0.9).move_to([0, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.15) for g in groups],
                              lag_ratio=0.25, run_time=1.2))
        self.say("One five, two eights, three threes.")
        self.wait(2.0)
        self.mark("seg04")
        note = txt("Now forget the values. Are 1, 2, 3 all different?",
                   size=31, color=YELLOW, weight=BOLD).move_to([0, -0.85, 0])
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.6)
        self.say("Now the real question: do the counts repeat?")
        self.wait(2.2)
        plan = txt("Put the counts in a set. If it shrinks, a count repeated.",
                   size=29, color=MUTED).move_to([0, -1.65, 0])
        self.play(FadeIn(plan, shift=UP * 0.12), run_time=0.55)
        self.wait(2.8)
        self.clear(head, row, groups, note, plan)

    def main_scene(self):
        self.mark("seg05")
        head = header("COUNT, THEN CHECK", "Frequency bars, then a set of counts")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row, chips = make_row("arr", [5, 8, 8, 3, 3, 3], BLUE, 2.05, -3.3, size=0.78)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.65)
        self.say("Sweep the array once, tallying each value.")
        self.wait(1.8)
        pairs = [(5, 1, BLUE), (8, 2, ORANGE), (3, 3, GREEN)]
        bars_grp, bars = self.freq_bars(pairs, base_y=-1.15, x0=-2.2, step=2.2)
        # bars grow one at a time from the axis
        self.play(FadeIn(bars_grp[0]), run_time=0.4)
        for k in range(3):
            bar, cnt = bars[k]
            self.play(FadeIn(bar, shift=UP * 0.3), FadeIn(cnt), run_time=0.65)
            self.wait(0.55)
        labels = VGroup(*[bars_grp[3 + k * 3] for k in range(3)])
        self.play(FadeIn(labels), run_time=0.45)
        self.say("Bars of height one, two, and three. No two alike.")
        self.wait(2.2)
        self.mark("seg06")
        # count chips fly into a set panel
        card = panel(7.2, 1.15).set_stroke(YELLOW, width=3).move_to([0, -2.45, 0])
        card_lab = txt("set of counts", size=24, color=YELLOW, weight=BOLD, font=MONO)
        card_lab.move_to([-2.55, -2.45, 0])
        self.play(FadeIn(card), FadeIn(card_lab), run_time=0.55)
        self.say("Drop the counts into a set and compare sizes.")
        flys = []
        for k, (v, c, col) in enumerate(pairs):
            f = num_chip(c, col, 0.66)
            f.move_to(bars[k][1].get_center()); flys.append(f)
        self.add(*flys)
        self.play(*[flys[k].animate(path_arc=0.4).move_to([-0.4 + k * 1.05, -2.45, 0])
                    for k in range(3)], run_time=1.1)
        self.wait(1.6)
        self.mark("seg07")
        done = txt("3 counts, set size 3 → nothing collapsed → true",
                   size=31, color=GREEN, weight=BOLD, font=MONO).move_to([0, 1.32, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.6)
        self.say("Three counts in, three still there: return true.")
        self.wait(3.4)
        self.clear(head, row, bars_grp, card, card_lab, VGroup(*flys), done)

    def edge_scene(self):
        self.mark("seg08")
        head = header("EDGE CASE", "Two values, same count — false")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row, chips = make_row("arr", [1, 1, 2, 2], BLUE, 2.05, -1.98, size=0.78)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.65)
        self.say("Now a trap: one appears twice, and so does two.")
        self.wait(1.8)
        pairs = [(1, 2, BLUE), (2, 2, ORANGE)]
        bars_grp, bars = self.freq_bars(pairs, base_y=-1.15, x0=-1.1, step=2.2)
        self.play(FadeIn(bars_grp[0]), run_time=0.4)
        for k in range(2):
            bar, cnt = bars[k]
            self.play(FadeIn(bar, shift=UP * 0.3), FadeIn(cnt), run_time=0.65)
            self.wait(0.5)
        labels = VGroup(bars_grp[3], bars_grp[6])
        self.play(FadeIn(labels), run_time=0.45)
        ring1 = self.ring(bars[0][1], YELLOW); ring2 = self.ring(bars[1][1], YELLOW)
        self.play(Create(ring1), Create(ring2), run_time=0.5)
        self.say("Both bars reach height two. The count repeats.")
        self.wait(2.2)
        ans = txt("counts [2, 2] → set {2} shrinks → return false",
                  size=31, color=ORANGE, weight=BOLD, font=MONO).move_to([0, -2.35, 0])
        self.play(FadeIn(ans, shift=UP * 0.12), run_time=0.6)
        self.say("The set of counts shrinks, so the answer is false.")
        self.wait(3.0)
        self.clear(head, row, bars_grp, ring1, ring2, ans)
