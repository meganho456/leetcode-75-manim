"""
238. Product of Array Except Self -- LeetCode 75 Manim video (Batch 1, seq 7).

Render a draft (720p) from the folder containing this file:
    manim -qm 07-lc238_product_of_array_except_self.py ProductExceptSelfVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 07-lc238_product_of_array_except_self.py ProductExceptSelfVideo

No LaTeX and no voiceover/TTS in the scene: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (including Windows). The voiced final muxes the Aria placeholder
segments from narration_segments_placeholder/ onto this render; see
lc238_narration_script.md.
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
BLUE = "#4DA3FF"    # left / prefix
ORANGE = "#FF9F43"  # right / suffix
GREEN = "#3DDC84"   # result
YELLOW = "#FFD166"  # accent / highlight

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.92
STEP = 1.32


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


def num_chip(value, color, size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.14, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    label = txt(str(value), size=36 if len(str(value)) < 3 else 30,
                weight=BOLD, font=MONO)
    label.move_to(box.get_center())
    return VGroup(box, label)


def empty_slot(size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.14, width=size, height=size,
        stroke_color=MUTED, stroke_width=2, stroke_opacity=0.4,
        fill_opacity=0,
    )
    q = txt("?", size=34, color=MUTED, weight=BOLD, font=MONO)
    q.move_to(box.get_center())
    return VGroup(box, q)


def make_row(label, values, color, y, x0):
    chips = VGroup()
    for k, v in enumerate(values):
        c = num_chip(v, color)
        c.move_to([x0 + k * STEP, y, 0])
        chips.add(c)
    lab = txt(label, size=29, color=color, weight=BOLD, font=MONO)
    lab.next_to(chips, LEFT, buff=0.45)
    return VGroup(lab, chips), chips


def var_pill(name, value, color):
    lab = txt(f"{name} = {value}", size=30, color=color, weight=BOLD,
              font=MONO)
    box = panel(max(2.35, lab.width + 0.55), 0.78)
    box.set_stroke(color, width=3)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


class ProductExceptSelfVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.intuition_scene()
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

    def ring(self, mob, color=YELLOW):
        return SurroundingRectangle(mob, color=color, buff=0.08,
                                    stroke_width=5, corner_radius=0.18)

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        self.mark("title_start")
        badge = txt("LEETCODE 75   •   MEDIUM   •   ARRAYS",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("238.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Product of Array Except Self", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Every answer skips itself — and division is banned.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.2, 2.3).move_to([0, -0.1, 0])
        nums = VGroup(*[num_chip(v, BLUE, 0.72) for v in [1, 2, 3, 4]]
                      ).arrange(RIGHT, buff=0.14)
        res = VGroup(*[num_chip(v, GREEN, 0.72) for v in [24, 12, 8, 6]]
                     ).arrange(RIGHT, buff=0.14)
        arrow = Arrow(LEFT * 0.4, RIGHT * 0.4, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(nums, arrow, res).arrange(RIGHT, buff=0.5)
        example.move_to(card.get_center() + UP * 0.3)
        labels = VGroup(
            txt("nums = [1, 2, 3, 4]", size=24, color=BLUE, font=MONO),
            txt("return [24, 12, 8, 6]", size=24, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.6)
        labels.move_to(card.get_center() + DOWN * 0.68)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("For each position, multiply together all the others.")
        self.wait(1.8)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in nums],
                              lag_ratio=0.15, run_time=0.8),
                  FadeIn(arrow))
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(labels, shift=UP * 0.1))
        self.say("First slot: 2 × 3 × 4 = 24. It never uses its own 1.")
        self.wait(2.4)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("answer[i] = product of every element except nums[i].",
                size=29),
            txt("No division allowed — so total ÷ nums[i] is out.",
                size=29),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.5, -2.15, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Division would also explode on a zero. We need another way.")
        self.wait(2.6)
        self.mark("title_end")
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- (2) intuition -----------------------------------------------------
    def intuition_scene(self):
        self.mark("intuition_start")
        head = header("THE IDEA", "Left product times right product")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        row, chips = make_row("nums", [1, 2, 3, 4], BLUE, 1.45, -1.98)
        self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.7)
        self.say("Zoom into index 2, the 3. Split the rest into two sides.")
        self.wait(1.7)

        # Recolour: left blue, self yellow, right orange.
        left_chips = VGroup(num_chip(1, BLUE), num_chip(2, BLUE))
        left_chips[0].move_to(chips[0].get_center())
        left_chips[1].move_to(chips[1].get_center())
        self_chip = num_chip(3, YELLOW)
        self_chip.move_to(chips[2].get_center())
        right_chip = num_chip(4, ORANGE)
        right_chip.move_to(chips[3].get_center())
        self.play(FadeTransform(chips[0], left_chips[0]),
                  FadeTransform(chips[1], left_chips[1]),
                  FadeTransform(chips[2], self_chip),
                  FadeTransform(chips[3], right_chip), run_time=0.7)
        cross = VGroup(
            Line(UP * 0.32 + LEFT * 0.32, DOWN * 0.32 + RIGHT * 0.32,
                 color=YELLOW, stroke_width=6),
            Line(UP * 0.32 + RIGHT * 0.32, DOWN * 0.32 + LEFT * 0.32,
                 color=YELLOW, stroke_width=6),
        ).move_to(self_chip.get_center())
        lab_l = txt("left", size=25, color=BLUE, weight=BOLD)
        lab_l.move_to([-1.32, 0.72, 0])
        lab_s = txt("skip", size=25, color=YELLOW, weight=BOLD)
        lab_s.move_to([0.66, 0.72, 0])
        lab_r = txt("right", size=25, color=ORANGE, weight=BOLD)
        lab_r.move_to([1.98, 0.72, 0])
        self.play(Create(cross), FadeIn(lab_l), FadeIn(lab_s), FadeIn(lab_r),
                  run_time=0.7)
        self.wait(1.3)

        left_box = panel(3.3, 1.15)
        left_box.set_stroke(BLUE, width=3)
        left_txt = txt("left = 1 × 2 = 2", size=31, color=BLUE,
                       weight=BOLD, font=MONO)
        left_grp = VGroup(left_box, left_txt)
        left_txt.move_to(left_box.get_center())
        left_grp.move_to([-2.6, -0.15, 0])
        right_box = panel(3.3, 1.15)
        right_box.set_stroke(ORANGE, width=3)
        right_txt = txt("right = 4", size=31, color=ORANGE, weight=BOLD,
                        font=MONO)
        right_grp = VGroup(right_box, right_txt)
        right_txt.move_to(right_box.get_center())
        right_grp.move_to([2.6, -0.15, 0])
        times = txt("×", size=44, color=YELLOW, weight=BOLD)
        times.move_to([0, -0.15, 0])

        # Copies fly down into the two boxes.
        fly_l = VGroup(num_chip(1, BLUE, 0.55), num_chip(2, BLUE, 0.55))
        fly_l[0].move_to(chips[0].get_center())
        fly_l[1].move_to(chips[1].get_center())
        fly_r = num_chip(4, ORANGE, 0.55)
        fly_r.move_to(chips[3].get_center())
        self.add(fly_l, fly_r)
        self.play(fly_l.animate(path_arc=0.6).move_to(left_grp.get_center()),
                  fly_r.animate(path_arc=-0.6).move_to(right_grp.get_center()),
                  FadeIn(left_box), FadeIn(right_box), run_time=1.1)
        self.play(FadeOut(fly_l), FadeOut(fly_r),
                  FadeIn(left_txt), FadeIn(right_txt), FadeIn(times),
                  run_time=0.55)
        self.say("Left side multiplies to 2; right side is just 4.")
        self.wait(1.9)

        answer = txt("answer[2] = 2 × 4 = 8", size=38, color=GREEN,
                     weight=BOLD, font=MONO)
        answer.move_to([0, -1.55, 0])
        self.play(FadeIn(answer, shift=UP * 0.15), run_time=0.65)
        self.say("Multiply the two sides. That works at every index.")
        self.wait(2.1)
        plan = txt("Two passes: store left products, then fold in right products.",
                   size=28, color=MUTED)
        plan.move_to([0, -2.35, 0])
        self.play(FadeIn(plan, shift=UP * 0.12), run_time=0.55)
        self.wait(1.9)
        self.mark("intuition_end")
        self.clear(head, row, left_chips, self_chip, right_chip, cross,
                   lab_l, lab_s, lab_r, left_grp, right_grp, times,
                   answer, plan)

    # -- (3) main animation ------------------------------------------------
    def main_scene(self):
        self.mark("main_start")
        head = header("PASS 1 + PASS 2", "Build lefts, then fold in rights")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        x0 = -1.98
        nums_row, nums = make_row("nums", [1, 2, 3, 4], BLUE, 1.5, x0)
        slots = VGroup()
        for k in range(4):
            s = empty_slot()
            s.move_to([x0 + k * STEP, 0.15, 0])
            slots.add(s)
        res_lab = txt("result", size=29, color=GREEN, weight=BOLD, font=MONO)
        res_lab.next_to(slots, LEFT, buff=0.45)
        idx_lab = VGroup(*[txt(f"i={k}", size=23, color=MUTED, font=MONO)
                           for k in range(4)])
        for k, lab in enumerate(idx_lab):
            lab.move_to([x0 + k * STEP, 2.25, 0])
        self.play(FadeIn(nums_row, shift=RIGHT * 0.2), FadeIn(idx_lab),
                  FadeIn(slots), FadeIn(res_lab), run_time=0.75)
        self.say("Pass 1 goes left to right, carrying a running product.")
        self.wait(1.8)

        status = txt("", size=30, color=INK, font=MONO)
        status.move_to([0.2, -1.25, 0])

        def set_status(text, color=INK):
            nonlocal status
            new = txt(text, size=30, color=color, font=MONO)
            new.move_to([0.2, -1.25, 0])
            if status.text == "":
                self.play(FadeIn(new), run_time=0.4)
            else:
                self.play(FadeTransform(status, new), run_time=0.4)
            status = new

        pill = var_pill("left", 1, BLUE)
        pill.move_to([4.55, 0.85, 0])
        self.play(FadeIn(pill, shift=LEFT * 0.15), run_time=0.55)
        set_status("left starts at 1 (nothing left of index 0)", BLUE)
        self.wait(1.8)

        values = [1, 2, 3, 4]
        lefts = [1, 1, 2, 6]
        result_chips = VGroup()
        left = 1
        for i in range(4):
            ring = self.ring(slots[i], BLUE)
            self.play(Create(ring), run_time=0.35)
            fly = num_chip(left, BLUE, 0.62)
            fly.move_to(pill.get_center())
            self.add(fly)
            target = num_chip(left, BLUE)
            target.move_to(slots[i].get_center())
            self.play(fly.animate(path_arc=0.7).move_to(slots[i].get_center()),
                      run_time=0.75)
            self.play(FadeTransform(VGroup(slots[i], fly), target),
                      FadeOut(ring), run_time=0.45)
            result_chips.add(target)
            new_left = left * values[i]
            set_status(f"result[{i}] = {left};  left = {left} × {values[i]}"
                       f" = {new_left}", BLUE)
            ring_n = self.ring(nums[i], BLUE)
            self.play(Create(ring_n), run_time=0.3)
            new_pill = var_pill("left", new_left, BLUE)
            new_pill.move_to([4.55, 0.85, 0])
            self.play(FadeTransform(pill, new_pill), FadeOut(ring_n),
                      run_time=0.5)
            pill = new_pill
            left = new_left
            self.wait(0.5)

        self.say("Result now holds each left product: 1, 1, 2, 6.")
        self.wait(2.2)

        # Pass 2
        head2 = header("PASS 2", "Right to left, multiply in place")
        self.play(FadeTransform(head, head2), run_time=0.55)
        head = head2
        right_pill = var_pill("right", 1, ORANGE)
        right_pill.move_to(pill.get_center())
        self.play(FadeTransform(pill, right_pill), run_time=0.55)
        pill = right_pill
        set_status("right starts at 1 (nothing right of index 3)", ORANGE)
        self.say("Pass 2 walks backwards, carrying the right product.")
        self.wait(2.0)

        current = list(lefts)
        right = 1
        for i in range(3, -1, -1):
            old = current[i]
            new_val = old * right
            ring = self.ring(result_chips[i], ORANGE)
            self.play(Create(ring), run_time=0.35)
            fly = num_chip(right, ORANGE, 0.62)
            fly.move_to(pill.get_center())
            self.add(fly)
            self.play(fly.animate(path_arc=-0.7).move_to(
                result_chips[i].get_center()), run_time=0.75)
            target = num_chip(new_val, GREEN)
            target.move_to(result_chips[i].get_center())
            self.play(FadeTransform(VGroup(result_chips[i], fly), target),
                      FadeOut(ring), run_time=0.45)
            result_chips[i] = target
            current[i] = new_val
            new_right = right * values[i]
            set_status(f"result[{i}] = {old} × {right} = {new_val};"
                       f"  right = {right} × {values[i]} = {new_right}",
                       ORANGE)
            ring_n = self.ring(nums[i], ORANGE)
            self.play(Create(ring_n), run_time=0.3)
            new_pill = var_pill("right", new_right, ORANGE)
            new_pill.move_to([4.55, 0.85, 0])
            self.play(FadeTransform(pill, new_pill), FadeOut(ring_n),
                      run_time=0.5)
            pill = new_pill
            right = new_right
            self.wait(0.5)

        done = txt("Done: [24, 12, 8, 6] — no division anywhere.",
                   size=33, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([0.2, -2.15, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("Each cell combined its left and right products.")
        self.wait(2.6)
        self.mark("main_end")
        self.clear(head, nums_row, idx_lab, slots, res_lab, result_chips,
                   pill, status, done)

    # -- (4) edge case: a zero ---------------------------------------------
    def edge_scene(self):
        self.mark("edge_start")
        head = header("EDGE CASE", "A zero in the array")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        x0 = -2.64
        values = [-1, 1, 0, -3, 3]
        nums_row, nums = make_row("nums", values, BLUE, 1.5, x0)
        slots = VGroup()
        for k in range(5):
            s = empty_slot()
            s.move_to([x0 + k * STEP, 0.15, 0])
            slots.add(s)
        res_lab = txt("result", size=29, color=GREEN, weight=BOLD, font=MONO)
        res_lab.next_to(slots, LEFT, buff=0.45)
        self.play(FadeIn(nums_row, shift=RIGHT * 0.2), FadeIn(slots),
                  FadeIn(res_lab), run_time=0.75)
        self.say("Total divided by nums[i] would divide by zero here.")
        self.wait(1.7)
        zero_ring = self.ring(nums[2], YELLOW)
        self.play(Create(zero_ring), run_time=0.45)
        self.say("Watch only the zero's own slot escape the zero.")
        self.wait(1.5)

        status = txt("pass 1: left products", size=29, color=BLUE,
                     weight=BOLD, font=MONO)
        status.move_to([0, -1.05, 0])
        self.play(FadeIn(status), run_time=0.45)

        lefts = [1, -1, -1, 0, 0]
        result_chips = VGroup()
        for i, v in enumerate(lefts):
            c = num_chip(v, BLUE)
            c.move_to(slots[i].get_center())
            c.shift(UP * 0.62)
            result_chips.add(c)
        self.play(LaggedStart(
            *[c.animate(path_arc=-0.4).move_to(slots[i].get_center())
              for i, c in enumerate(result_chips)],
            lag_ratio=0.22, run_time=1.8), FadeOut(slots))
        self.wait(1.6)

        new_status = txt("pass 2: fold in right products", size=29,
                         color=ORANGE, weight=BOLD, font=MONO)
        new_status.move_to(status.get_center())
        self.play(FadeTransform(status, new_status), run_time=0.45)
        status = new_status
        finals = [0, 0, 9, 0, 0]
        for i in range(4, -1, -1):
            target = num_chip(finals[i], GREEN if i == 2 else MUTED)
            target.move_to(result_chips[i].get_center())
            ring = self.ring(result_chips[i],
                             GREEN if i == 2 else ORANGE)
            self.play(Create(ring), run_time=0.28)
            self.play(FadeTransform(result_chips[i], target),
                      FadeOut(ring), run_time=0.45)
            result_chips[i] = target
            self.wait(0.35)

        eq = txt("zero's slot: (-1 × 1) × (-3 × 3) = 9",
                 size=32, color=GREEN, weight=BOLD, font=MONO)
        eq.move_to([0, -1.85, 0])
        self.play(FadeIn(eq, shift=UP * 0.15), FadeOut(zero_ring),
                  run_time=0.6)
        self.say("Every other slot includes the zero, so it becomes zero.")
        self.wait(2.1)
        done = txt("Result: [0, 0, 9, 0, 0]", size=33, color=GREEN,
                   weight=BOLD, font=MONO)
        done.move_to([0, -2.5, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.55)
        self.wait(1.9)
        self.mark("edge_end")
        self.clear(head, nums_row, res_lab, result_chips, status, eq, done)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("code_start")
        head = header("THE SOLUTION", "Two loops, one array")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(11.4, 4.55).move_to([0, -0.45, 0])
        lines_spec = [
            ("def productExceptSelf(nums):", YELLOW, 0),
            ("result = [1] * len(nums)", INK, 1),
            ("left = 1", BLUE, 1),
            ("for i, x in enumerate(nums):", BLUE, 1),
            ("result[i] = left", BLUE, 2),
            ("left *= x", BLUE, 2),
            ("right = 1", ORANGE, 1),
            ("for i in range(len(nums) - 1, -1, -1):", ORANGE, 1),
            ("result[i] *= right", GREEN, 2),
            ("right *= nums[i]", ORANGE, 2),
            ("return result", INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 2.0
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.41, 0])
            line.shift(RIGHT * (-4.35 + indent * 0.5 + line.width / 2))
            lines.add(line)

        self.play(FadeIn(card), run_time=0.5)
        self.say("The code is exactly the two passes you just watched.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.2))
        self.wait(1.2)

        ring = SurroundingRectangle(VGroup(lines[2], lines[3], lines[4],
                                           lines[5]),
                                    color=BLUE, buff=0.03, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(Create(ring), run_time=0.55)
        self.say("First loop stores the left product, then grows it.")
        self.wait(2.3)

        ring2 = SurroundingRectangle(VGroup(lines[6], lines[7], lines[8],
                                            lines[9]),
                                     color=ORANGE, buff=0.03,
                                     stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, ring2), run_time=0.55)
        self.say("Second loop multiplies in the right product, in place.")
        self.wait(2.3)

        ring3 = SurroundingRectangle(lines[8], color=GREEN, buff=0.03,
                                     stroke_width=4, corner_radius=0.1)
        self.play(FadeTransform(ring2, ring3), run_time=0.5)
        self.say("That one line is left times right — the whole idea.")
        self.wait(2.6)
        self.play(FadeOut(ring3), run_time=0.4)
        self.mark("code_end")
        self.clear(head, card, lines)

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
                              "two passes over the array", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "besides the output array itself", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Two linear passes: big O of n time.")
        self.wait(2.0)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Only two running products, so constant extra space.")
        self.wait(2.4)

        pattern = VGroup(*[num_chip(v, GREEN, 0.68)
                           for v in [24, 12, 8, 6]]
                         ).arrange(RIGHT, buff=0.14)
        recap = txt("Left product times right product;\nnever divide.",
                    size=29, color=GREEN, weight=BOLD)
        recap.next_to(pattern, RIGHT, buff=0.55)
        VGroup(pattern, recap).move_to([0, -1.25, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Left times right, and never divide.")
        self.wait(2.8)

        end = txt("238. Product of Array Except Self — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.mark("wrap_end")
        self.clear(head, time_card, space_card, pattern, recap, end,
                   run_time=0.9)
        self.wait(0.4)
