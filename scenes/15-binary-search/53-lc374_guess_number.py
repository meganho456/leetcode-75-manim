"""
374. Guess Number Higher or Lower -- LeetCode 75, Batch 6 (Binary Search), seq 53.

Render a draft (720p) from the folder containing this file:
    manim -qm 53-lc374_guess_number.py GuessNumberVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 53-lc374_guess_number.py GuessNumberVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc374_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
)
BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"; INK = "#F4F7FF"
MUTED = "#9AA7C7"; BLUE = "#4DA3FF"; ORANGE = "#FF9F43"; GREEN = "#3DDC84"
YELLOW = "#FFD166"; RED = "#FF6B6B"; SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"

def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")

def panel(w, h):
    return RoundedRectangle(corner_radius=0.18, width=w, height=h,
                            stroke_color=PANEL_EDGE, stroke_width=2,
                            fill_color=PANEL, fill_opacity=0.92)

def caption_bar(text):
    bar = RoundedRectangle(corner_radius=0.16, width=12.4, height=0.66,
                           stroke_color=PANEL_EDGE, stroke_width=1.5,
                           fill_color="#0E1528", fill_opacity=0.95)
    bar.move_to([0, -3.42, 0]); t = txt(text, size=27)
    if t.width > 11.9: t.scale_to_fit_width(11.9)
    t.move_to(bar.get_center()); return VGroup(bar, t)

def header(kicker, title):
    k = txt(kicker, size=22, color=YELLOW, weight=BOLD)
    k.to_edge(LEFT, buff=0.65).shift(UP * 3.32)
    t = txt(title, size=40, weight=BOLD); t.next_to(k, DOWN, buff=0.12, aligned_edge=LEFT)
    if t.width > 12.4: t.scale_to_fit_width(12.4)
    rule = Line(LEFT * 6.45, RIGHT * 6.45, color=PANEL_EDGE, stroke_width=2)
    rule.next_to(t, DOWN, buff=0.22)
    return VGroup(k, t, rule)

def chip(value, color, size=0.62, font_size=30):
    box = RoundedRectangle(corner_radius=0.12, width=size, height=size,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=font_size, weight=BOLD, font=MONO)
    if lab.width > size - 0.08: lab.scale_to_fit_width(size - 0.08)
    lab.move_to(box.get_center()); return VGroup(box, lab)

def code_card(lines_spec, width=11.6, height=4.4, size=26):
    card = panel(width, height).move_to([0, -0.25, 0]); lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.45
    step = (height - 0.8) / max(len(lines_spec) - 1, 1)
    for k, (s, color, indent) in enumerate(lines_spec):
        line = txt(s, size=size, color=color, font=MONO)
        if line.width > width - 1.0: line.scale_to_fit_width(width - 1.0)
        line.move_to([0, top_y - k * step, 0])
        line.shift(RIGHT * (-(width / 2 - 0.45) + indent * 0.45 + line.width / 2))
        lines.add(line)
    return card, lines

def cost_card(title, big, note, color):
    card = panel(5.55, 2.25); note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0: note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=44, weight=BOLD), note_t).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center()); return VGroup(card, inner)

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
            anims.append(FadeOut(self.caption)); self.caption = None
        if anims: self.play(*anims, run_time=run_time)
    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=50, weight=BOLD)
        if title.width > 10.5: title.scale_to_fit_width(10.5)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=30, color=MUTED)
        if hook.width > 12.2: hook.scale_to_fit_width(12.2)
        hook.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        return badge, title_row, hook
    def wrap_up(self, end_text, recap_text, row_values, row_colors,
                time_big, time_note, space_big, space_note, caption):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        tc = cost_card("TIME", time_big, time_note, BLUE); tc.move_to([-2.95, 0.85, 0])
        sc = cost_card("EXTRA SPACE", space_big, space_note, ORANGE); sc.move_to([2.95, 0.85, 0])
        self.play(FadeIn(tc, shift=UP * 0.2), run_time=0.7)
        self.say(caption); self.wait(2.8)
        self.play(FadeIn(sc, shift=UP * 0.2), run_time=0.7); self.wait(1.8)
        row = VGroup(*[chip(v, c, 0.55) for v, c in zip(row_values, row_colors)]).arrange(RIGHT, buff=0.1)
        row.move_to([-3.2, -1.35, 0])
        recap = txt(recap_text, size=27, color=GREEN, weight=BOLD)
        recap.move_to([3.0, -1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(recap, shift=LEFT * 0.15))
        self.wait(2.8)
        end = txt(end_text, size=30, color=MUTED); end.move_to([0, -2.4, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6); self.wait(2.0)
        self.clear(head, tc, sc, row, recap, end, run_time=0.9); self.wait(0.4)

N = 20; PICK = 13
CELL = 0.54; GAP = 0.06; ROW_Y = 1.12
def cell_x(v):  # v in 1..20
    return -((N - 1) * (CELL + GAP)) / 2 + (v - 1) * (CELL + GAP)

def number_row(y=ROW_Y, color=BLUE):
    row = VGroup()
    for v in range(1, N + 1):
        c = chip(v, color, CELL, font_size=24)
        c.move_to([cell_x(v), y, 0]); row.add(c)
    return row

def bracket(lo, hi, y=ROW_Y + 0.62, color=YELLOW):
    x1 = cell_x(lo) - CELL / 2; x2 = cell_x(hi) + CELL / 2
    parts = [Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=5),
             Line([x1, y - 0.16, 0], [x1, y + 0.16, 0], color=color, stroke_width=5),
             Line([x2, y - 0.16, 0], [x2, y + 0.16, 0], color=color, stroke_width=5)]
    lab = txt(f"live interval  [{lo}, {hi}]", size=25, color=color, weight=BOLD, font=MONO)
    lab.move_to([(x1 + x2) / 2, y + 0.36, 0]); parts.append(lab)
    return VGroup(*parts)

class GuessNumberVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG; self.caption = None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("374. Guess Number Higher or Lower — solved.",
                     "Halve the interval;\ntrust the feedback.",
                     [10, 15, 12, 13], [BLUE, ORANGE, BLUE, GREEN],
                     "O(log n)", "each guess discards at least half the range",
                     "O(1)", "only low, high and mid are stored",
                     "Log n guesses, and constant extra space.")

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   BINARY SEARCH", "374.",
            "Guess Number Higher or Lower",
            "A secret pick hides in [1, n] — every guess says higher or lower.")
        self.say("Find the secret number using only higher-or-lower feedback.")
        self.wait(4.4)
        self.mark("02")
        card = panel(12.3, 3.1).move_to([0, -0.75, 0])
        row = number_row(y=0.05)
        star = txt("pick = 13", size=26, color=GREEN, weight=BOLD, font=MONO)
        star.move_to([cell_x(PICK), 0.72, 0])
        star_arrow = Arrow([cell_x(PICK), 0.5, 0], [cell_x(PICK), 0.38, 0],
                           color=GREEN, stroke_width=4, buff=0)
        api = txt("guess(x)  →   1: pick is higher    -1: pick is lower    0: correct",
                  size=27, color=YELLOW, weight=BOLD, font=MONO)
        if api.width > 11.8: api.scale_to_fit_width(11.8)
        api.move_to([0, -1.05, 0])
        note = txt("n = 20. You can see the pick; the algorithm cannot.",
                   size=25, color=MUTED)
        note.move_to([0, -1.72, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.04, run_time=1.0),
                  FadeIn(star), Create(star_arrow), FadeIn(note))
        self.say("Our example: n is 20 and the secret pick is 13.")
        self.wait(2.6)
        self.play(FadeIn(api, shift=UP * 0.12), run_time=0.6)
        self.say("guess(x) replies 1, -1, or 0 — higher, lower, correct.")
        self.wait(3.4)
        self.clear(badge, title_row, hook, card, row, star, star_arrow, api, note)

    def main_scene(self):
        head = header("THE IDEA", "Guess the middle, discard half")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        idea = txt("invariant: the pick always stays inside [lo, hi]",
                   size=30, color=YELLOW, weight=BOLD, font=MONO)
        idea.move_to([0, 2.18, 0])
        preview_row = number_row(y=0.72)
        preview_br = bracket(1, 20, y=1.34)
        self.play(FadeIn(idea, shift=UP * 0.12), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in preview_row], lag_ratio=0.03, run_time=0.9),
                  Create(preview_br))
        self.say("One-by-one could take 20 guesses. The middle discards half.")
        self.wait(5.2)
        self.play(FadeOut(idea), FadeOut(preview_row), FadeOut(preview_br), run_time=0.45)
        # live stage
        row = number_row()
        br = bracket(1, 20)
        status_card = panel(10.6, 2.15).move_to([0, -1.55, 0])
        self.mark("04")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in row],
                              lag_ratio=0.03, run_time=0.9),
                  Create(br), FadeIn(status_card))
        marker = txt("▲ mid", size=25, color=ORANGE, weight=BOLD, font=MONO)
        status = [None]
        ring = [None]
        def set_status(lines):
            g = VGroup(*[txt(s, size=29, color=c, weight=BOLD, font=MONO)
                         for s, c in lines]).arrange(DOWN, buff=0.28)
            g.move_to([0, -1.55, 0])
            if status[0] is None:
                self.play(FadeIn(g, shift=UP * 0.12), run_time=0.5)
            else:
                self.play(FadeTransform(status[0], g), run_time=0.5)
            status[0] = g
        def guess_step(mid, reply, caption, new_lo, new_hi, dim_range, wait=1.7):
            nonlocal br
            self.say(caption)
            marker.move_to([cell_x(mid), ROW_Y - 0.62, 0])
            new_ring = SurroundingRectangle(row[mid - 1], color=ORANGE, buff=0.06,
                                            stroke_width=4, corner_radius=0.08)
            anims = [FadeIn(marker, shift=UP * 0.12), Create(new_ring)]
            if ring[0] is not None: anims.append(FadeOut(ring[0]))
            self.play(*anims, run_time=0.6)
            ring[0] = new_ring
            word = {1: "pick is higher", -1: "pick is lower", 0: "correct!"}[reply]
            col = {1: BLUE, -1: RED, 0: GREEN}[reply]
            set_status([(f"guess({mid})  →  {reply}   ({word})", col)])
            self.wait(wait)
            if dim_range is not None:
                a, b = dim_range
                self.play(*[row[v - 1].animate.set_opacity(0.22)
                            for v in range(a, b + 1)], run_time=0.7)
                new_br = bracket(new_lo, new_hi)
                self.play(FadeTransform(br, new_br), FadeOut(marker), run_time=0.7)
                br = new_br
                set_status([(f"discard [{a}, {b}]", MUTED),
                            (f"lo = {new_lo}    hi = {new_hi}", YELLOW)])
                self.wait(1.5)
        set_status([("lo = 1    hi = 20    mid = (1 + 20) // 2 = 10", YELLOW)])
        self.say("Start: lo 1, hi 20, so the first guess is the middle, 10.")
        self.wait(2.4)
        guess_step(10, 1, "guess(10) says higher — everything up to 10 is gone.",
                   11, 20, (1, 10))
        self.mark("05")
        set_status([("lo = 11    hi = 20    mid = 15", YELLOW)])
        self.say("The interval shrank to [11, 20]. Next middle: 15.")
        self.wait(1.8)
        guess_step(15, -1, "guess(15) says lower — 15 through 20 are gone.",
                   11, 14, (15, 20))
        set_status([("lo = 11    hi = 14    mid = 12", YELLOW)])
        self.say("Now [11, 14], middle 12 — still too low.")
        self.wait(1.8)
        guess_step(12, 1, "guess(12) says higher. Only 13 and 14 remain.",
                   13, 14, (11, 12))
        self.mark("06")
        set_status([("lo = 13    hi = 14    mid = 13", YELLOW)])
        self.say("Middle of [13, 14] is 13 itself.")
        self.wait(1.8)
        guess_step(13, 0, "guess(13) returns 0 — found in 4 guesses, not 13.",
                   13, 14, None, wait=1.6)
        green_ring = SurroundingRectangle(row[PICK - 1], color=GREEN, buff=0.12,
                                          stroke_width=5, corner_radius=0.1)
        self.play(FadeTransform(ring[0], green_ring), FadeOut(marker), run_time=0.6)
        ring[0] = green_ring
        set_status([("return 13", GREEN),
                    ("the pick was inside [lo, hi] at every step", MUTED)])
        self.say("The invariant held: the pick never left the interval.")
        self.wait(2.8)
        self.clear(head, row, br, status_card, status[0], ring[0])

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Tiny ranges and safe midpoints")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cols = [
            ("n = 1", [1], "guess(1) → 0", "first guess must hit", BLUE),
            ("pick at an end", [1, 20], "lo and hi close in", "1 or n is still found", ORANGE),
            ("midpoint", [], "lo + (hi - lo) // 2", "no overflow in fixed width", GREEN),
        ]
        groups = []
        for j, (title, vals, result, note, color) in enumerate(cols):
            x = -4.15 + 4.15 * j
            card = panel(3.85, 3.9).move_to([x, -0.35, 0])
            t = txt(title, size=29, color=color, weight=BOLD, font=MONO)
            t.move_to([x, 1.05, 0])
            parts = [card, t]
            if vals:
                r = VGroup(*[chip(v, color, 0.62) for v in vals]).arrange(RIGHT, buff=0.16)
                r.move_to([x, 0.25, 0]); parts.append(r)
            else:
                f = txt("(lo + hi) // 2 ?", size=26, color=RED, weight=BOLD, font=MONO)
                f.move_to([x, 0.25, 0]); parts.append(f)
            res = txt(result, size=24, color=YELLOW, weight=BOLD, font=MONO)
            if res.width > 3.5: res.scale_to_fit_width(3.5)
            res.move_to([x, -0.65, 0]); parts.append(res)
            n = txt(note, size=24, color=MUTED)
            if n.width > 3.5: n.scale_to_fit_width(3.5)
            n.move_to([x, -1.45, 0]); parts.append(n)
            g = VGroup(*parts); groups.append(g)
            self.play(FadeIn(g, shift=UP * 0.18), run_time=0.75)
            self.wait(1.0)
        self.say("n of 1 hits at once; endpoints work; use the safe midpoint.")
        self.wait(3.6)
        self.clear(head, *groups)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Shrink [lo, hi] until guess says 0")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def guessNumber(n):", YELLOW, 0),
            ("lo, hi = 1, n", INK, 1),
            ("while lo <= hi:", BLUE, 1),
            ("mid = lo + (hi - lo) // 2", ORANGE, 2),
            ("reply = guess(mid)", ORANGE, 2),
            ("if reply == 0:", GREEN, 2),
            ("return mid", GREEN, 3),
            ("if reply < 0:      # guess too high", RED, 2),
            ("hi = mid - 1", RED, 3),
            ("else:              # guess too low", BLUE, 2),
            ("lo = mid + 1", BLUE, 3),
        ], height=4.6, size=26)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Keep lo and hi live, and guess the midpoint each round.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.18, run_time=2.4))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[3], lines[4]), color=ORANGE,
                                   buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55); self.wait(2.6)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[5], lines[6], lines[7], lines[8],
                                           lines[9], lines[10]),
                                    color=GREEN, buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Negative reply: hi moves down. Positive: lo moves up. Zero: return.")
        self.wait(3.8)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Each reply deletes half the candidates. That is the trick.")
        self.wait(2.8)
        self.clear(head, card, lines)
