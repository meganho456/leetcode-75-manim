"""
735. Asteroid Collision — LeetCode 75, Batch 3 (Stack), seq 25.

Render a draft (720p) from the folder containing this file:
    manim -qm 25-lc735_asteroid_collision.py AsteroidCollisionVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 25-lc735_asteroid_collision.py AsteroidCollisionVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc735_narration_script.md onto this render. It is not Megan's voice
and not a clone of it.
"""

import os

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    Circle, Cross, Dot, SurroundingRectangle, Text, Triangle, VGroup, Write,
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
CHIP = 0.92
STEP = 1.12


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


def chip(value, color, size=CHIP):
    box = RoundedRectangle(corner_radius=0.13, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=40, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


def slot(size=CHIP):
    return RoundedRectangle(corner_radius=0.13, width=size, height=size,
                            stroke_color=PANEL_EDGE, stroke_width=2.5,
                            fill_color=PANEL, fill_opacity=0.55)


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



def asteroid(value, color=None):
    """A rock: circle sized by |value|, signed label, direction arrow."""
    if color is None:
        color = BLUE if value > 0 else ORANGE
    radius = 0.30 + 0.032 * abs(value)
    rock = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.22)
    lab = txt(str(value), size=30, weight=BOLD, font=MONO)
    lab.move_to(rock.get_center())
    if value > 0:
        arr = Arrow(LEFT * 0.34, RIGHT * 0.34, color=color, buff=0,
                    stroke_width=5, max_tip_length_to_length_ratio=0.45)
    else:
        arr = Arrow(RIGHT * 0.34, LEFT * 0.34, color=color, buff=0,
                    stroke_width=5, max_tip_length_to_length_ratio=0.45)
    arr.next_to(rock, DOWN, buff=0.1)
    return VGroup(rock, lab, arr)


class AsteroidCollisionVideo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()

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

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        self.mark("01")
        badge = txt("LEETCODE 75   •   MEDIUM   •   STACK",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("735.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("Asteroid Collision", size=54, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Rocks fly left or right. Head-on, the smaller one breaks.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.4, 2.3).move_to([0, -0.1, 0])
        src = VGroup(*[asteroid(v) for v in [8, -4, 6, -6, 3]])
        src.arrange(RIGHT, buff=0.42)
        src.move_to([-2.55, 0.22, 0])
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        arrow.move_to([1.55, 0.22, 0])
        dst = VGroup(*[asteroid(v, GREEN) for v in [8, 3]])
        dst.arrange(RIGHT, buff=0.42)
        dst.move_to([3.85, 0.22, 0])
        labels = VGroup(
            txt("asteroids = [8, -4, 6, -6, 3]", size=23, color=BLUE,
                font=MONO),
            txt("return [8, 3]", size=23, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.1)
        labels.move_to([0.1, -0.82, 0])

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Sign is direction, size is strength. Collisions break rocks.")
        self.wait(2.8)
        self.mark("02")
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.15) for a in src],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(arrow),
                  LaggedStart(*[FadeIn(a, shift=DOWN * 0.15) for a in dst],
                              lag_ratio=0.15, run_time=0.9),
                  FadeIn(labels))
        self.say("Eight crushes minus four; six and minus six destroy each other.")
        self.wait(3.0)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Positive flies right, negative flies left, all at one speed.",
                size=29),
            txt("Equal size head-on: both explode. Report the survivors.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.2, -2.25, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("Same speed, so only neighbours flying at each other can meet.")
        self.wait(3.0)
        self.clear(badge, title_row, hook, card, src, arrow, dst, labels,
                   problem)

    # -- (2)+(3) intuition and main animation ------------------------------
    def main_scene(self):
        self.mark("03")
        head = header("THE IDEA", "A stack of survivors")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        values = [8, -4, 6, -6, 3]
        step = 1.9
        x0 = -(len(values) - 1) * step / 2
        top_y, bot_y = 1.25, -1.0
        top_pos = [[x0 + k * step, top_y, 0] for k in range(len(values))]
        bot_pos = [[x0 + k * step, bot_y, 0] for k in range(len(values))]
        rocks = []
        for k, v in enumerate(values):
            a = asteroid(v)
            a.move_to(top_pos[k])
            rocks.append(a)
        slots = []
        for k in range(len(values)):
            sl = slot(1.05)
            sl.move_to([bot_pos[k][0], bot_y, 0])
            slots.append(sl)
        row_labels = VGroup(
            txt("incoming", size=23, color=ORANGE, weight=BOLD),
            txt("survivors", size=23, color=GREEN, weight=BOLD),
        )
        row_labels[0].move_to([-5.75, top_y, 0])
        row_labels[1].move_to([-5.75, bot_y, 0])
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.15) for a in rocks],
                              lag_ratio=0.1, run_time=0.9),
                  LaggedStart(*[FadeIn(sl) for sl in slots],
                              lag_ratio=0.1, run_time=0.9),
                  FadeIn(row_labels))
        self.say("Feed rocks in one by one. The stack holds current survivors.")
        self.wait(2.8)

        state = txt("survivors = [ ]", size=29, color=GREEN, weight=BOLD,
                    font=MONO)
        state.move_to([3.9, -2.3, 0])
        self.play(FadeIn(state), run_time=0.5)
        self.say("Only a leftward rock can crash into a rightward survivor.")
        self.wait(2.8)

        survivors = []      # mobjects, parallel to alive
        alive = []

        def set_state():
            nonlocal state
            new = txt("survivors = [" + ", ".join(str(v) for v in alive)
                      + "]", size=29, color=GREEN, weight=BOLD, font=MONO)
            new.move_to(state.get_center())
            self.play(FadeTransform(state, new), run_time=0.35)
            state = new

        def settle(k, caption):
            """Incoming rock k joins the survivors untouched."""
            self.say(caption)
            r = ring(rocks[k], BLUE)
            self.play(Create(r), run_time=0.3)
            flying = asteroid(values[k], GREEN)
            flying.move_to(top_pos[k])
            self.add(flying)
            self.play(flying.animate.move_to(bot_pos[len(survivors)]),
                      rocks[k].animate.set_opacity(0.25), FadeOut(r),
                      run_time=0.95, path_arc=-0.25)
            survivors.append(flying)
            alive.append(values[k])
            set_state()
            self.wait(0.9)

        def crash(k, caption, outcome):
            """Incoming leftward rock k meets the top survivor."""
            self.say(caption)
            top = survivors[-1]
            r = ring(rocks[k], ORANGE)
            self.play(Create(r), run_time=0.3)
            flying = asteroid(values[k])
            flying.move_to(top_pos[k])
            self.add(flying)
            meet = [top.get_center()[0] + 1.15, bot_y, 0]
            self.play(flying.animate.move_to(meet),
                      rocks[k].animate.set_opacity(0.25), FadeOut(r),
                      run_time=0.95, path_arc=-0.25)
            flash = txt("CRASH!", size=30, color=YELLOW, weight=BOLD)
            flash.move_to([(meet[0] + top.get_center()[0]) / 2, bot_y + 0.85, 0])
            self.play(FadeIn(flash, scale=1.4), run_time=0.4)
            self.wait(0.7)
            if outcome == "incoming_dies":
                cross = Cross(flying, stroke_color=ORANGE, stroke_width=6)
                self.play(Create(cross), run_time=0.45)
                self.play(FadeOut(flying, shift=DOWN * 0.25),
                          FadeOut(cross), FadeOut(flash), run_time=0.55)
            elif outcome == "both_die":
                c1 = Cross(flying, stroke_color=ORANGE, stroke_width=6)
                c2 = Cross(top, stroke_color=ORANGE, stroke_width=6)
                self.play(Create(c1), Create(c2), run_time=0.45)
                self.play(FadeOut(flying, shift=DOWN * 0.25),
                          FadeOut(top, shift=DOWN * 0.25),
                          FadeOut(c1), FadeOut(c2), FadeOut(flash),
                          run_time=0.55)
                survivors.pop()
                alive.pop()
            set_state()
            self.wait(0.9)

        self.mark("04")
        settle(0, "Eight flies right with nobody ahead. It settles.")
        crash(1, "Minus four flies left, into the eight. Eight is bigger…",
              "incoming_dies")
        self.say("…so minus four breaks, and eight flies on untouched.")
        self.wait(2.2)
        settle(2, "Six flies right, away from eight. No collision — it settles.")
        self.mark("05")
        crash(3, "Minus six meets the six: equal size, head-on…", "both_die")
        self.say("…so both explode. Eight is still the only survivor.")
        self.wait(2.2)
        settle(4, "Three flies right and settles beside the eight.")
        self.mark("06")
        self.say("No rocks left. The survivors, in order, are eight and three.")
        done_ring = SurroundingRectangle(
            VGroup(*survivors), color=GREEN, buff=0.16, stroke_width=4,
            corner_radius=0.18)
        self.play(Create(done_ring), run_time=0.55)
        set_state()
        self.wait(3.2)
        self.clear(head, VGroup(*rocks), VGroup(*slots),
                   VGroup(*survivors), row_labels, state, done_ring)

    # -- (4) edge cases -----------------------------------------------------
    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Same direction, and a chain crash")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        g1 = VGroup(*[asteroid(v) for v in [2, 4, 7]])
        g1.arrange(RIGHT, buff=0.55)
        g1.move_to([-2.3, 1.2, 0])
        l1 = txt("→  [2, 4, 7]  all survive", size=27, color=GREEN,
                 weight=BOLD, font=MONO)
        l1.next_to(g1, RIGHT, buff=0.55)
        note1 = txt("same direction, same speed: nobody ever catches up.",
                    size=26, color=MUTED)
        note1.move_to([-0.4, 0.28, 0])
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.12) for a in g1],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l1))
        self.say("All flying right: no meetings are possible at all.")
        self.wait(2.8)
        self.play(FadeIn(note1, shift=UP * 0.12), run_time=0.5)
        self.wait(1.9)

        g2 = VGroup(*[asteroid(v) for v in [10, 2, -5]])
        g2.arrange(RIGHT, buff=0.55)
        g2.move_to([-2.3, -0.85, 0])
        l2 = txt("→  [10]  only", size=27, color=ORANGE, weight=BOLD,
                 font=MONO)
        l2.next_to(g2, RIGHT, buff=0.55)
        note2 = txt("minus five breaks the two, then bounces off the ten.",
                    size=26, color=MUTED)
        note2.move_to([-0.4, -1.75, 0])
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.12) for a in g2],
                              lag_ratio=0.12, run_time=0.8), FadeIn(l2))
        self.say("One leftward rock can fight several survivors in a row.")
        self.wait(2.8)
        self.play(FadeIn(note2, shift=UP * 0.12), run_time=0.5)
        self.wait(2.4)
        self.clear(head, g1, l1, note1, g2, l2, note2)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Fight the top, then settle")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def asteroidCollision(asteroids):", YELLOW, 0),
            ("stack = []", GREEN, 1),
            ("for a in asteroids:", ORANGE, 1),
            ("while stack and a < 0 < stack[-1]:", INK, 2),
            ("if stack[-1] < -a: stack.pop(); continue", ORANGE, 3),
            ("if stack[-1] == -a: stack.pop()", ORANGE, 3),
            ("break", INK, 3),
            ("else:", INK, 2),
            ("stack.append(a)", GREEN, 3),
            ("return stack", BLUE, 1),
        ], height=4.15, size=23)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Each rock fights only while it flies left into a rightward top.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        self.wait(2.0)

        fight_box = SurroundingRectangle(
            VGroup(lines[3], lines[4], lines[5], lines[6]),
            color=ORANGE, buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(fight_box), run_time=0.55)
        self.say("Smaller top pops and the fight continues; equal pops both.")
        self.wait(3.2)
        self.mark("09")
        settle_box = SurroundingRectangle(
            VGroup(lines[7], lines[8], lines[9]),
            color=GREEN, buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(fight_box, settle_box), run_time=0.55)
        self.say("The while-else appends only if the rock never broke.")
        self.wait(3.2)
        self.play(FadeOut(settle_box), run_time=0.4)
        self.say("A bigger survivor triggers break — the newcomer is gone.")
        self.wait(3.0)
        self.clear(head, card, lines)

    # -- (6) complexity + recap -------------------------------------------
    def complexity_scene(self):
        self.mark("10")
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        time_card = cost_card("TIME", "O(n)",
                              "each rock pushed and popped once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(n)",
                               "the survivor stack", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("Linear time: every rock enters and leaves the stack once.")
        self.wait(2.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)

        row = VGroup(*[asteroid(v, GREEN) for v in [8, 3]])
        row.arrange(RIGHT, buff=0.5)
        row.move_to([-3.2, -1.3, 0])
        recap = txt("Leftward rocks fight the top;\nsurvivors settle.",
                    size=28, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.12) for a in row],
                              lag_ratio=0.12, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.say("Leftward rocks fight the top; survivors settle on the stack.")
        self.wait(2.8)
        end = txt("735. Asteroid Collision — solved.", size=30, color=MUTED)
        end.move_to([0, -2.45, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, row, recap, end, run_time=0.9)
        self.wait(0.4)
