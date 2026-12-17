"""841. Keys and Rooms -- LeetCode 75, Batch 5 (Graphs), seq 43.

Render a draft (720p) from the folder containing this file:
    manim -qm 43-lc841_keys_and_rooms.py KeysAndRoomsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 43-lc841_keys_and_rooms.py KeysAndRoomsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc841_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn,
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
    if t.width > 12.0:
        t.scale_to_fit_width(12.0)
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


def gnode(value, color=BLUE, radius=0.42):
    circ = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=32, weight=BOLD, font=MONO)
    if lab.width > radius * 1.7:
        lab.scale_to_fit_width(radius * 1.7)
    lab.move_to(circ.get_center())
    return VGroup(circ, lab)


def ring_at(center, color=YELLOW, radius=0.56):
    r = Circle(radius=radius, stroke_color=color, stroke_width=5)
    r.move_to(center)
    return r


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
                   txt(big, size=44, weight=BOLD),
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
        if recap.width > 6.2:
            recap.scale_to_fit_width(6.2)
        recap.move_to([2.9, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.2)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)



# Own example: room -> keys inside it. All five rooms are reachable.
ROOMS = [[1, 3], [2], [4], [1], []]
POS = {0: (-5.3, 0.55), 1: (-3.55, 1.65), 3: (-3.55, -0.75),
       2: (-1.75, 1.65), 4: (-0.55, 0.35)}
EDGES = [(0, 1), (0, 3), (1, 2), (2, 4), (3, 1)]


def arrow(p1, p2, color=MUTED, width=3.5):
    return Arrow(p1, p2, color=color, stroke_width=width, buff=0.48,
                 max_tip_length_to_length_ratio=0.16)


class KeysAndRoomsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "841. Keys and Rooms — solved.",
            "Follow every key once;\nvisited stops the loops.",
            [0, 1, 2, 3, 4], [GREEN] * 5,
            "O(n + k)", "n rooms, k keys in total",
            "O(n)", "visited set plus the stack",
            "Every room and key once: O(n + k) time, O(n) space.")

    def graph(self, pos, edges, color=BLUE, radius=0.42):
        nodes = {}
        for k, (x, y) in pos.items():
            nd = gnode(k, color, radius)
            nd.move_to([x, y, 0])
            nodes[k] = nd
        arrs = {(a, b): arrow(nodes[a].get_center(), nodes[b].get_center())
                for a, b in edges}
        return nodes, arrs

    # -- (1) title / problem ---------------------------------------------
    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   GRAPH DFS", "841.",
            "Keys and Rooms",
            "Start in room 0. Can its keys eventually open every room?")
        self.say("You start in room 0, holding only the keys inside it.")
        self.wait(4.2)
        self.mark("02")
        # rooms list, left
        rows = VGroup()
        labels = ["rooms[0] = [1, 3]", "rooms[1] = [2]", "rooms[2] = [4]",
                  "rooms[3] = [1]", "rooms[4] = [ ]"]
        for i, s in enumerate(labels):
            t = txt(s, size=28, font=MONO,
                    color=YELLOW if i == 0 else INK)
            t.move_to([-4.15, 0.55 - 0.62 * i, 0])
            rows.add(t)
        card = panel(4.6, 3.6).move_to([-4.15, -0.7, 0])
        pos = {k: (x + 4.7, y - 0.95) for k, (x, y) in POS.items()}
        nodes, arrs = self.graph(pos, EDGES, radius=0.4)
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.12) for r in rows],
                              lag_ratio=0.12, run_time=1.0),
                  LaggedStart(*[Create(a) for a in arrs.values()],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.1, run_time=0.9))
        self.say("Each room lists its keys — arrows point to rooms they open.")
        self.wait(3.2)
        start = ring_at(nodes[0].get_center(), YELLOW, 0.54)
        note = txt("Only room 0 starts unlocked.\nEvery other room needs a key.",
                   size=26, color=MUTED)
        note.move_to([3.6, -2.45, 0])
        self.play(Create(start), FadeIn(note), run_time=0.7)
        self.wait(3.4)
        self.clear(badge, title_row, hook, card, rows,
                   VGroup(*nodes.values()), VGroup(*arrs.values()), start, note)

    # -- (2)+(3) intuition + DFS animation --------------------------------
    def main_scene(self):
        head = header("THE IDEA", "Rooms are nodes, keys are directed edges")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        mpos = {k: (x + 0.7, y) for k, (x, y) in POS.items()}
        nodes, arrs = self.graph(mpos, EDGES)
        self.play(LaggedStart(*[Create(a) for a in arrs.values()],
                              lag_ratio=0.08, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.08, run_time=0.8))
        idea = VGroup(
            txt("DFS follows every key.", size=29, color=GREEN, weight=BOLD),
            txt("visited stops loops and\nduplicate keys.", size=27,
                color=MUTED),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        idea.move_to([3.6, 1.55, 0])
        self.play(FadeIn(idea, shift=LEFT * 0.15), run_time=0.7)
        self.say("Depth-first search follows keys; visited prevents repeats.")
        self.wait(4.6)
        self.play(FadeOut(idea), run_time=0.5)

        # Stack + visited panels on the right.
        stack_card = panel(3.4, 3.5).move_to([4.55, 0.55, 0])
        stack_title = txt("stack", size=25, color=YELLOW, weight=BOLD,
                          font=MONO)
        stack_title.move_to([4.55, 2.02, 0])
        vis_title = txt("visited", size=25, color=GREEN, weight=BOLD,
                        font=MONO)
        vis_title.move_to([-2.9, -1.95, 0])
        self.play(FadeIn(stack_card), FadeIn(stack_title),
                  FadeIn(vis_title), run_time=0.6)

        stack = []       # chip mobjects, bottom first
        visited = {}     # room -> chip
        hot = []         # highlighted arrows
        ring = ring_at(nodes[0].get_center())

        def stack_chip(room):
            c = chip(room, ORANGE, 0.58)
            c.move_to([4.55, -0.75 + 0.72 * len(stack), 0])
            stack.append(c)
            return c

        def visit_chip(room):
            c = chip(room, GREEN, 0.58)
            c.move_to([-1.75 + 0.72 * len(visited), -1.95, 0])
            visited[room] = c
            return c

        def key_trip(src, dst, caption=None):
            """A yellow key chip travels src -> dst; edge lights up."""
            if caption:
                self.say(caption)
            key = chip(dst, YELLOW, 0.5)
            key.move_to(nodes[src].get_center())
            h = arrow(nodes[src].get_center(), nodes[dst].get_center(),
                      YELLOW, 6)
            hot.append(h)
            self.play(FadeIn(key, scale=0.6), run_time=0.35)
            self.play(key.animate.move_to(nodes[dst].get_center()),
                      Create(h), run_time=0.8)
            self.play(FadeOut(key, scale=0.6), run_time=0.3)

        self.mark("04")
        self.say("Mark room 0 visited and push it — marking happens on push.")
        c0, v0 = stack_chip(0), visit_chip(0)
        self.play(Create(ring), FadeIn(c0, shift=UP * 0.2),
                  FadeIn(v0, shift=UP * 0.15), run_time=0.8)
        self.wait(5.7)

        self.mark("05")
        self.say("Pop room 0: keys 1 and 3 are both new, so push both.")
        self.play(FadeOut(stack.pop(), shift=RIGHT * 0.3), run_time=0.55)
        self.wait(0.6)
        key_trip(0, 1)
        c1, v1 = stack_chip(1), visit_chip(1)
        self.play(FadeIn(c1, shift=UP * 0.2), FadeIn(v1, shift=UP * 0.15),
                  run_time=0.6)
        key_trip(0, 3)
        c3, v3 = stack_chip(3), visit_chip(3)
        self.play(FadeIn(c3, shift=UP * 0.2), FadeIn(v3, shift=UP * 0.15),
                  run_time=0.6)
        self.wait(2.6)

        self.mark("06")
        self.say("Pop room 3: its key 1 is already visited — skip it.")
        self.play(ring.animate.move_to(nodes[3].get_center()),
                  FadeOut(stack.pop(), shift=RIGHT * 0.3), run_time=0.7)
        key_trip(3, 1)
        dup = txt("already visited", size=25, color=RED, weight=BOLD)
        dup.move_to([-1.8, 0.3, 0])
        self.play(FadeIn(dup, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.play(FadeOut(dup), run_time=0.4)
        self.say("Pop room 1: key 2 is new. Push it.")
        self.play(ring.animate.move_to(nodes[1].get_center()),
                  FadeOut(stack.pop(), shift=RIGHT * 0.3), run_time=0.7)
        key_trip(1, 2)
        c2, v2 = stack_chip(2), visit_chip(2)
        self.play(FadeIn(c2, shift=UP * 0.2), FadeIn(v2, shift=UP * 0.15),
                  run_time=0.6)
        self.wait(1.6)
        self.say("Pop room 2: key 4 is new. Push it, then pop it — done.")
        self.play(ring.animate.move_to(nodes[2].get_center()),
                  FadeOut(stack.pop(), shift=RIGHT * 0.3), run_time=0.7)
        key_trip(2, 4)
        c4, v4 = stack_chip(4), visit_chip(4)
        self.play(FadeIn(c4, shift=UP * 0.2), FadeIn(v4, shift=UP * 0.15),
                  run_time=0.6)
        self.play(ring.animate.move_to(nodes[4].get_center()),
                  FadeOut(stack.pop(), shift=RIGHT * 0.3), run_time=0.7)
        self.wait(1.2)
        done = txt("5/5  →  True", size=34, color=GREEN,
                   weight=BOLD, font=MONO)
        done.move_to([3.6, -1.95, 0])
        self.play(FadeIn(done, shift=UP * 0.15), FadeOut(ring), run_time=0.7)
        self.say("All five rooms visited, so the answer is True.")
        self.wait(3.4)
        self.clear(head, VGroup(*nodes.values()), VGroup(*arrs.values()),
                   VGroup(*hot), stack_card, stack_title, vis_title,
                   VGroup(*visited.values()), done)

    # -- (4) edge cases ----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Unreachable room, duplicate keys")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        # Left: 0 -> 1, room 2 isolated.
        pos = {0: (-5.2, 0.9), 1: (-3.5, 0.9), 2: (-4.35, -0.9)}
        nodes, arrs = self.graph(pos, [(0, 1)])
        cross = VGroup(
            Line([-4.65, -0.6, 0], [-4.05, -1.2, 0], color=RED,
                 stroke_width=6),
            Line([-4.65, -1.2, 0], [-4.05, -0.6, 0], color=RED,
                 stroke_width=6))
        lab = txt("rooms = [[1], [ ], [ ]]", size=28, font=MONO)
        lab.move_to([-3.8, 1.95, 0])
        res = txt("visited = 2 of 3  →  False", size=27, color=RED,
                  weight=BOLD, font=MONO)
        res.move_to([-3.8, -2.0, 0])
        self.play(FadeIn(lab),
                  LaggedStart(*[Create(a) for a in arrs.values()],
                              run_time=0.6),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes.values()],
                              lag_ratio=0.12, run_time=0.8))
        self.say("No key chain reaches room 2, so it stays locked: False.")
        self.play(Create(cross), FadeIn(res, shift=UP * 0.12), run_time=0.7)
        self.wait(3.4)
        # Right: duplicate / back keys are skipped by visited.
        pos2 = {0: (1.6, 0.9), 1: (3.6, 0.9), 2: (5.6, 0.9)}
        nodes2, arrs2 = self.graph(pos2, [(0, 1), (1, 0), (1, 2)])
        lab2 = txt("rooms = [[1], [0, 2], [ ]]", size=28, font=MONO)
        lab2.move_to([3.6, 1.95, 0])
        note = txt("Key 0 in room 1 points back —\nvisited skips it, no loop.",
                   size=27, color=MUTED)
        note.move_to([3.6, -0.55, 0])
        res2 = txt("→  True", size=30, color=GREEN, weight=BOLD, font=MONO)
        res2.move_to([3.6, -1.75, 0])
        self.play(FadeIn(lab2),
                  LaggedStart(*[Create(a) for a in arrs2.values()],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12)
                                for n in nodes2.values()],
                              lag_ratio=0.12, run_time=0.8))
        self.say("Duplicate and backward keys are harmless: visited skips.")
        self.play(FadeIn(note), FadeIn(res2, shift=UP * 0.12), run_time=0.7)
        self.wait(3.6)
        self.clear(head, lab, res, cross, VGroup(*nodes.values()),
                   VGroup(*arrs.values()), lab2, note, res2,
                   VGroup(*nodes2.values()), VGroup(*arrs2.values()))

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Seed the stack, follow unseen keys")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def canVisitAllRooms(rooms):", YELLOW, 0),
            ("seen = {0}", GREEN, 1),
            ("stack = [0]", ORANGE, 1),
            ("while stack:", INK, 1),
            ("room = stack.pop()", INK, 2),
            ("for key in rooms[room]:", BLUE, 2),
            ("if key not in seen:", BLUE, 3),
            ("seen.add(key)", GREEN, 4),
            ("stack.append(key)", ORANGE, 4),
            ("return len(seen) == len(rooms)", GREEN, 1),
        ], height=4.6, size=26)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Seed visited and the stack with room 0, then loop.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(1.8)
        seed_box = SurroundingRectangle(VGroup(lines[1], lines[2], lines[3]),
                                        color=ORANGE, buff=0.06,
                                        stroke_width=3.5, corner_radius=0.1)
        self.play(Create(seed_box), run_time=0.55)
        self.say("Pop a room and inspect every key it holds.")
        self.wait(3.2)
        self.mark("09")
        loop_box = SurroundingRectangle(
            VGroup(lines[5], lines[6], lines[7], lines[8]), color=BLUE,
            buff=0.06, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(seed_box, loop_box), run_time=0.55)
        self.say("Unseen keys join visited and the stack — exactly once.")
        self.wait(3.6)
        ret_box = SurroundingRectangle(lines[9], color=GREEN, buff=0.1,
                                       stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(loop_box, ret_box), run_time=0.55)
        self.say("Finally, visited count must equal the number of rooms.")
        self.wait(3.4)
        self.play(FadeOut(ret_box), run_time=0.4)
        self.clear(head, card, lines)
