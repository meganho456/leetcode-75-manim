"""
1466. Reorder Routes to Make All Paths Lead to the City Zero -- LeetCode 75, Batch 5 (Graphs/Heap), seq 45.

Render a draft (720p) from the folder containing this file:
    manim -qm 45-lc1466_reorder_routes.py ReorderRoutesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 45-lc1466_reorder_routes.py ReorderRoutesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1466_narration_script.md onto this render. That voice is not Megan's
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




POS = {0: (-5.0, -0.2), 1: (-3.2, 1.35), 3: (-1.3, 1.95),
       2: (-3.2, -1.75), 4: (-1.3, -1.75), 5: (0.55, -1.05)}
# Original one-way roads (a -> b). Wrong ones point away from 0: 0->2, 4->5.
ROADS = [(1, 0), (3, 1), (0, 2), (4, 2), (4, 5)]


def darrow(a, b, color=BLUE, width=5):
    return Arrow([POS[a][0], POS[a][1], 0], [POS[b][0], POS[b][1], 0],
                 buff=0.44, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.16)


class ReorderRoutesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "1466. Reorder Routes — solved.",
            "Walk out from zero;\nflip what points away.",
            [0, 1, 2], [GREEN, ORANGE, GREEN],
            "O(n)", "each road is examined once",
            "O(n)", "adjacency list plus the visited set",
            "Linear time and space in the number of cities.")

    def graph(self, colors=None):
        nodes = {}
        for k, (x, y) in POS.items():
            c = (colors or {}).get(k, BLUE)
            nd = tnode(k, c, 0.38)
            nd.move_to([x, y, 0])
            nodes[k] = nd
        arrows = {(a, b): darrow(a, b) for a, b in ROADS}
        return nodes, arrows

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH DFS", "1466.",
            "Reorder Routes to City Zero",
            "Flip the fewest one-way roads so every city can reach 0.")
        self.say("Every city must be able to drive to city zero.")
        self.wait(2.8)
        self.mark("02")
        card = panel(11.9, 3.3).move_to([0, -0.6, 0])
        nodes, arrows = self.graph({0: YELLOW})
        grp = VGroup(*nodes.values(), *arrows.values())
        grp.scale(0.8)
        grp.move_to([-1.8, -0.65, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[Create(a) for a in arrows.values()],
                              lag_ratio=0.12, run_time=0.9),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.12, run_time=0.9))
        self.say("Six cities, five one-way roads: it is a tree.")
        self.wait(2.4)
        bad = []
        for key in [(0, 2), (4, 5)]:
            hot = arrows[key].copy().set_color(RED)
            bad.append(hot)
            self.play(FadeTransform(arrows[key], hot), run_time=0.55)
            arrows[key] = hot
            self.wait(0.4)
        answer = txt("answer = 2 flips", size=30, color=GREEN,
                     weight=BOLD, font=MONO)
        answer.move_to([4.3, -0.25, 0])
        note = txt("Roads 0→2 and 4→5\npoint away from 0.",
                   size=26, color=MUTED)
        note.move_to([4.3, -1.25, 0])
        self.play(FadeIn(answer, shift=UP * 0.15), FadeIn(note), run_time=0.7)
        self.say("Two roads point the wrong way, so flip those two.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*arrows.values()), answer, note)

    # -- (2)+(3) intuition + DFS animation --------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Walk out from 0, count roads pointing away")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, arrows = self.graph({0: YELLOW})
        self.play(LaggedStart(*[Create(a) for a in arrows.values()],
                              lag_ratio=0.1, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.1, run_time=0.8))
        idea = VGroup(
            txt("Ignore direction to travel:", size=27, color=YELLOW,
                weight=BOLD),
            txt("treat each road as two-way.", size=27),
            txt("Traverse with the arrow", size=27, color=RED),
            txt("= it points away: flip it.", size=27, color=RED),
            txt("Traverse against the arrow", size=27, color=GREEN),
            txt("= already toward 0: keep it.", size=27, color=GREEN),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        idea.move_to([3.95, 0.55, 0])
        self.play(FadeIn(idea, shift=LEFT * 0.15), run_time=0.8)
        self.say("Pretend roads are two-way just for the walk from zero.")
        self.wait(3.2)
        self.play(FadeOut(idea), run_time=0.5)

        panel_card = panel(4.1, 3.6).move_to([4.25, 0.35, 0])
        ptitle = txt("DFS from 0", size=27, color=YELLOW, weight=BOLD,
                     font=MONO)
        ptitle.move_to([4.25, 1.75, 0])
        flips_lab = txt("flips =", size=30, weight=BOLD, font=MONO)
        flips_lab.move_to([3.55, 0.75, 0])
        count = chip(0, ORANGE, 0.62)
        count.move_to([4.95, 0.75, 0])
        visited = txt("visited: {0}", size=26, color=MUTED, font=MONO)
        visited.move_to([4.25, -0.25, 0])
        rule = txt("with arrow → +1\nagainst → +0", size=25, color=MUTED)
        rule.move_to([4.25, -1.15, 0])
        self.play(FadeIn(panel_card), FadeIn(ptitle), FadeIn(flips_lab),
                  FadeIn(count), FadeIn(visited), FadeIn(rule), run_time=0.7)
        ring = Circle(radius=0.5, stroke_color=YELLOW, stroke_width=5)
        ring.move_to([POS[0][0], POS[0][1], 0])
        self.play(Create(ring), run_time=0.4)
        self.say("Start at zero and explore every neighbour.")
        self.wait(2.4)

        state = {"flips": 0, "seen": [0], "count": count, "visited": visited}

        def step(parent, child, road, wrong, caption):
            # road = original (a,b); wrong = traversing with the arrow
            self.say(caption)
            anims = [ring.animate.move_to([POS[child][0], POS[child][1], 0])]
            if wrong:
                flipped = darrow(road[1], road[0], GREEN, 6)
                anims.append(FadeTransform(arrows[road], flipped))
                arrows[road] = flipped
                state["flips"] += 1
                new_count = chip(state["flips"], ORANGE, 0.62)
                new_count.move_to(state["count"].get_center())
                anims.append(FadeTransform(state["count"], new_count))
                state["count"] = new_count
            else:
                keep = darrow(road[0], road[1], GREEN, 6)
                anims.append(FadeTransform(arrows[road], keep))
                arrows[road] = keep
            green = tnode(child, GREEN, 0.38)
            green.move_to([POS[child][0], POS[child][1], 0])
            anims.append(FadeTransform(nodes[child], green))
            nodes[child] = green
            state["seen"].append(child)
            new_vis = txt("visited: {" + ",".join(
                str(s) for s in state["seen"]) + "}",
                size=26, color=MUTED, font=MONO)
            if new_vis.width > 3.8:
                new_vis.scale_to_fit_width(3.8)
            new_vis.move_to(state["visited"].get_center())
            anims.append(FadeTransform(state["visited"], new_vis))
            state["visited"] = new_vis
            self.play(*anims, run_time=0.85)
            self.wait(1.7)

        self.mark("04")
        step(0, 1, (1, 0), False,
             "Road 1 to 0: we walk against it, so it already helps.")
        step(1, 3, (3, 1), False,
             "Road 3 to 1 also points homeward. Still zero flips.")
        self.play(ring.animate.move_to([POS[0][0], POS[0][1], 0]),
                  run_time=0.7)
        self.say("Back at zero, take the other branch.")
        self.wait(2.0)

        self.mark("05")
        step(0, 2, (0, 2), True,
             "Road 0 to 2 points away from home: flip it, count one.")
        step(2, 4, (4, 2), False,
             "Road 4 to 2 points toward zero. Keep it as is.")

        self.mark("06")
        step(4, 5, (4, 5), True,
             "Road 4 to 5 points away too: flip it, count two.")
        self.play(FadeOut(ring), run_time=0.4)
        done = txt("all cities reach 0", size=28, color=GREEN, weight=BOLD)
        done.move_to([-2.2, 2.35, 0])
        self.play(FadeIn(done, shift=UP * 0.15), run_time=0.6)
        self.say("Every road now leads home, with exactly two flips.")
        self.wait(3.0)
        self.clear(head, VGroup(*nodes.values()), VGroup(*arrows.values()),
                   panel_card, ptitle, flips_lab, state["count"], state["visited"], rule, done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Already correct, and a single city")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        # Chain 3 -> 2 -> 1 -> 0, all correct.
        pos = {3: (-5.2, 0.9), 2: (-3.5, 0.9), 1: (-1.8, 0.9), 0: (-0.1, 0.9)}
        nodes = {}
        for k, (x, y) in pos.items():
            nd = tnode(k, YELLOW if k == 0 else GREEN, 0.38)
            nd.move_to([x, y, 0])
            nodes[k] = nd
        ars = []
        for a, b in [(3, 2), (2, 1), (1, 0)]:
            ars.append(Arrow([pos[a][0], pos[a][1], 0],
                             [pos[b][0], pos[b][1], 0], buff=0.44,
                             color=GREEN, stroke_width=5,
                             max_tip_length_to_length_ratio=0.18))
        lab = txt("every road already points toward 0  →  0 flips",
                  size=28, color=GREEN, weight=BOLD)
        lab.move_to([-2.65, 2.0, 0])
        self.play(LaggedStart(*[Create(a) for a in ars], lag_ratio=0.15,
                              run_time=0.8),
                  LaggedStart(*[FadeIn(n) for n in nodes.values()],
                              lag_ratio=0.15, run_time=0.8),
                  FadeIn(lab))
        self.say("If every road already points home, the answer is zero.")
        self.wait(3.0)
        single = tnode(0, YELLOW, 0.42)
        single.move_to([-4.4, -1.3, 0])
        slab = txt("one city, no roads  →  0", size=28, weight=BOLD,
                   font=MONO)
        slab.move_to([-0.85, -1.3, 0])
        note = txt("Roads form a tree, so one walk\n"
                   "from 0 reaches every city once.",
                   size=25, color=MUTED)
        note.move_to([3.7, -0.2, 0])
        self.play(FadeIn(single, shift=UP * 0.12), FadeIn(slab),
                  FadeIn(note), run_time=0.8)
        self.say("A single city needs no flips at all.")
        self.wait(3.2)
        self.clear(head, VGroup(*nodes.values()), VGroup(*ars), lab,
                   single, slab, note)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Tag each direction with its flip cost")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def minReorder(n, connections):", YELLOW, 0),
            ("adj = [[] for _ in range(n)]", INK, 1),
            ("for a, b in connections:", INK, 1),
            ("adj[a].append((b, 1))  # with arrow: flip", RED, 2),
            ("adj[b].append((a, 0))  # against: free", GREEN, 2),
            ("seen, stack, flips = {0}, [0], 0", INK, 1),
            ("while stack:", INK, 1),
            ("u = stack.pop()", INK, 2),
            ("for v, cost in adj[u]:", BLUE, 2),
            ("if v not in seen:", BLUE, 3),
            ("seen.add(v); flips += cost", ORANGE, 4),
            ("stack.append(v)", BLUE, 4),
            ("return flips", GREEN, 1),
        ], height=4.6, size=24)
        card.move_to([0, -0.25, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.say("Store each road both ways, tagged with its flip cost.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.4))
        self.wait(1.4)
        tag_box = SurroundingRectangle(VGroup(lines[3], lines[4]),
                                       color=ORANGE, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(Create(tag_box), run_time=0.55)
        self.say("With the arrow costs one; against it costs zero.")
        self.wait(3.0)
        self.mark("09")
        walk_box = SurroundingRectangle(VGroup(lines[8], lines[9], lines[10]),
                                        color=BLUE, buff=0.1,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(tag_box, walk_box), run_time=0.55)
        self.say("Then a plain stack walk from zero adds up the costs.")
        self.wait(3.2)
        ret_box = SurroundingRectangle(lines[12], color=GREEN, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(walk_box, ret_box), run_time=0.55)
        self.say("The total is the fewest flips, because each road is forced.")
        self.wait(3.2)
        self.play(FadeOut(ret_box), run_time=0.4)
        self.clear(head, card, lines)
