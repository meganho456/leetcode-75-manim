"""
724. Find Pivot Index -- LeetCode 75 Manim video (Batch 2, seq 19).

Render a draft (720p) from the folder containing this file:
    manim -qm 19-lc724_find_pivot_index.py FindPivotIndexVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 19-lc724_find_pivot_index.py FindPivotIndexVideo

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


def pivot_index(nums):
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1

class FindPivotIndexVideo(Base):
    def construct(self):
        self.setup_scene()
        self.title_scene(
            "LEETCODE 75   •   EASY   •   PREFIX SUM", "724.", "Find Pivot Index",
            "One index where both sides weigh exactly the same.",
            [3, 1, 2, 4, 2, 4], "nums = [3, 1, 2, 4, 2, 4]",
            [3], "return 3",
            ["Find the leftmost index where the sum on its left",
             "equals the sum on its right. The pivot itself counts for neither side."],
            "Find the index where the left sum equals the right sum.",
            "Here index 3 balances: 3+1+2 = 6 and 2+4 = 6.",
            "If nothing balances, return minus one.")
        self.intuition_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene("Total first, then one sweep", [
            ("def pivotIndex(nums):", YELLOW, 0),
            ("total = sum(nums)", BLUE, 1),
            ("left = 0", BLUE, 1),
            ("for i, x in enumerate(nums):", INK, 1),
            ("if left == total - left - x:", GREEN, 2),
            ("return i", GREEN, 3),
            ("left += x", ORANGE, 2),
            ("return -1", INK, 1),
        ], [([1, 2], BLUE, "Sum everything once; left starts at zero."),
            ([4, 5], GREEN, "Right side is total minus left minus the pivot."),
            ([6, 7], ORANGE, "No match: fold x into left. End of loop means minus one.")],
            "The code is one sweep with a running left sum.")
        self.complexity_scene("O(n)", "one sum, one sweep", "O(1)",
            "just total and left", [3],
            "Right = total − left − x;\nnever re-sum either side.",
            "724. Find Pivot Index — solved.",
            "Linear time: a single pass after the total.",
            "Constant extra space: two numbers.",
            "Balance the two sides with the total trick.")

    def bars(self, left, right, y=-0.55):
        # horizontal balance bars, anchored at centre, growing outward
        scale = 0.30
        lw = max(left * scale, 0.08); rw = max(right * scale, 0.08)
        lb = Rectangle(width=lw, height=0.62, stroke_color=BLUE, stroke_width=3,
                       fill_color=BLUE, fill_opacity=0.35)
        lb.move_to([-0.25 - lw / 2, y, 0])
        rb = Rectangle(width=rw, height=0.62, stroke_color=ORANGE, stroke_width=3,
                       fill_color=ORANGE, fill_opacity=0.35)
        rb.move_to([0.25 + rw / 2, y, 0])
        ll = txt(f"left = {left}", size=28, color=BLUE, weight=BOLD, font=MONO)
        ll.move_to([-2.6, y + 0.75, 0])
        rl = txt(f"right = {right}", size=28, color=ORANGE, weight=BOLD, font=MONO)
        rl.move_to([2.6, y + 0.75, 0])
        fulcrum = Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=0.8)
        fulcrum.scale(0.22).rotate(3.14159).move_to([0, y - 0.62, 0])
        return VGroup(lb, rb, ll, rl, fulcrum)

    def intuition_scene(self):
        self.mark("seg03")
        head = header("THE IDEA", "A balance scale that slides")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        vals = [3, 1, 2, 4, 2, 4]
        row, chips = make_row("nums", vals, BLUE, 1.55, -3.3)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.7)
        self.say("Try each index as the pivot; compare the two sides.")
        self.wait(1.8)
        # candidate i=2: left 4 right 10
        recolored = VGroup()
        for k, v in enumerate(vals):
            c = num_chip(v, BLUE if k < 2 else YELLOW if k == 2 else ORANGE)
            c.move_to(chips[k].get_center()); recolored.add(c)
        self.play(*[FadeTransform(chips[k], recolored[k]) for k in range(6)], run_time=0.7)
        bars = self.bars(4, 10)
        self.play(FadeIn(bars, shift=UP * 0.15), run_time=0.7)
        self.say("At index 2: left is 4, right is 10. Right side wins.")
        self.wait(2.4)
        self.mark("seg04")
        trick = txt("right = total − left − nums[i]  =  16 − 4 − 2  =  10",
                    size=28, color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.05, 0])
        self.play(FadeIn(trick, shift=UP * 0.15), run_time=0.65)
        self.say("No re-summing: right is total minus left minus the pivot.")
        self.wait(2.6)
        plan = txt("Keep a running left sum; the right side is free.",
                   size=28, color=MUTED).move_to([0, -2.62, 0])
        self.play(FadeIn(plan, shift=UP * 0.12), run_time=0.55)
        self.wait(2.4)
        self.clear(head, row, recolored, bars, trick, plan)

    def main_scene(self):
        self.mark("seg05")
        head = header("THE SWEEP", "Slide the pivot, watch the bars")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        vals = [3, 1, 2, 4, 2, 4]; total = 16
        row, chips = make_row("nums", vals, BLUE, 1.35, -3.55)
        idx = VGroup(*[txt(f"i={k}", size=23, color=MUTED, font=MONO) for k in range(6)])
        for k, lab in enumerate(idx):
            lab.move_to([-3.55 + k * STEP, 2.12, 0])
        pill = var_pill("total", 16, YELLOW).move_to([5.25, 1.35, 0])
        self.play(FadeIn(row, shift=RIGHT * 0.2), FadeIn(idx), FadeIn(pill), run_time=0.75)
        self.say("Total is 16. Start at index 0 with left equal to zero.")
        self.wait(2.0)
        status = txt("", size=29, font=MONO).move_to([0, -2.15, 0])
        bars = None; current = chips
        left = 0
        for i, x in enumerate(vals[:4]):
            right = total - left - x
            recolored = VGroup()
            for k, v in enumerate(vals):
                c = num_chip(v, BLUE if k < i else YELLOW if k == i else ORANGE)
                c.move_to([-3.55 + k * STEP, 1.35, 0]); recolored.add(c)
            new_bars = self.bars(left, right)
            anims = [FadeTransform(current[k], recolored[k]) for k in range(6)]
            if bars is None:
                anims.append(FadeIn(new_bars, shift=UP * 0.15))
            else:
                anims.append(FadeTransform(bars, new_bars))
            self.play(*anims, run_time=0.85)
            current = recolored; bars = new_bars
            eq = (f"i={i}: left {left}  vs  right 16−{left}−{x} = {right}"
                  + ("   ✓ balanced!" if left == right else "   ✗"))
            new_status = txt(eq, size=30, color=GREEN if left == right else INK,
                             weight=BOLD, font=MONO).move_to([0, -2.15, 0])
            if status.text == "":
                self.play(FadeIn(new_status), run_time=0.4)
            else:
                self.play(FadeTransform(status, new_status), run_time=0.4)
            status = new_status
            if i == 1:
                self.mark("seg06")
                self.say("Each step, the old pivot joins the left sum.")
            elif left == right:
                self.say("Left equals right: index 3 is the pivot.")
            else:
                self.say(f"Not balanced at index {i}; slide right.")
            self.wait(1.9 if i < 3 else 1.2)
            left += x
        self.mark("seg07")
        ring = self.ring(current[3], GREEN)
        done = txt("Return 3 — the first index that balances.",
                   size=33, color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.72, 0])
        self.play(Create(ring), FadeIn(done, shift=UP * 0.12), run_time=0.65)
        self.say("Return the first balancing index; here, three.")
        self.wait(3.2)
        self.clear(head, row, idx, pill, current, bars, status, ring, done)

    def edge_scene(self):
        self.mark("seg08")
        head = header("EDGE CASES", "Pivot at 0 — and no pivot at all")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        row, chips = make_row("nums", [0, 2, -2], BLUE, 1.55, -1.32)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.7)
        self.say("Edge one: the pivot can sit at index zero.")
        self.wait(1.6)
        recolored = VGroup(num_chip(0, YELLOW), num_chip(2, ORANGE), num_chip(-2, ORANGE))
        for k in range(3):
            recolored[k].move_to(chips[k].get_center())
        self.play(*[FadeTransform(chips[k], recolored[k]) for k in range(3)], run_time=0.6)
        bars = self.bars(0, 0)
        self.play(FadeIn(bars, shift=UP * 0.15), run_time=0.6)
        eq = txt("i=0: left 0  vs  right 2 + (−2) = 0   ✓ return 0",
                  size=30, color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.1, 0])
        self.play(FadeIn(eq, shift=UP * 0.12), run_time=0.55)
        self.say("Empty left side sums to zero, and the right cancels out.")
        self.wait(2.4)
        # no pivot
        row2, chips2 = make_row("nums", [1, 2, 3], BLUE, 1.55, -1.32)
        eq2 = txt("left: 0, 1, 3   right: 5, 3, 0   →   never equal   →   return −1",
                  size=29, color=ORANGE, weight=BOLD, font=MONO).move_to([0, -2.1, 0])
        self.play(FadeTransform(row, row2), FadeTransform(recolored, chips2),
                  FadeTransform(eq, eq2), FadeOut(bars), run_time=0.8)
        self.say("If no index ever balances, the answer is minus one.")
        self.wait(3.0)
        self.clear(head, row, row2, recolored, chips2, eq, eq2)
