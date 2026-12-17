"""
399. Evaluate Division -- LeetCode 75, Batch 5 (Graphs/Heap), seq 46.

Render a draft (720p) from the folder containing this file:
    manim -qm 46-lc399_evaluate_division.py EvaluateDivisionVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 46-lc399_evaluate_division.py EvaluateDivisionVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc399_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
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


def tnode(value, color=BLUE, radius=0.38):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    if lab.width > radius * 1.7:
        lab.scale_to_fit_width(radius * 1.7)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def edge(p1, p2, color=MUTED, width=3.5):
    return Line(p1, p2, color=color, stroke_width=width)


def code_card(lines_spec, width=11.6, height=4.1, size=25):
    card = panel(width, height).move_to([0, -0.2, 0])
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

    def build_tree(self, spec, edges_spec, radius=0.38):
        """spec: {key: (value, x, y, color)}; edges_spec: [(parent, child)].
        Returns (nodes dict, edges dict keyed by (parent, child))."""
        nodes, edges = {}, {}
        for key, (value, x, y, color) in spec.items():
            nd = tnode(value, color, radius)
            nd.move_to([x, y, 0])
            nodes[key] = nd
        for parent, child in edges_spec:
            p = nodes[parent].get_center()
            c = nodes[child].get_center()
            edges[(parent, child)] = edge(p, c)
        return nodes, edges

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
        self.wait(2.6)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)
        row = VGroup(*[chip(v, c, 0.55)
                       for v, c in zip(row_values, row_colors)]
                     ).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt(recap_text, size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.6)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)




POS = {"a": (-5.1, 0.15), "b": (-3.1, 1.05), "c": (-1.1, 0.15),
       "d": (0.9, 1.05)}
# a/b = 2, b/c = 3, c/d = 0.5  (each also gives the reciprocal)
EDGES_W = [("a", "b", "2", "1/2"), ("b", "c", "3", "1/3"),
           ("c", "d", "0.5", "2")]


def wArrow(a, b, color=BLUE, width=4.5, bend=0.32):
    # Slightly offset straight arrow so reciprocal pairs stay readable:
    # shift perpendicular to the a->b direction.
    import math
    ax, ay = POS[a]
    bx, by = POS[b]
    dx, dy = bx - ax, by - ay
    length = math.hypot(dx, dy)
    px, py = -dy / length * bend, dx / length * bend
    return Arrow([ax + px, ay + py, 0], [bx + px, by + py, 0],
                 buff=0.42, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.16)


def mid_label(a, b, text, color, side=1):
    import math
    ax, ay = POS[a]
    bx, by = POS[b]
    dx, dy = bx - ax, by - ay
    length = math.hypot(dx, dy)
    px, py = -dy / length, dx / length
    lab = txt(text, size=27, color=color, weight=BOLD, font=MONO)
    lab.move_to([(ax + bx) / 2 + px * 0.62 * side,
                 (ay + by) / 2 + py * 0.62 * side, 0])
    return lab


class EvaluateDivisionVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "399. Evaluate Division — solved.",
            "Ratios multiply\nalong a path.",
            ["a", "b", "c", "d"], [YELLOW] * 4,
            "O(Q(V+E))", "each query walks the graph once",
            "O(V + E)", "the weighted graph plus visited set",
            "Each query is one graph walk; storage is the graph.")

    def graph(self):
        nodes = {}
        for k, (x, y) in POS.items():
            nd = tnode(k, BLUE, 0.4)
            nd.move_to([x, y, 0])
            nodes[k] = nd
        arrows, labels = {}, {}
        for a, b, w, rw in EDGES_W:
            arrows[(a, b)] = wArrow(a, b, BLUE)
            arrows[(b, a)] = wArrow(b, a, MUTED)
            labels[(a, b)] = mid_label(a, b, w, BLUE, side=1)
            labels[(b, a)] = mid_label(b, a, rw, MUTED, side=1)
        return nodes, arrows, labels

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH DFS", "399.",
            "Evaluate Division",
            "Given a few ratios, answer new ones by chaining them.")
        self.say("Given some ratios, work out ratios you were not told.")
        self.wait(2.8)
        self.mark("02")
        card = panel(11.9, 3.3).move_to([0, -0.6, 0])
        eqs = VGroup(
            txt("a / b = 2", size=32, color=BLUE, weight=BOLD, font=MONO),
            txt("b / c = 3", size=32, color=BLUE, weight=BOLD, font=MONO),
            txt("c / d = 0.5", size=32, color=BLUE, weight=BOLD, font=MONO),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        eqs.move_to([-3.6, -0.6, 0])
        query = txt("a / d = ?", size=40, color=YELLOW, weight=BOLD,
                    font=MONO)
        query.move_to([2.6, -0.15, 0])
        chain = txt("2 × 3 × 0.5 = 3", size=34, color=GREEN, weight=BOLD,
                    font=MONO)
        chain.move_to([2.6, -1.15, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.15) for e in eqs],
                              lag_ratio=0.25, run_time=1.2))
        self.say("We know a over b, b over c, and c over d.")
        self.wait(2.4)
        self.play(FadeIn(query, shift=UP * 0.15), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(chain, shift=UP * 0.15), run_time=0.7)
        self.say("Chain them: two times three times a half is three.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, eqs, query, chain)

    # -- (2)+(3) intuition + path-product animation ------------------------
    def main_scene(self):
        head = header("THE IDEA", "Variables are nodes, ratios are edge weights")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, arrows, labels = self.graph()
        self.play(LaggedStart(*[Create(a) for a in arrows.values()],
                              lag_ratio=0.08, run_time=0.9),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.1, run_time=0.8),
                  LaggedStart(*[FadeIn(l) for l in labels.values()],
                              lag_ratio=0.08, run_time=0.9))
        idea = VGroup(
            txt("a / b = 2 also gives", size=27, color=YELLOW, weight=BOLD),
            txt("b / a = 1/2 for free.", size=27),
            txt("Every ratio is two arrows:", size=27, color=GREEN),
            txt("forward ×w, backward ×1/w.", size=27, color=GREEN),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        idea.move_to([4.0, 0.9, 0])
        self.play(FadeIn(idea, shift=LEFT * 0.15), run_time=0.8)
        self.say("Each equation becomes two arrows, one the reciprocal.")
        self.wait(3.2)
        self.play(FadeOut(idea), run_time=0.5)

        panel_card = panel(4.1, 3.4).move_to([4.25, -0.55, 0])
        ptitle = txt("query: a / d", size=28, color=YELLOW, weight=BOLD,
                     font=MONO)
        ptitle.move_to([4.25, 0.75, 0])
        prod_lab = txt("product =", size=28, weight=BOLD, font=MONO)
        prod_lab.move_to([3.45, -0.25, 0])
        prod = chip("1", ORANGE, 0.85)
        prod.move_to([5.15, -0.25, 0])
        path_lab = txt("path: a", size=26, color=MUTED, font=MONO)
        path_lab.move_to([4.25, -1.25, 0])
        self.play(FadeIn(panel_card), FadeIn(ptitle), FadeIn(prod_lab),
                  FadeIn(prod), FadeIn(path_lab), run_time=0.7)
        ring = Circle(radius=0.52, stroke_color=YELLOW, stroke_width=5)
        ring.move_to([POS["a"][0], POS["a"][1], 0])
        self.play(Create(ring), run_time=0.4)
        self.say("To answer a over d, walk from a, multiplying weights.")
        self.wait(2.6)

        state = {"path": ["a"], "prod": prod, "path_lab": path_lab}

        def hop(src, dst, weight_text, new_prod, caption):
            self.say(caption)
            hot = wArrow(src, dst, YELLOW, 7)
            green = tnode(dst, GREEN, 0.4)
            green.move_to([POS[dst][0], POS[dst][1], 0])
            new_chip = chip(new_prod, ORANGE, 0.85)
            new_chip.move_to(state["prod"].get_center())
            state["path"].append(dst)
            new_path = txt("path: " + " → ".join(state["path"]),
                           size=26, color=MUTED, font=MONO)
            if new_path.width > 3.8:
                new_path.scale_to_fit_width(3.8)
            new_path.move_to(state["path_lab"].get_center())
            self.play(Create(hot),
                      ring.animate.move_to([POS[dst][0], POS[dst][1], 0]),
                      FadeTransform(nodes[dst], green),
                      FadeTransform(state["prod"], new_chip),
                      FadeTransform(state["path_lab"], new_path), run_time=0.9)
            state["prod"] = new_chip
            state["path_lab"] = new_path
            nodes[dst] = green
            self.wait(1.8)
            return hot

        self.mark("04")
        h1 = hop("a", "b", "2", "2",
                 "Hop a to b, multiply by two. Product is two.")
        h2 = hop("b", "c", "3", "6",
                 "Hop b to c, multiply by three. Product is six.")
        self.mark("05")
        h3 = hop("c", "d", "0.5", "3",
                 "Hop c to d, multiply by a half. Product is three.")
        self.play(FadeOut(ring), run_time=0.4)
        done = txt("a / d = 3", size=36, color=GREEN, weight=BOLD, font=MONO)
        done.move_to([-2.1, -1.55, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("We reached d, so a over d equals three.")
        self.wait(2.8)

        self.mark("06")
        # Reverse query uses reciprocal arrows: d -> c (2), c -> b (1/3),
        # b -> a (1/2): product 1/3.
        rev = txt("d / a = 2 × 1/3 × 1/2 = 1/3", size=30, color=YELLOW,
                  weight=BOLD, font=MONO)
        rev.move_to([-2.1, -2.35, 0])
        self.play(FadeIn(rev, shift=UP * 0.15), run_time=0.7)
        self.say("Going backward uses reciprocals, giving one third.")
        self.wait(3.0)
        self.clear(head, VGroup(*nodes.values()), VGroup(*arrows.values()),
                   VGroup(*labels.values()), h1, h2, h3, panel_card, ptitle,
                   prod_lab, state["prod"], state["path_lab"], done, rev)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Unknown, disconnected, and x / x")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        rows = [
            ("x / a   (unknown)", "→  -1", RED,
             "No node, so no answer."),
            ("a / e   (disconnected)", "→  -1", RED,
             "No path: the search fails."),
            ("a / a   (known)", "→  1", GREEN,
             "Already there: product is 1."),
        ]
        groups = []
        for i, (q, ans, color, note) in enumerate(rows):
            y = 1.55 - i * 1.45
            qt = txt(q, size=29, weight=BOLD, font=MONO)
            qt.move_to([-3.55, y, 0])
            at = txt(ans, size=31, color=color, weight=BOLD, font=MONO)
            at.move_to([0.15, y, 0])
            nt = txt(note, size=25, color=MUTED)
            nt.move_to([3.85, y, 0])
            groups.append(VGroup(qt, at, nt))
            self.play(FadeIn(groups[-1], shift=UP * 0.12), run_time=0.7)
            if i == 0:
                self.say("Unknown or unreachable variables answer minus one.")
            self.wait(1.9)
        self.say("But a known variable over itself is exactly one.")
        self.wait(3.0)
        self.clear(head, *groups)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Build the graph, DFS each query")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def calcEquation(equations, values, queries):", YELLOW, 0),
            ("graph = defaultdict(dict)", INK, 1),
            ("for (a, b), v in zip(equations, values):", INK, 1),
            ("graph[a][b] = v", BLUE, 2),
            ("graph[b][a] = 1 / v", BLUE, 2),
            ("def dfs(src, dst, seen, prod):", YELLOW, 1),
            ("if src == dst: return prod", GREEN, 2),
            ("seen.add(src)", INK, 2),
            ("for nxt, w in graph[src].items():", INK, 2),
            ("if nxt not in seen:", INK, 3),
            ("ans = dfs(nxt, dst, seen, prod * w)", ORANGE, 4),
            ("if ans != -1: return ans", ORANGE, 4),
            ("return -1.0", RED, 2),
            ("return [dfs(a, b, set(), 1.0)", INK, 1),
            ("if a in graph and b in graph else -1.0", INK, 2),
            ("for a, b in queries]", INK, 2),
        ], height=4.9, size=23)
        card.move_to([0, -0.3, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.say("Build both arrows for every equation, reciprocal included.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.1, run_time=2.6))
        self.wait(1.2)
        build_box = SurroundingRectangle(VGroup(lines[3], lines[4]),
                                         color=BLUE, buff=0.1,
                                         stroke_width=3.5, corner_radius=0.1)
        self.play(Create(build_box), run_time=0.55)
        self.say("Forward stores v; backward stores one over v.")
        self.wait(2.8)
        self.mark("09")
        dfs_box = SurroundingRectangle(VGroup(lines[6], lines[10], lines[11]),
                                       color=ORANGE, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(build_box, dfs_box), run_time=0.55)
        self.say("Depth-first search carries the running product along.")
        self.wait(3.0)
        guard_box = SurroundingRectangle(VGroup(lines[13], lines[14]),
                                         color=GREEN, buff=0.1,
                                         stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(dfs_box, guard_box), run_time=0.55)
        self.say("Unknown variables short-circuit straight to minus one.")
        self.wait(3.2)
        self.play(FadeOut(guard_box), run_time=0.4)
        self.clear(head, card, lines)
