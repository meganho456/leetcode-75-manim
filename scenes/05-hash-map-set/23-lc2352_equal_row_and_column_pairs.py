"""
2352. Equal Row and Column Pairs -- LeetCode 75 Manim series, Batch 2.

Render a draft (720p) from the folder containing this file:
    manim -qm 23-lc2352_equal_row_and_column_pairs.py EqualRowColumnPairsVideo

Render the final at 1080p30:
    manim -qh --frame_rate 30 23-lc2352_equal_row_and_column_pairs.py EqualRowColumnPairsVideo

Self-contained: no LaTeX, Text only. English captions on every beat, so the
silent render still teaches; Kokoro af_heart narration is muxed on afterwards
(see lc2352_narration_script.md). Beat windows are padded to fixed lengths
so the 10 narration segments stay in sync.
"""

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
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

GRID = [[1, 1, 2], [1, 1, 2], [2, 2, 1]]
CELL = 0.92
STEP = 1.06
# Seconds per narration beat (segment duration + breathing room).
WINDOWS = [10.9, 10.8, 10.4, 10.2, 10.0, 9.0, 10.1, 10.5, 10.9, 11.7]


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def cell(value, color, size=CELL):
    box = RoundedRectangle(
        corner_radius=0.13, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.14,
    )
    num = txt(str(value), size=int(size * 44), weight=BOLD, font=MONO)
    num.move_to(box.get_center())
    return VGroup(box, num)


def make_grid(center, color=BLUE, size=CELL, step=STEP):
    """3x3 grid of cells; returns (VGroup, cells[r][c])."""
    cells = []
    group = VGroup()
    for r in range(3):
        row = []
        for c in range(3):
            cl = cell(GRID[r][c], color, size)
            cl.move_to([center[0] + (c - 1) * step,
                        center[1] + (1 - r) * step, 0])
            row.append(cl)
            group.add(cl)
        cells.append(row)
    return group, cells


def tuple_chip(values, color):
    label = "(" + ", ".join(str(v) for v in values) + ")"
    t = txt(label, size=30, color=color, weight=BOLD, font=MONO)
    box = RoundedRectangle(
        corner_radius=0.14, width=t.width + 0.55, height=0.78,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.14,
    )
    t.move_to(box.get_center())
    return VGroup(box, t)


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


class EqualRowColumnPairsVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.t_end = 0.6  # first narration segment starts at 0.6s
        self.beat = 0

        self.title_scene()       # 01
        self.example_scene()     # 02
        self.intuition_scene()   # 03
        self.main_scene()        # 04 counter, 05-07 columns, 08 duplicates
        self.code_scene()        # 09
        self.complexity_scene()  # 10

    # -- helpers ---------------------------------------------------------
    def say(self, text, run_time=0.45):
        new = caption_bar(text)
        if self.caption is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self.caption, new), run_time=run_time)
        self.caption = new

    def pad(self):
        """Hold until this narration beat's window ends."""
        self.t_end += WINDOWS[self.beat]
        self.beat += 1
        remaining = self.t_end - self.time
        if remaining > 0.05:
            self.wait(remaining)

    def clear(self, *groups, run_time=0.6):
        anims = [FadeOut(g, shift=UP * 0.2) for g in groups if g is not None]
        if self.caption is not None:
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def ring_around(self, cells, color=YELLOW):
        return SurroundingRectangle(VGroup(*cells), color=color, buff=0.09,
                                    stroke_width=5, corner_radius=0.16)

    # -- 01 title ---------------------------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   HASH MAP",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("2352.", size=38, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Equal Row and Column Pairs", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Count pairs where a full row equals a full column.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.9).move_to([0, -0.45, 0])
        grid, cells = make_grid([-3.6, -0.45], BLUE, 0.72, 0.84)
        row_ring = self.ring_around(cells[0], BLUE)
        col_ring = self.ring_around([cells[r][0] for r in range(3)], ORANGE)
        eq = txt("row = column: (1, 1, 2)", size=30,
                 color=GREEN, weight=BOLD, font=MONO)
        eq.move_to([2.2, -0.05, 0])
        ans = txt("answer: 5 pairs", size=32, color=GREEN, weight=BOLD,
                  font=MONO)
        ans.move_to([2.2, -0.95, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("A row and a column pair up when every entry matches in order.")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in grid],
                              lag_ratio=0.06, run_time=0.9))
        self.play(Create(row_ring), Create(col_ring), run_time=0.7)
        self.play(FadeIn(eq, shift=LEFT * 0.15), run_time=0.6)
        self.say("Columns are read top to bottom, rows left to right.")
        self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.6)
        self.pad()
        self.clear(badge, title_row, hook, card, grid, row_ring, col_ring,
                   eq, ans)

    # -- 02 example -------------------------------------------------------
    def example_scene(self):
        head = header("THE EXAMPLE", "One small grid, duplicate rows")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        grid, cells = make_grid([-2.6, 0.15], BLUE)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in grid],
                              lag_ratio=0.07, run_time=1.0))
        self.say("Here is our grid: three rows, three columns.")

        row_labels = VGroup()
        rings = []
        captions = ["Row 0: (1, 1, 2).",
                    "Row 1: (1, 1, 2) again — a duplicate.",
                    "Row 2: (2, 2, 1)."]
        for r in range(3):
            lab = txt(f"row {r}", size=26, color=BLUE, weight=BOLD, font=MONO)
            lab.next_to(cells[r][0], LEFT, buff=0.4)
            row_labels.add(lab)
            ring = self.ring_around(cells[r], BLUE)
            rings.append(ring)
            self.play(FadeIn(lab, shift=RIGHT * 0.15), Create(ring),
                      run_time=0.6)
            self.say(captions[r])
            self.wait(0.8)
            if r < 2:
                self.play(FadeOut(ring), run_time=0.35)

        note = txt("Duplicates count separately —\neach row can pair with a column.",
                   size=29, color=YELLOW, weight=BOLD)
        note.move_to([3.3, 0.35, 0])
        self.play(FadeIn(note, shift=LEFT * 0.15), run_time=0.7)
        self.say("Every matching row-column combination is its own pair.")
        self.pad()
        self.clear(head, grid, row_labels, rings[2], note)

    # -- 03 intuition -------------------------------------------------------
    def intuition_scene(self):
        head = header("THE IDEA", "Count rows once, look columns up")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        # Left: brute force crossed out
        left_card = panel(5.6, 3.3).move_to([-3.35, 0.1, 0])
        left_title = txt("compare everything", size=28, color=RED,
                         weight=BOLD)
        left_title.move_to([-3.35, 1.35, 0])
        pairs = VGroup()
        for r in range(3):
            for c in range(3):
                t = txt(f"r{r}·c{c}", size=24, color=MUTED, font=MONO)
                t.move_to([-4.6 + c * 1.25, 0.65 - r * 0.62, 0])
                pairs.add(t)
        cross = VGroup(
            Line([-5.7, 0.95, 0], [-1.0, -1.05, 0], color=RED,
                 stroke_width=6),
            Line([-5.7, -1.05, 0], [-1.0, 0.95, 0], color=RED,
                 stroke_width=6),
        )
        left_note = txt("9 comparisons here,\nn² in general", size=24,
                        color=MUTED)
        left_note.move_to([-3.35, -1.15, 0])

        # Right: counter plan
        right_card = panel(5.6, 3.3).move_to([3.35, 0.1, 0])
        right_title = txt("hash the rows", size=28, color=GREEN, weight=BOLD)
        right_title.move_to([3.35, 1.35, 0])
        steps = VGroup(
            txt("1. count each row tuple", size=27),
            txt("2. read each column tuple", size=27),
            txt("3. add its count from the map", size=27),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        steps.move_to([3.35, 0.15, 0])
        right_note = txt("duplicates handled by the count", size=24,
                         color=MUTED)
        right_note.move_to([3.35, -1.15, 0])

        self.say("Brute force compares every row with every column.")
        self.play(FadeIn(left_card), FadeIn(left_title), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.05,
                              run_time=0.9), FadeIn(left_note))
        self.wait(0.8)
        self.play(Create(cross[0]), Create(cross[1]), run_time=0.6)
        self.say("Instead, count the rows once in a hash map.")
        self.play(FadeIn(right_card), FadeIn(right_title), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.15) for s in steps],
                              lag_ratio=0.3, run_time=1.2),
                  FadeIn(right_note))
        self.say("Then each column is a single lookup.")
        self.pad()
        self.clear(head, left_card, left_title, pairs, cross, left_note,
                   right_card, right_title, steps, right_note)

    # -- 04-08 main ---------------------------------------------------------
    def main_scene(self):
        head = header("THE COUNT", "Rows into a counter, columns looked up")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        grid, cells = make_grid([-4.35, 0.25], BLUE)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in grid],
                              lag_ratio=0.05, run_time=0.8))

        # Counter panel on the right
        card = panel(4.9, 2.5).move_to([3.55, 1.05, 0])
        card_title = txt("row counter", size=27, color=YELLOW, weight=BOLD,
                         font=MONO)
        card_title.move_to([3.55, 1.95, 0])
        self.play(FadeIn(card), FadeIn(card_title), run_time=0.6)
        self.say("Hash each row as a tuple and count how often it appears.")

        entries = {}   # tuple -> [chip, count_text, count]
        entry_y = {0: 1.25, 1: 0.45}
        row_tuples = [(1, 1, 2), (1, 1, 2), (2, 2, 1)]
        for r, tup in enumerate(row_tuples):
            ring = self.ring_around(cells[r], BLUE)
            self.play(Create(ring), run_time=0.45)
            flying = tuple_chip(tup, BLUE)
            flying.move_to(VGroup(*cells[r]).get_center())
            self.add(flying)
            if tup not in entries:
                slot_y = entry_y[len(entries)]
                target = [2.85, slot_y, 0]
                self.play(flying.animate.move_to(target), FadeOut(ring),
                          run_time=0.85, path_arc=-0.35)
                count_t = txt("× 1", size=30, color=GREEN, weight=BOLD,
                              font=MONO)
                count_t.move_to([4.95, slot_y, 0])
                self.play(FadeIn(count_t, shift=LEFT * 0.12), run_time=0.4)
                entries[tup] = [flying, count_t, 1]
                self.say(f"Row {r} is {tup}: first time, count 1.")
            else:
                chip0, count_t, n = entries[tup]
                self.play(flying.animate.move_to(chip0.get_center()),
                          FadeOut(ring), run_time=0.85, path_arc=-0.35)
                self.remove(flying)
                new_count = txt(f"× {n + 1}", size=30, color=GREEN,
                                weight=BOLD, font=MONO)
                new_count.move_to(count_t.get_center())
                flash = SurroundingRectangle(chip0, color=YELLOW, buff=0.08,
                                             stroke_width=4,
                                             corner_radius=0.14)
                self.play(FadeTransform(count_t, new_count), Create(flash),
                          run_time=0.5)
                self.play(FadeOut(flash), run_time=0.35)
                entries[tup] = [chip0, new_count, n + 1]
                self.say(f"Row {r} is {tup} again: count rises to {n + 1}.")
            self.wait(0.55)

        total = txt("pairs = 0", size=36, color=GREEN, weight=BOLD, font=MONO)
        total.move_to([3.55, -1.15, 0])
        self.play(FadeIn(total, shift=UP * 0.15), run_time=0.6)
        self.say("Counter ready: (1, 1, 2) ×2 and (2, 2, 1) ×1.")
        self.pad()  # end of beat 04

        # 05-07: columns
        col_specs = [
            (0, (1, 1, 2), 2, 2,
             "Column 0, top to bottom: (1, 1, 2).",
             "The counter says 2 matching rows: pairs = 0 + 2 = 2."),
            (1, (1, 1, 2), 2, 4,
             "Column 1 is also (1, 1, 2).",
             "Add 2 more: pairs = 2 + 2 = 4."),
            (2, (2, 2, 1), 1, 5,
             "Column 2 reads (2, 2, 1).",
             "One matching row: pairs = 4 + 1 = 5."),
        ]
        for c, tup, add, new_total, cap1, cap2 in col_specs:
            col_cells = [cells[r][c] for r in range(3)]
            ring = self.ring_around(col_cells, ORANGE)
            lab = txt(f"col {c}", size=26, color=ORANGE, weight=BOLD,
                      font=MONO)
            lab.next_to(col_cells[0], UP, buff=0.32)
            self.play(Create(ring), FadeIn(lab, shift=DOWN * 0.12),
                      run_time=0.55)
            self.say(cap1)
            flying = tuple_chip(tup, ORANGE)
            flying.move_to(VGroup(*col_cells).get_center())
            self.add(flying)
            entry_chip = entries[tup][0]
            self.play(flying.animate.next_to(entry_chip, DOWN, buff=0.85),
                      run_time=0.9, path_arc=0.35)
            match_ring = SurroundingRectangle(
                VGroup(entry_chip, flying), color=GREEN, buff=0.12,
                stroke_width=4, corner_radius=0.14)
            self.play(Create(match_ring), run_time=0.5)
            self.say(cap2)
            new_t = txt(f"pairs = {new_total}", size=36, color=GREEN,
                        weight=BOLD, font=MONO)
            new_t.move_to(total.get_center())
            self.play(FadeTransform(total, new_t), run_time=0.5)
            total = new_t
            self.wait(0.7)
            self.play(FadeOut(ring), FadeOut(lab), FadeOut(flying),
                      FadeOut(match_ring), run_time=0.45)
            self.pad()  # end of beats 05, 06, 07

        # 08: duplicate emphasis
        col_ring = self.ring_around([cells[r][0] for r in range(3)], ORANGE)
        row_rings = [self.ring_around(cells[0], BLUE),
                     self.ring_around(cells[1], BLUE)]
        self.say("Why did one column add two? Look at the duplicate rows.")
        self.play(Create(col_ring), run_time=0.55)
        self.play(Create(row_rings[0]), Create(row_rings[1]), run_time=0.6)
        formula = txt("1 column × 2 identical rows = 2 pairs", size=30,
                      color=YELLOW, weight=BOLD, font=MONO)
        formula.move_to([1.6, -2.15, 0])
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.6)
        self.say("Each duplicate row pairs separately — the count captures that.")
        self.wait(1.0)
        answer = txt("answer: 5", size=38, color=GREEN, weight=BOLD,
                     font=MONO)
        answer.move_to([3.55, -1.15, 0])
        ring = SurroundingRectangle(answer, color=GREEN, buff=0.16,
                                    stroke_width=3.5, corner_radius=0.12)
        self.play(FadeTransform(total, answer), Create(ring), run_time=0.6)
        self.say("Five equal row-column pairs in total.")
        self.pad()  # end of beat 08
        self.clear(head, grid, card, card_title,
                   *[e[0] for e in entries.values()],
                   *[e[1] for e in entries.values()],
                   col_ring, row_rings[0], row_rings[1], formula,
                   answer, ring)

    # -- 09 code ------------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Counter plus column tuples")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(12.3, 3.9).move_to([0, 0.0, 0])
        lines_spec = [
            ("from collections import Counter", MUTED, 0),
            ("def equalPairs(grid):", YELLOW, 0),
            ("rows = Counter(tuple(r) for r in grid)", INK, 1),
            ("n = len(grid)", INK, 1),
            ("pairs = 0", INK, 1),
            ("for c in range(n):", INK, 1),
            ("col = tuple(grid[r][c] for r in range(n))", ORANGE, 2),
            ("pairs += rows[col]", GREEN, 2),
            ("return pairs", INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.6
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=25, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.42, 0])
            line.shift(RIGHT * (-5.15 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Count the row tuples, then build each column tuple.")
        self.play(
            LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                        lag_ratio=0.16, run_time=2.0)
        )
        ring = SurroundingRectangle(lines[2], color=BLUE, buff=0.12,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(Create(ring), run_time=0.5)
        self.say("Counter hashes every row, duplicates included.")
        self.wait(1.1)
        col_ring = SurroundingRectangle(lines[6], color=ORANGE, buff=0.12,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(ring, col_ring), run_time=0.55)
        self.say("grid[r][c] for fixed c reads the column top to bottom.")
        self.wait(1.1)
        add_ring = SurroundingRectangle(lines[7], color=GREEN, buff=0.12,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(col_ring, add_ring), run_time=0.55)
        self.say("rows[col] is exactly how many rows match this column.")
        self.pad()  # end of beat 09
        self.clear(head, card, lines, add_ring)

    # -- 10 complexity + recap ------------------------------------------------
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

        time_card = cost_card("TIME", "O(n²)",
                              "hash n rows and n columns", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n²)",
                               "the counter stores n row tuples", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Every cell is read a constant number of times: O(n²).")
        self.wait(1.2)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Storing n tuples of length n is also O(n²) space.")
        self.wait(1.2)

        recap = txt("Count rows once  •  Look up each column  •  Add the count",
                    size=29, color=GREEN, weight=BOLD)
        if recap.width > 12.2:
            recap.scale_to_fit_width(12.2)
        recap.move_to([0, -1.15, 0])
        self.play(FadeIn(recap, shift=UP * 0.15), run_time=0.7)
        self.say("That count-then-lookup pattern is the takeaway.")
        end = txt("2352. Equal Row and Column Pairs — solved.",
                  size=29, color=MUTED)
        end.move_to([0, -1.95, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.pad()
        self.clear(head, time_card, space_card, recap, end, run_time=0.9)
        self.wait(0.4)
