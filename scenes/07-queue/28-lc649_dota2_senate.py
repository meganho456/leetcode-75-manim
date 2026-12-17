"""649. Dota2 Senate -- LeetCode 75, Batch 3 (Queue), seq 28.

Render a draft (720p) from the folder containing this file:
    manim -qm 28-lc649_dota2_senate.py Dota2SenateVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 28-lc649_dota2_senate.py Dota2SenateVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in the narration script manifest onto this render.
Problem wording and examples are paraphrased/original.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn,
    FadeOut, FadeTransform, LaggedStart, Line, Rectangle,
    RoundedRectangle, Scene, SurroundingRectangle, Text, Triangle, VGroup,
    Write,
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
CHIP = 0.92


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


def chip(value, color, size=CHIP, width=None, font_size=38):
    w = width if width else size
    box = RoundedRectangle(corner_radius=0.13, width=w, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=font_size, weight=BOLD, font=MONO)
    if lab.width > w - 0.12:
        lab.scale_to_fit_width(w - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def slot(size=CHIP, width=None):
    return RoundedRectangle(corner_radius=0.13, width=width or size,
                            height=size, stroke_color=PANEL_EDGE,
                            stroke_width=2.5, fill_color=PANEL,
                            fill_opacity=0.55)


def pointer(label, color, flip=False):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    if flip:
        tri.rotate(3.14159)
    lab = txt(label, size=25, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


def ring(obj, color):
    return SurroundingRectangle(obj, color=color, buff=0.07, stroke_width=5,
                                corner_radius=0.16)


def code_card(lines_spec, width=11.6, height=3.9, size=24):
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
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD),
                   txt(note, size=23, color=MUTED)).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)


class BaseScene(Scene):
    def setup_scene(self):
        self.camera.background_color = BG
        self.caption = None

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

    def title_block(self, badge_text, num, title, hook):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        n = txt(num, size=40, color=YELLOW, weight=BOLD, font=MONO)
        t = txt(title, size=54, weight=BOLD)
        if t.width > 10.5:
            t.scale_to_fit_width(10.5)
        row = VGroup(n, t).arrange(RIGHT, buff=0.35)
        row.move_to([0, 2.15, 0])
        h = txt(hook, size=31, color=MUTED)
        if h.width > 12.2:
            h.scale_to_fit_width(12.2)
        h.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(row), run_time=1.1)
        self.play(FadeIn(h, shift=UP * 0.15), run_time=0.6)
        return badge, row, h



class Dota2SenateVideo(BaseScene):
    def construct(self):
        self.setup_scene()
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

    def title_scene(self):
        self.mark("01")
        badge, row, hook = self.title_block(
            "LEETCODE 75   •   MEDIUM   •   QUEUE", "649.", "Dota2 Senate",
            "Radiant and Dire take turns banning each other. Who is left?")
        self.say("Two parties, one senate. Each turn, ban an opponent.")
        self.wait(4.6)
        self.mark("02")
        card = panel(11.6, 2.15).move_to([0, -0.05, 0])
        sen = VGroup()
        for i, ch in enumerate("RDD"):
            c = chip(ch, BLUE if ch == "R" else ORANGE, size=0.85)
            lab = txt(str(i), size=20, color=MUTED, font=MONO)
            lab.next_to(c, DOWN, buff=0.12)
            sen.add(VGroup(c, lab))
        sen.arrange(RIGHT, buff=0.45).move_to([-2.9, 0.18, 0])
        arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([0.1, 0.18, 0])
        result = txt('"Dire"', size=44, color=ORANGE, weight=BOLD, font=MONO)
        result.move_to([3.1, 0.18, 0])
        labels = VGroup(
            txt('senate = "RDD"', size=24, color=BLUE, font=MONO),
            txt("Dire wins", size=24, color=ORANGE, font=MONO),
        ).arrange(RIGHT, buff=2.6)
        labels.move_to([0, -0.72, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in sen],
                              lag_ratio=0.15, run_time=1.0),
                  FadeIn(arrow), FadeIn(result), FadeIn(labels))
        self.say("R, D, D — Radiant moves first, yet Dire still wins. Why?")
        self.wait(3.2)
        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("In order, each senator bans one opponent, or wins if none left.",
                size=29),
            txt("Everyone plays optimally; rounds repeat until one party remains.",
                size=29),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        problem.move_to([-0.3, -2.2, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("The trick: whoever acts first bans the next opponent in line.")
        self.wait(3.0)
        self.clear(badge, row, hook, card, sen, arrow, result, labels, problem)

    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "Two queues of turn numbers")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        # original senate row
        sen = VGroup()
        for i, ch in enumerate("RDD"):
            c = chip(ch, BLUE if ch == "R" else ORANGE, size=0.72)
            lab = txt(str(i), size=19, color=MUTED, font=MONO)
            lab.next_to(c, DOWN, buff=0.1)
            sen.add(VGroup(c, lab))
        sen.arrange(RIGHT, buff=0.4).move_to([-4.3, 1.45, 0])
        sen_lab = txt('senate = "RDD"   n = 3', size=24, color=MUTED,
                      font=MONO)
        sen_lab.move_to([2.6, 1.45, 0])

        r_lab = txt("Radiant queue", size=25, color=BLUE, weight=BOLD)
        r_lab.move_to([-4.7, 0.35, 0])
        d_lab = txt("Dire queue", size=25, color=ORANGE, weight=BOLD)
        d_lab.move_to([-4.7, -1.15, 0])
        r_slots = VGroup(*[slot(0.85, width=1.35) for _ in range(3)])
        r_slots.arrange(RIGHT, buff=0.22).move_to([0.4, 0.35, 0])
        d_slots = VGroup(*[slot(0.85, width=1.35) for _ in range(3)])
        d_slots.arrange(RIGHT, buff=0.22).move_to([0.4, -1.15, 0])
        rx = [s.get_center()[0] for s in r_slots]
        dx = [s.get_center()[0] for s in d_slots]
        front_note = txt("front = acts next", size=22, color=YELLOW,
                         weight=BOLD)
        front_note.move_to([4.9, -0.4, 0])

        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in sen],
                              lag_ratio=0.12, run_time=0.8), FadeIn(sen_lab))
        self.play(FadeIn(r_lab), FadeIn(d_lab),
                  LaggedStart(*[FadeIn(s) for s in r_slots], lag_ratio=0.08,
                              run_time=0.6),
                  LaggedStart(*[FadeIn(s) for s in d_slots], lag_ratio=0.08,
                              run_time=0.6),
                  FadeIn(front_note))
        self.say("Store each senator's index in their party's queue.")
        self.wait(2.4)

        r0 = chip("R0", BLUE, size=0.85, width=1.35, font_size=34)
        r0.move_to([rx[0], 0.35, 0])
        d1 = chip("D1", ORANGE, size=0.85, width=1.35, font_size=34)
        d1.move_to([dx[0], -1.15, 0])
        d2 = chip("D2", ORANGE, size=0.85, width=1.35, font_size=34)
        d2.move_to([dx[1], -1.15, 0])
        self.play(FadeIn(r0, shift=DOWN * 0.2), FadeIn(d1, shift=UP * 0.2),
                  FadeIn(d2, shift=UP * 0.2), run_time=0.8)
        self.say("Radiant: [0]. Dire: [1, 2]. Smaller index acts first.")
        self.wait(2.8)

        def faceoff(a, b, caption):
            self.say(caption)
            ra, rb = ring(a, YELLOW), ring(b, YELLOW)
            vs = txt("vs", size=30, color=YELLOW, weight=BOLD, font=MONO)
            vs.move_to([rx[0] - 1.25, -0.4, 0])
            self.play(Create(ra), Create(rb), FadeIn(vs), run_time=0.55)
            self.wait(1.5)
            return ra, rb, vs

        # Round 1: R0 vs D1, R wins, requeues as 0+3=3
        self.mark("04")
        ra, rb, vs = faceoff(r0, d1, "Fronts face off: R0 against D1. Zero is first.")
        ban = txt("✕ banned", size=26, color=RED, weight=BOLD)
        ban.next_to(d1, UP, buff=0.18)
        self.say("R0 bans D1 — the next Dire senator in line.")
        self.play(d1.animate.set_opacity(0.25), FadeIn(ban), run_time=0.7)
        self.wait(1.4)
        r3 = chip("R3", BLUE, size=0.85, width=1.35, font_size=34)
        r3.move_to([rx[0], 0.35, 0])
        plus = txt("0 + n = 3", size=26, color=GREEN, weight=BOLD, font=MONO)
        plus.move_to([rx[1], 1.0, 0])
        self.say("Winner rejoins next round: index 0 plus n becomes 3.")
        self.play(FadeTransform(r0, r3), FadeIn(plus), FadeOut(ra),
                  FadeOut(rb), FadeOut(vs), run_time=0.9)
        self.wait(1.2)
        self.play(d2.animate.move_to([dx[0], -1.15, 0]), FadeOut(d1),
                  FadeOut(ban), FadeOut(plus), run_time=0.8)
        state = txt("Radiant [3]   Dire [2]", size=28, color=INK, weight=BOLD,
                    font=MONO)
        state.move_to([0.4, -2.15, 0])
        self.play(FadeIn(state), run_time=0.5)
        self.say("Now Dire's 2 is ahead of Radiant's 3.")
        self.wait(2.2)

        # Round 2: D2 vs R3, D wins, requeues 2+3=5, Radiant empty
        self.mark("05")
        ra, rb, vs = faceoff(r3, d2, "Next face-off: D2 against R3. Two acts first.")
        ban2 = txt("✕ banned", size=26, color=RED, weight=BOLD)
        ban2.next_to(r3, UP, buff=0.18)
        self.say("D2 bans R3. Radiant has nobody left.")
        self.play(r3.animate.set_opacity(0.25), FadeIn(ban2), run_time=0.7)
        self.wait(1.4)
        d5 = chip("D5", ORANGE, size=0.85, width=1.35, font_size=34)
        d5.move_to([dx[0], -1.15, 0])
        plus2 = txt("2 + n = 5", size=26, color=GREEN, weight=BOLD, font=MONO)
        plus2.move_to([dx[1], -1.95, 0])
        self.say("D2 would requeue as 5 — but the game is already over.")
        self.play(FadeTransform(d2, d5), FadeIn(plus2), FadeOut(ra),
                  FadeOut(rb), FadeOut(vs), run_time=0.9)
        self.wait(1.4)

        self.mark("06")
        self.play(FadeOut(r3), FadeOut(ban2), FadeOut(plus2),
                  FadeOut(state), run_time=0.6)
        empty = txt("Radiant queue empty → Dire wins", size=34, color=ORANGE,
                    weight=BOLD)
        empty.move_to([0.2, -2.15, 0])
        win_ring = ring(d5, GREEN)
        self.play(Create(win_ring), FadeIn(empty, shift=UP * 0.15),
                  run_time=0.7)
        self.say("Adding n keeps winners behind everyone still waiting.")
        self.wait(2.8)
        why = txt("That is exactly next round's turn order — no simulation needed.",
                  size=26, color=MUTED)
        why.move_to([0.2, -2.62, 0])
        self.play(FadeIn(why, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.clear(head, sen, sen_lab, r_lab, d_lab, r_slots, d_slots,
                   front_note, d5, empty, why, win_ring)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "One party, or a wraparound")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        g1 = VGroup(*[chip("R", BLUE, size=0.8) for _ in range(3)])
        g1.arrange(RIGHT, buff=0.18).move_to([-3.2, 1.1, 0])
        l1 = txt('"RRR" → "Radiant"', size=29, color=BLUE, weight=BOLD,
                 font=MONO)
        l1.next_to(g1, RIGHT, buff=0.7)
        note1 = txt("Dire queue starts empty: the loop never runs.",
                    size=26, color=MUTED)
        note1.move_to([-0.3, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g1],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l1))
        self.say("Single party: that party wins immediately, no bans needed.")
        self.wait(2.6)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.6)

        g2 = VGroup(chip("R0", BLUE, size=0.8, width=1.3, font_size=32),
                    chip("D1", ORANGE, size=0.8, width=1.3, font_size=32))
        g2.arrange(RIGHT, buff=0.25).move_to([-3.2, -0.85, 0])
        l2 = txt('"RD" → "Radiant"', size=29, color=GREEN, weight=BOLD,
                 font=MONO)
        l2.next_to(g2, RIGHT, buff=0.7)
        note2 = txt("R0 bans D1 before Dire ever acts; first move matters.",
                    size=26, color=MUTED)
        note2.move_to([-0.3, -1.6, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in g2],
                              lag_ratio=0.15, run_time=0.8), FadeIn(l2))
        self.say("But with one each, Radiant's first move decides it.")
        self.wait(2.6)
        self.play(g2[1].animate.set_opacity(0.25),
                  FadeIn(note2, shift=UP * 0.12), run_time=0.7)
        self.wait(2.2)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Compare fronts, requeue winners")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("from collections import deque", MUTED, 0),
            ("def predictPartyVictory(senate):", YELLOW, 0),
            ("n = len(senate)", INK, 1),
            ("r = deque(i for i, c in enumerate(senate) if c == 'R')", BLUE, 1),
            ("d = deque(i for i, c in enumerate(senate) if c == 'D')", ORANGE, 1),
            ("while r and d:", INK, 1),
            ("ri, di = r.popleft(), d.popleft()", YELLOW, 2),
            ("if ri < di: r.append(ri + n)", BLUE, 2),
            ("else:       d.append(di + n)", ORANGE, 2),
            ("return 'Radiant' if r else 'Dire'", GREEN, 1),
        ], height=4.35, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Build one queue of indices per party, in senate order.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[5], lines[6]), color=YELLOW,
                                   buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("While both parties remain, pop both fronts and compare.")
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[7], lines[8]), color=GREEN,
                                    buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("The smaller index bans the other and requeues at plus n.")
        self.wait(3.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("When one queue empties, the other party has won.")
        self.wait(2.8)
        self.clear(head, card, lines)

    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each ban removes one senator", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("SPACE", "O(n)",
                               "two queues of indices", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time and space: every round bans exactly one senator.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.4)
        row = VGroup(chip("R", BLUE, size=0.62), chip("D", ORANGE, size=0.62),
                     chip("D", ORANGE, size=0.62))
        row.arrange(RIGHT, buff=0.12).move_to([-3.2, -1.35, 0])
        recap = txt("Fronts face off;\nwinner requeues at +n.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Fronts face off; the winner requeues at plus n.")
        self.wait(2.6)
        end = txt("649. Dota2 Senate — solved.", size=30, color=MUTED)
        end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
