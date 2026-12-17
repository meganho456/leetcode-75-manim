"""
1161. Maximum Level Sum of a Binary Tree -- LeetCode 75, Batch 4 (Trees),
seq 40.

Render a draft (720p) from the folder containing this file:
    manim -qm 40-lc1161_maximum_level_sum.py MaximumLevelSumVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 40-lc1161_maximum_level_sum.py MaximumLevelSumVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1161_narration_script.md onto this render. That voice
is not Megan's voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, DashedLine, FadeIn,
    FadeOut, FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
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
SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"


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
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > size - 0.12:
        lab.scale_to_fit_width(size - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def node(value, color=BLUE, radius=0.38):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > 2 * radius - 0.14:
        lab.scale_to_fit_width(2 * radius - 0.14)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def code_card(lines_spec, width=11.6, height=4.1, size=25, cy=-0.2):
    card = panel(width, height).move_to([0, cy, 0])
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
                   txt(big, size=46, weight=BOLD),
                   note_t).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)




# Our own example tree, level by level (left to right).
# Level sums: 5, 10, -2, 13 -> best is level 4 (levels count from 1).
LEVELS = [[5], [2, 8], [-6, -1, 4, 1], [7, 6]]
REL_X = [[0.0], [-1.6, 1.6], [-2.4, -0.8, 0.8, 2.4], [0.1, 1.5]]
EDGES = [((0, 0), (1, 0)), ((0, 0), (1, 1)),
         ((1, 0), (2, 0)), ((1, 0), (2, 1)),
         ((1, 1), (2, 2)), ((1, 1), (2, 3)),
         ((2, 2), (3, 0)), ((2, 2), (3, 1))]
LEVEL_SUMS = [sum(row) for row in LEVELS]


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

    def build_tree(self, cx, top_y, dy, radius=0.38):
        """Returns (nodes_by_level, edges_group, positions_by_level)."""
        pos = [[(cx + REL_X[l][i], top_y - l * dy)
                for i in range(len(LEVELS[l]))] for l in range(4)]
        nodes = []
        for l in range(4):
            row = []
            for i, v in enumerate(LEVELS[l]):
                nd = node(v, BLUE, radius)
                nd.move_to([pos[l][i][0], pos[l][i][1], 0])
                row.append(nd)
            nodes.append(row)
        edges = VGroup()
        for (l1, i1), (l2, i2) in EDGES:
            edges.add(Line([pos[l1][i1][0], pos[l1][i1][1] - radius, 0],
                           [pos[l2][i2][0], pos[l2][i2][1] + radius, 0],
                           color=MUTED, stroke_width=3))
        return nodes, edges, pos

    def wrap_up(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each node enters and leaves the queue once",
                              BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(w)",
                               "w = widest level held in the queue",
                               ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time — every node is queued exactly once.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.say("Space is the widest level sitting in the queue.")
        self.wait(2.6)
        row = VGroup(*[chip(v, GREEN if v == 13 else BLUE, 0.58)
                       for v in LEVEL_SUMS]).arrange(RIGHT, buff=0.12)
        row.move_to([-3.2, -1.35, 0])
        recap = txt("Sum each level; strictly greater\ntakes the lead.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=0.9),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt("1161. Maximum Level Sum — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end,
                   run_time=0.9)
        self.wait(0.4)


class MaximumLevelSumVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up()

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY TREE / BFS", "1161.",
            "Maximum Level Sum",
            "Add up every level of the tree. Which level wins?")
        self.say("Each level of the tree gets one total. Find the biggest.")
        nodes, edges, pos = self.build_tree(-1.9, 0.45, 0.88, radius=0.34)
        flat = [nd for row in nodes for nd in row]
        self.play(FadeIn(edges), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in flat],
                              lag_ratio=0.07, run_time=1.0))
        self.wait(1.4)
        self.mark("02")
        # Per-level sum chips on the right, aligned with the rows.
        sum_rows = []
        for l in range(4):
            lab = txt(f"L{l + 1}", size=24, color=MUTED, weight=BOLD,
                      font=MONO)
            lab.move_to([3.15, 0.55 - l * 0.8, 0])
            c = chip(LEVEL_SUMS[l],
                     GREEN if LEVEL_SUMS[l] == max(LEVEL_SUMS) else BLUE,
                     0.6)
            c.move_to([4.05, 0.55 - l * 0.8, 0])
            sum_rows.append(VGroup(lab, c))
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.15)
                                for r in sum_rows],
                              lag_ratio=0.18, run_time=1.1))
        self.say("Levels count from one at the root: sums 5, 10, -2, 13.")
        best_ring = SurroundingRectangle(sum_rows[3][1], color=GREEN,
                                         buff=0.09, stroke_width=4.5,
                                         corner_radius=0.14)
        ans = txt("answer: level 4", size=30, color=GREEN, weight=BOLD)
        ans.move_to([4.35, -2.55, 0])
        self.play(Create(best_ring), FadeIn(ans, shift=UP * 0.12),
                  run_time=0.7)
        self.wait(3.2)
        note = txt("Careful: answer is the LEVEL, not the sum.",
                   size=26, color=YELLOW, weight=BOLD)
        note.move_to([-2.2, -2.62, 0])
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(2.8)
        self.clear(badge, title_row, hook, edges, VGroup(*flat),
                   VGroup(*sum_rows), best_ring, ans, note)

    # -- (2)+(3) intuition + BFS animation --------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "BFS: sum a level, compare, move down")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cx, top_y, dy = -2.0, 1.72, 1.0
        nodes, edges, pos = self.build_tree(cx, top_y, dy)
        bands, band_labels = [], []
        for l in range(4):
            band = RoundedRectangle(
                corner_radius=0.16, width=6.3, height=0.92,
                stroke_color=PANEL_EDGE, stroke_width=2,
                fill_color=PANEL, fill_opacity=0.45)
            band.move_to([cx, top_y - l * dy, 0])
            bands.append(band)
            lab = txt(f"L{l + 1}", size=24, color=MUTED, weight=BOLD,
                      font=MONO)
            lab.move_to([cx - 3.55, top_y - l * dy, 0])
            band_labels.append(lab)
        flat = [nd for row in nodes for nd in row]
        self.play(FadeIn(VGroup(*bands)), FadeIn(VGroup(*band_labels)),
                  FadeIn(edges), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in flat],
                              lag_ratio=0.06, run_time=0.9))
        # Sum-bar panel on the right. Zero line at x = 3.85.
        panel_box = panel(3.9, 3.9).move_to([4.2, 0.28, 0])
        panel_title = txt("level sums", size=25, color=GREEN, weight=BOLD)
        panel_title.move_to([4.2, 1.85, 0])
        zero_x = 3.85
        zero_line = Line([zero_x, 1.45, 0], [zero_x, -0.85, 0],
                         color=MUTED, stroke_width=2)
        row_labels = []
        for l in range(4):
            lab = txt(f"L{l + 1}", size=22, color=MUTED, font=MONO)
            lab.move_to([2.58, 1.15 - l * 0.62, 0])
            row_labels.append(lab)
        best_text = txt("best: —", size=27, color=YELLOW, weight=BOLD,
                        font=MONO)
        best_text.move_to([4.2, -1.28, 0])
        self.play(FadeIn(panel_box), FadeIn(panel_title),
                  FadeIn(zero_line), FadeIn(VGroup(*row_labels)),
                  FadeIn(best_text), run_time=0.7)
        q_panel = panel(12.4, 0.82).move_to([0, -2.45, 0])
        q_label = txt("queue →", size=26, color=ORANGE, weight=BOLD,
                      font=MONO)
        q_label.move_to([-5.35, -2.45, 0])
        run_text = txt("running sum: 0", size=26, color=YELLOW,
                       weight=BOLD, font=MONO)
        run_text.move_to([4.2, -2.45, 0])
        self.play(FadeIn(q_panel), FadeIn(q_label), FadeIn(run_text),
                  run_time=0.6)
        self.say("Breadth-first search hands us one whole level at a time.")
        self.wait(3.0)

        queue_chips = []
        bars = []
        best = [None, None]  # level (1-based), sum

        def set_queue(values):
            nonlocal queue_chips
            new = []
            for i, v in enumerate(values):
                c = chip(v, ORANGE, 0.54)
                c.move_to([-4.1 + i * 0.72, -2.45, 0])
                new.append(c)
            anims = [FadeOut(c) for c in queue_chips]
            anims += [FadeIn(c, shift=UP * 0.1) for c in new]
            if anims:
                self.play(*anims, run_time=0.55)
            queue_chips = new

        def process_level(l, caption, extra_wait=1.2):
            nonlocal best_text, run_text
            self.say(caption)
            self.play(bands[l].animate.set_stroke(ORANGE, width=4)
                      .set_fill(ORANGE, opacity=0.10),
                      band_labels[l].animate.set_color(ORANGE),
                      run_time=0.5)
            set_queue(LEVELS[l])
            self.wait(0.8)
            running = 0
            for i, nd in enumerate(nodes[l]):
                running += LEVELS[l][i]
                ring = SurroundingRectangle(nd, color=YELLOW, buff=0.08,
                                            stroke_width=4.5,
                                            corner_radius=0.14)
                new_run = txt(f"running sum: {running}", size=26,
                              color=YELLOW, weight=BOLD, font=MONO)
                new_run.move_to([4.2, -2.45, 0])
                self.play(Create(ring),
                          queue_chips[i].animate.set_opacity(0.35),
                          FadeOut(run_text), FadeIn(new_run), run_time=0.45)
                run_text = new_run
                self.wait(0.5)
                self.play(FadeOut(ring), run_time=0.28)
            total = LEVEL_SUMS[l]
            scale = 0.115
            width = max(abs(total) * scale, 0.06)
            color = GREEN if total >= 0 else ORANGE
            bar = RoundedRectangle(corner_radius=0.06, width=width,
                                   height=0.34, stroke_color=color,
                                   stroke_width=2, fill_color=color,
                                   fill_opacity=0.75)
            bar_y = 1.15 - l * 0.62
            if total >= 0:
                bar.move_to([zero_x + width / 2, bar_y, 0])
                sum_lab = txt(str(total), size=24, color=color,
                              weight=BOLD, font=MONO)
                sum_lab.move_to([zero_x + width + 0.32, bar_y, 0])
            else:
                bar.move_to([zero_x - width / 2, bar_y, 0])
                sum_lab = txt(str(total), size=24, color=color,
                              weight=BOLD, font=MONO)
                sum_lab.move_to([zero_x - width - 0.38, bar_y, 0])
            bar_group = VGroup(bar, sum_lab)
            bars.append(bar_group)
            self.play(FadeIn(bar_group, shift=RIGHT * 0.12), run_time=0.6)
            if best[1] is None or total > best[1]:
                best[0], best[1] = l + 1, total
                new_best = txt(f"best: level {best[0]} (sum {best[1]})",
                               size=24, color=GREEN, weight=BOLD,
                               font=MONO)
                new_best.move_to([4.2, -1.28, 0])
                self.play(FadeOut(best_text), FadeIn(new_best), run_time=0.5)
                best_text = new_best
                self.say(f"Level {l + 1} takes the lead with {total}.")
            else:
                self.say(f"{total} does not beat {best[1]} — best stays "
                         f"level {best[0]}.")
            self.play(bands[l].animate.set_stroke(GREEN, width=2.5)
                      .set_fill(GREEN, opacity=0.07),
                      band_labels[l].animate.set_color(GREEN),
                      run_time=0.5)
            self.wait(extra_wait)

        self.mark("04")
        process_level(0, "Level 1: just the root, sum 5.", extra_wait=0.8)
        process_level(1, "Level 2: 2 plus 8 is 10.", extra_wait=1.4)
        self.mark("05")
        process_level(2, "Level 3: -6, -1, 4, 1 — watch the running "
                         "sum.", extra_wait=1.6)
        self.mark("06")
        process_level(3, "Level 4: 7 plus 6 is 13.", extra_wait=0.8)
        self.say("Answer: level 4 — counted from one at the root.")
        best_ring = SurroundingRectangle(bars[3], color=GREEN, buff=0.1,
                                         stroke_width=4.5,
                                         corner_radius=0.12)
        self.play(Create(best_ring), run_time=0.55)
        self.wait(3.0)
        set_queue([])
        self.wait(1.6)
        self.clear(head, VGroup(*bands), VGroup(*band_labels), edges,
                   VGroup(*flat), panel_box, panel_title, zero_line,
                   VGroup(*row_labels), VGroup(*bars), best_text, q_panel,
                   q_label, run_text, best_ring)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Single, all-negative, ties")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        single = node(-4, BLUE, 0.38)
        single.move_to([-3.6, 1.3, 0])
        s_out = txt("→  level 1", size=30, color=GREEN, weight=BOLD,
                    font=MONO)
        s_out.next_to(single, RIGHT, buff=0.7)
        s_note = txt("only one level exists, even if negative", size=25,
                     color=MUTED)
        s_note.next_to(s_out, RIGHT, buff=0.7)
        self.play(FadeIn(single, shift=UP * 0.12), FadeIn(s_out),
                  FadeIn(s_note), run_time=0.8)
        self.say("Single node: level one, whatever its value.")
        self.wait(2.8)

        neg = txt("levels:  -5   |   -2, -9", size=29, color=BLUE,
                  weight=BOLD, font=MONO)
        neg.move_to([-3.5, 0.15, 0])
        n_out = txt("sums -5, -11  →  level 1", size=28, color=GREEN,
                    weight=BOLD, font=MONO)
        n_out.move_to([3.2, 0.15, 0])
        n_note = txt("all-negative: pick the LEAST negative level — "
                     "never start best at 0", size=25, color=YELLOW)
        if n_note.width > 11.5:
            n_note.scale_to_fit_width(11.5)
        n_note.move_to([0, -0.5, 0])
        self.play(FadeIn(neg, shift=UP * 0.12), FadeIn(n_out),
                  run_time=0.8)
        self.say("All-negative: minus five still beats minus eleven.")
        self.wait(2.6)
        self.play(FadeIn(n_note, shift=UP * 0.12), run_time=0.5)
        self.wait(2.2)

        tie = txt("levels:  4   |   1, 3", size=29, color=BLUE,
                  weight=BOLD, font=MONO)
        tie.move_to([-3.5, -1.35, 0])
        t_out = txt("sums 4, 4  →  level 1", size=28, color=GREEN,
                    weight=BOLD, font=MONO)
        t_out.move_to([3.2, -1.35, 0])
        t_note = txt("tie: the SMALLEST level wins", size=25,
                     color=YELLOW, weight=BOLD)
        t_note.move_to([0, -2.05, 0])
        self.play(FadeIn(tie, shift=UP * 0.12), FadeIn(t_out),
                  run_time=0.8)
        self.say("A tie keeps the earlier, smaller level number.")
        self.wait(2.6)
        self.play(FadeIn(t_note, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.clear(head, single, s_out, s_note, neg, n_out, n_note,
                   tie, t_out, t_note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Strictly greater takes the lead")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def maxLevelSum(root):", YELLOW, 0),
            ("q = deque([root])", ORANGE, 1),
            ("level = 1; best_level = 1", INK, 1),
            ("best_sum = float('-inf')  # any sum wins", YELLOW, 1),
            ("while q:", INK, 1),
            ("s = 0", BLUE, 2),
            ("for _ in range(len(q)):  # one level", INK, 2),
            ("node = q.popleft(); s += node.val", BLUE, 3),
            ("if node.left:  q.append(node.left)", INK, 3),
            ("if node.right: q.append(node.right)", INK, 3),
            ("if s > best_sum:   # strict: ties keep earlier", GREEN, 2),
            ("best_sum, best_level = s, level", GREEN, 3),
            ("level += 1", ORANGE, 2),
            ("return best_level", YELLOW, 1),
        ], height=5.0, size=19, cy=-0.35)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Track the level, the best level, and the best sum so far.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.12, run_time=2.8))
        self.wait(1.4)
        inf_box = SurroundingRectangle(lines[3], color=YELLOW, buff=0.09,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(Create(inf_box), run_time=0.55)
        self.say("Best sum starts at minus infinity, so even an "
                 "all-negative tree works.")
        self.wait(3.4)
        self.mark("09")
        strict_box = SurroundingRectangle(VGroup(lines[10], lines[11]),
                                          color=GREEN, buff=0.09,
                                          stroke_width=3.5,
                                          corner_radius=0.1)
        self.play(FadeTransform(inf_box, strict_box), run_time=0.55)
        self.say("Strictly greater updates the best — a tie keeps the "
                 "smaller level.")
        self.wait(3.4)
        self.play(FadeOut(strict_box), run_time=0.4)
        self.say("Sum the level, queue the children, bump the level, "
                 "repeat.")
        self.wait(3.0)
        self.clear(head, card, lines)
