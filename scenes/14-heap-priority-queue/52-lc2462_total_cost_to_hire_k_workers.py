"""
2462. Total Cost to Hire K Workers -- LeetCode 75, Batch 5 (Heap), seq 52.

Render a draft (720p) from the folder containing this file:
    manim -qm 52-lc2462_total_cost_to_hire_k_workers.py TotalCostToHireKWorkersVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 52-lc2462_total_cost_to_hire_k_workers.py TotalCostToHireKWorkersVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2462_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""

import heapq
import os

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
RED = "#FF6B6B"
SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"


def total_cost(costs, k, candidates):
    """Two min-heaps guard the two ends; hire the cheaper top (ties go
    left), then refill that side while the pointers have not crossed."""
    n = len(costs)
    left = costs[:candidates]
    heapq.heapify(left)
    # max(...) stops the right window double-counting workers the left
    # window already holds when the windows overlap.
    right = costs[max(candidates, n - candidates):]
    heapq.heapify(right)
    i, j = candidates, n - candidates - 1  # next refill index per side
    total = 0
    for _ in range(k):
        if right and (not left or right[0] < left[0]):
            total += heapq.heappop(right)
            if i <= j:
                heapq.heappush(right, costs[j])
                j -= 1
        else:  # left wins ties
            total += heapq.heappop(left)
            if i <= j:
                heapq.heappush(left, costs[i])
                i += 1
    return total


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


def chip(value, color, size=0.62):
    box = RoundedRectangle(corner_radius=0.12, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > size - 0.08:
        lab.scale_to_fit_width(size - 0.08)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def pair_card(a, b, width=1.72):
    """One index as a card: nums1 (blue, feeds the sum) over nums2 (orange,
    feeds the minimum)."""
    box = RoundedRectangle(corner_radius=0.14, width=width, height=1.62,
                           stroke_color=PANEL_EDGE, stroke_width=2.5,
                           fill_color=PANEL, fill_opacity=0.95)
    ta = txt(str(a), size=38, color=BLUE, weight=BOLD, font=MONO)
    tb = txt(str(b), size=38, color=ORANGE, weight=BOLD, font=MONO)
    div = Line(LEFT * (width / 2 - 0.18), RIGHT * (width / 2 - 0.18),
               color=PANEL_EDGE, stroke_width=2)
    ta.move_to([0, 0.42, 0])
    div.move_to([0, 0.0, 0])
    tb.move_to([0, -0.42, 0])
    return VGroup(box, ta, div, tb)


def code_card(lines_spec, width=11.6, height=4.3, size=25):
    card = panel(width, height).move_to([0, -0.25, 0])
    lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.45
    step = (height - 0.8) / max(len(lines_spec) - 1, 1)
    for k, (s, color, indent) in enumerate(lines_spec):
        line = txt(s, size=size, color=color, font=MONO)
        if line.width > width - 1.0:
            line.scale_to_fit_width(width - 1.0)
        line.move_to([0, top_y - k * step, 0])
        line.shift(RIGHT * (-(width / 2 - 0.45) + indent * 0.45
                            + line.width / 2))
        lines.add(line)
    return card, lines


def cost_card(title, big, note, color):
    card = panel(5.55, 2.25)
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=42, weight=BOLD),
                   note_t).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)


class BaseVideo(Scene):
    def mark(self, label):
        if os.environ.get("LC_MARK"):
            print(f"MARK {label} {self.time:.2f}", flush=True)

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

    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=54, weight=BOLD)
        if title.width > 10.5:
            title.scale_to_fit_width(10.5)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=31, color=MUTED)
        if hook.width > 12.2:
            hook.scale_to_fit_width(12.2)
        hook.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        return badge, title_row, hook

    def wrap_up(self, end_text, recap_text, row_values, row_colors,
                time_big, time_note, space_big, space_note, caption):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", time_big, time_note, BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", space_big, space_note, ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say(caption)
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.4, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([2.7, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)




# Our own example: hire k = 3, seeing candidates = 2 from each end.
COSTS = [3, 1, 6, 2, 5, 4]
K, CAND = 3, 2
CHIP_X = [-4.6, -2.76, -0.92, 0.92, 2.76, 4.6]
CHIP_Y = 1.45


def cost_row(colors=None):
    chips = []
    for idx, value in enumerate(COSTS):
        color = colors[idx] if colors else BLUE
        c = chip(value, color, 0.95)
        c.move_to([CHIP_X[idx], CHIP_Y, 0])
        chips.append(c)
    return chips


class TotalCostToHireKWorkersVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "2462. Total Cost to Hire K Workers — solved.",
            "Two heaps guard the two ends;\nrefill the side you hire from.",
            [1, 3, 2], [GREEN] * 3,
            "O(k log c)", "c = candidates; each hire pops/pushes once",
            "O(c)", "the two heaps hold at most 2c workers",
            "Each hire is a heap pop and push: log candidates.")

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   HEAP / PRIORITY QUEUE", "2462.",
            "Total Cost to Hire K Workers",
            "Each round, hire the cheapest of the first few and last few.")
        self.say("Hire k workers, but each round you may only look at a "
                 "few workers from each end.")
        self.wait(4.4)
        self.mark("02")
        chips = cost_row([BLUE, BLUE, MUTED, MUTED, ORANGE, ORANGE])
        for c in chips:  # title scene: row sits below the hook
            c.shift(DOWN * 1.1)
        front = SurroundingRectangle(VGroup(chips[0], chips[1]), color=BLUE,
                                     buff=0.14, stroke_width=3.5,
                                     corner_radius=0.16)
        back = SurroundingRectangle(VGroup(chips[4], chips[5]), color=ORANGE,
                                    buff=0.14, stroke_width=3.5,
                                    corner_radius=0.16)
        front_lab = txt("first 2", size=25, color=BLUE, weight=BOLD)
        front_lab.move_to([-3.68, -0.55, 0])
        back_lab = txt("last 2", size=25, color=ORANGE, weight=BOLD)
        back_lab.move_to([3.68, -0.55, 0])
        mid_lab = txt("locked out\n(for now)", size=24, color=MUTED)
        mid_lab.move_to([0, -0.62, 0])
        params = txt("k = 3 hires      candidates = 2 per end", size=29,
                     color=YELLOW, weight=BOLD, font=MONO)
        params.move_to([0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.1, run_time=0.9))
        self.play(Create(front), Create(back), FadeIn(front_lab),
                  FadeIn(back_lab), FadeIn(mid_lab), FadeIn(params),
                  run_time=0.8)
        self.say("Costs three, one, six, two, five, four. Only the blue "
                 "and orange ends are on offer.")
        self.wait(3.2)
        hires = [(1, "1st"), (0, "2nd"), (3, "3rd")]
        badges = []
        for idx, label in hires:
            ring = SurroundingRectangle(chips[idx], color=GREEN, buff=0.07,
                                        stroke_width=4, corner_radius=0.14)
            tag = txt(label, size=24, color=GREEN, weight=BOLD)
            tag.move_to([CHIP_X[idx], 1.04, 0])
            badges += [ring, tag]
            self.play(Create(ring), FadeIn(tag, shift=DOWN * 0.1),
                      run_time=0.5)
            self.wait(0.3)
        formula = txt("hire 1, then 3, then 2   →   total = 6", size=34,
                      color=GREEN, weight=BOLD, font=MONO)
        formula.move_to([0, -2.15, 0])
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.7)
        self.say("The hires turn out to be one, three, and two — total "
                 "six. Note two starts locked in the middle.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, VGroup(*chips), front, back,
                   front_lab, back_lab, mid_lab, params, VGroup(*badges),
                   formula)

    # -- (2)+(3) intuition + rounds ---------------------------------------
    def main_scene(self):
        head = header("THE IDEA", "A heap guarding each end")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        chips = cost_row([BLUE, BLUE, MUTED, MUTED, ORANGE, ORANGE])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in chips],
                              lag_ratio=0.08, run_time=0.8))
        why = txt("You cannot just sort everyone: the middle is locked "
                  "until an end opens up.", size=28, color=YELLOW,
                  weight=BOLD)
        if why.width > 12.2:
            why.scale_to_fit_width(12.2)
        why.move_to([0, 0.5, 0])
        self.play(FadeIn(why, shift=UP * 0.12), run_time=0.6)
        self.say("Sorting all six is not allowed — middle workers only "
                 "become candidates as ends are hired away.")
        self.wait(3.8)
        self.play(FadeOut(why), run_time=0.5)

        # Heap panels + total board.
        left_panel = panel(4.7, 2.6).move_to([-4.05, -1.35, 0])
        right_panel = panel(4.7, 2.6).move_to([4.05, -1.35, 0])
        left_title = txt("left heap (min on top)", size=24, color=BLUE,
                         weight=BOLD)
        left_title.move_to([-4.05, -0.42, 0])
        right_title = txt("right heap (min on top)", size=24, color=ORANGE,
                          weight=BOLD)
        right_title.move_to([4.05, -0.42, 0])
        total_panel = panel(2.9, 2.6).move_to([0, -1.35, 0])
        self.play(FadeIn(left_panel), FadeIn(right_panel),
                  FadeIn(left_title), FadeIn(right_title),
                  FadeIn(total_panel), run_time=0.6)

        total_board = [None]

        def set_total(total, note):
            grp = VGroup(txt("total", size=25, color=MUTED, weight=BOLD),
                         txt(str(total), size=52, color=GREEN, weight=BOLD,
                             font=MONO),
                         txt(note, size=22, color=MUTED)).arrange(
                             DOWN, buff=0.18)
            grp.move_to([0, -1.35, 0])
            if total_board[0] is None:
                self.play(FadeIn(grp, shift=UP * 0.12), run_time=0.5)
            else:
                self.play(FadeTransform(total_board[0], grp), run_time=0.5)
            total_board[0] = grp

        # Pointers i (next from front) and j (next from back), below row.
        def pointer(label, color, idx):
            tri = Triangle(color=color, fill_color=color,
                           fill_opacity=1).scale(0.15)
            tri.move_to([CHIP_X[idx], CHIP_Y - 0.78, 0])
            lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
            lab.next_to(tri, DOWN, buff=0.08)
            return VGroup(tri, lab)

        ptr_i = pointer("i", BLUE, 2)
        ptr_j = pointer("j", ORANGE, 3)

        # Heap state: list of (value, chip, row_index), sorted ascending.
        heaps = {"left": [], "right": []}
        slot_x = {"left": [-5.15, -4.05, -2.95],
                  "right": [2.95, 4.05, 5.15]}

        def heap_add(side, row_idx):
            value = COSTS[row_idx]
            color = BLUE if side == "left" else ORANGE
            c = chip(value, color, 0.8)
            c.move_to([CHIP_X[row_idx], CHIP_Y, 0])
            heaps[side].append((value, c, row_idx))
            heaps[side].sort(key=lambda t: t[0])
            self.play(FadeIn(c, scale=0.7), run_time=0.3)
            self.play(*[cc.animate.move_to([slot_x[side][pos], -1.6, 0])
                        for pos, (_, cc, _) in enumerate(heaps[side])],
                      run_time=0.65)
            return c

        def heap_pop_min(side):
            value, c, row_idx = heaps[side].pop(0)
            check = txt("✓ hired", size=23, color=GREEN, weight=BOLD)
            check.move_to([CHIP_X[row_idx], CHIP_Y + 0.8, 0])
            self.play(c.animate.move_to([0, -1.35, 0]).scale(0.7),
                      FadeIn(check, shift=DOWN * 0.1), run_time=0.65)
            self.play(FadeOut(c),
                      *[cc.animate.move_to([slot_x[side][pos], -1.6, 0])
                        for pos, (_, cc, _) in enumerate(heaps[side])],
                      run_time=0.5)
            return value, check

        self.mark("04")
        self.say("Load the ends into two min-heaps. Pointers i and j mark "
                 "the next worker waiting behind each end.")
        heap_add("left", 0)
        heap_add("left", 1)
        heap_add("right", 4)
        heap_add("right", 5)
        self.play(FadeIn(ptr_i, shift=UP * 0.12),
                  FadeIn(ptr_j, shift=UP * 0.12), run_time=0.5)
        set_total(0, "0 of 3 hired")
        self.wait(2.6)

        checks = []
        total = 0
        # Round 1: left min 1 beats right min 5; refill left with 6.
        self.mark("05")
        self.say("Round one: left top one beats right top five. "
                 "Hire one, refill the left from i: worker six.")
        value, check = heap_pop_min("left")
        checks.append(check)
        total += value
        set_total(total, "1 of 3 hired")
        heap_add("left", 2)
        new_i = pointer("i", BLUE, 3)
        self.play(FadeTransform(ptr_i, new_i), run_time=0.55)
        ptr_i = new_i
        self.wait(2.2)
        # Round 2: left min 3 beats 5; pointers meet, add 2 exactly once.
        self.say("Round two: three beats five. Hire three — now i and j "
                 "point at the same worker, two.")
        value, check = heap_pop_min("left")
        checks.append(check)
        total += value
        set_total(total, "2 of 3 hired")
        meet = txt("i meets j: add 2 once, never twice", size=26,
                   color=YELLOW, weight=BOLD)
        meet.move_to([-2.9, 0.42, 0])
        self.play(FadeIn(meet, shift=UP * 0.12), run_time=0.55)
        heap_add("left", 3)
        crossed = txt("pointers crossed — no refills", size=25,
                      color=MUTED, weight=BOLD)
        crossed.move_to([-2.9, 0.42, 0])
        self.play(FadeTransform(meet, crossed),
                  FadeOut(ptr_i), FadeOut(ptr_j), run_time=0.6)
        self.wait(2.4)
        # Round 3: left min 2 beats 5.
        self.mark("06")
        self.say("Round three: the rescued middle worker, two, beats "
                 "five. Hire two — total six, done.")
        value, check = heap_pop_min("left")
        checks.append(check)
        total += value
        set_total(total, "3 of 3 hired")
        self.wait(2.4)
        self.say("Workers six, five, and four stay in the heaps, "
                 "unhired. Each round only ever compared two heap tops.")
        self.wait(3.6)
        self.clear(head, VGroup(*chips), left_panel, right_panel,
                   left_title, right_title, total_panel, total_board[0],
                   crossed, VGroup(*checks),
                   VGroup(*[c for side in heaps.values()
                            for _, c, _ in side]))

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Overlap, ties, hiring everyone")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        rows = [
            ("windows overlap", BLUE,
             "If 2 × candidates ≥ n, everyone is a candidate — split\nthe array once; never put a worker in both heaps."),
            ("tie at the tops", ORANGE,
             "Equal cheapest costs: hire from the left first. The\nstrict < for the right heap encodes exactly that."),
            ("k = n", GREEN,
             "Hire everyone: pointers cross early, refills stop, and\nthe heaps simply drain in cheapest-first order."),
        ]
        groups = []
        captions = [
            "If the windows overlap, split once — no worker in both heaps.",
            "On a tie, the left heap wins; that is the problem's rule.",
            "Hiring everyone just drains both heaps cheapest-first.",
        ]
        for i, (label, color, note) in enumerate(rows):
            y = 1.35 - i * 1.55
            tag = txt(label, size=30, color=color, weight=BOLD, font=MONO)
            tag.move_to([-4.55, y, 0])
            body = txt(note, size=26, color=MUTED)
            if body.width > 8.2:
                body.scale_to_fit_width(8.2)
            body.move_to([1.8, y, 0])
            grp = VGroup(tag, body)
            groups.append(grp)
            self.play(FadeIn(grp, shift=RIGHT * 0.15), run_time=0.65)
            self.say(captions[i])
            self.wait(2.6)
        self.clear(head, *groups)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Heapify both ends, hire, refill")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def totalCost(costs, k, candidates):", YELLOW, 0),
            ("left = costs[:candidates]; heapify(left)", BLUE, 1),
            ("right = costs[max(candidates,", ORANGE, 1),
            ("              len(costs) - candidates):]", ORANGE, 1),
            ("heapify(right)", ORANGE, 1),
            ("i, j = candidates, len(costs) - candidates - 1", INK, 1),
            ("total = 0", INK, 1),
            ("for _ in range(k):", YELLOW, 1),
            ("if right and (not left or right[0] < left[0]):", ORANGE, 2),
            ("total += heappop(right)", ORANGE, 3),
            ("if i <= j: heappush(right, costs[j]); j -= 1", ORANGE, 3),
            ("else:  # left wins ties", BLUE, 2),
            ("total += heappop(left)", BLUE, 3),
            ("if i <= j: heappush(left, costs[i]); i += 1", BLUE, 3),
            ("return total", YELLOW, 1),
        ], height=4.9, size=22)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Heapify the first candidates and the last candidates — "
                 "the max guard prevents double-counting overlap.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.13, run_time=2.6))
        self.wait(1.4)
        setup_box = SurroundingRectangle(
            VGroup(lines[1], lines[2], lines[3], lines[4]), color=BLUE,
            buff=0.09, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(setup_box), run_time=0.55)
        self.wait(2.8)
        self.mark("09")
        hire_box = SurroundingRectangle(
            VGroup(lines[8], lines[9], lines[10]), color=ORANGE, buff=0.09,
            stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(setup_box, hire_box), run_time=0.55)
        self.say("Each round compares the two tops. Strictly cheaper on "
                 "the right hires right; otherwise left, so ties go left.")
        self.wait(3.6)
        refill_box = SurroundingRectangle(
            VGroup(lines[10], lines[13]), color=GREEN, buff=0.09,
            stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(hire_box, refill_box), run_time=0.55)
        self.say("Refill only the side you hired from, and only while "
                 "i has not passed j.")
        self.wait(3.2)
        self.play(FadeOut(refill_box), run_time=0.4)
        self.clear(head, card, lines)
