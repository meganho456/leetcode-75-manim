"""
2300. Successful Pairs of Spells and Potions -- LeetCode 75, Batch 6 (Binary Search), seq 53.

Render a draft (720p) from the folder containing this file:
    manim -qm 54-lc2300_successful_pairs.py SuccessfulPairsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 54-lc2300_successful_pairs.py SuccessfulPairsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2300_narration_script.md onto this render. That voice is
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
    big_t = txt(big, size=44, weight=BOLD)
    if big_t.width > 5.0: big_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   big_t, note_t).arrange(DOWN, buff=0.2)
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


SPELLS = [4, 2, 7]
POTIONS_RAW = [5, 1, 3, 2, 6]
POTIONS = [1, 2, 3, 5, 6]
SUCCESS = 12
PX = [-3.6, -1.8, 0.0, 1.8, 3.6]   # sorted-potion chip centres
PY = 1.35

def potion_row(values, colors, y=PY, size=0.95):
    row = VGroup()
    for v, c, x in zip(values, colors, PX):
        ch = chip(v, c, size, font_size=38)
        ch.move_to([x, y, 0]); row.add(ch)
    return row

def index_labels(y=PY - 0.78):
    g = VGroup()
    for i, x in enumerate(PX):
        t = txt(f"[{i}]", size=24, color=MUTED, font=MONO)
        t.move_to([x, y, 0]); g.add(t)
    return g

class SuccessfulPairsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG; self.caption = None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("2300. Successful Pairs of Spells and Potions — solved.",
                     "Sort once, threshold\nthe spell, count suffix.",
                     POTIONS, [MUTED, BLUE, GREEN, GREEN, GREEN],
                     "O(n log n + m log n)", "sort potions once, bisect per spell",
                     "O(m)", "the answer list; potions sort in place",
                     "Sort once, then one binary search per spell.")

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY SEARCH", "2300.",
            "Successful Pairs of Spells and Potions",
            "For each spell, how many potions reach the success threshold?")
        self.say("Count, per spell, the potions strong enough to succeed.")
        self.wait(5.6)
        self.mark("02")
        card = panel(12.3, 3.1).move_to([0, -0.75, 0])
        spells = VGroup(*[chip(v, ORANGE, 0.8, font_size=34) for v in SPELLS]).arrange(RIGHT, buff=0.25)
        spells.move_to([-3.6, 0.1, 0])
        sl = txt("spells", size=25, color=ORANGE, weight=BOLD, font=MONO)
        sl.move_to([-3.6, -0.72, 0])
        potions = VGroup(*[chip(v, BLUE, 0.72, font_size=32) for v in POTIONS_RAW]).arrange(RIGHT, buff=0.18)
        potions.move_to([2.9, 0.1, 0])
        pl = txt("potions", size=25, color=BLUE, weight=BOLD, font=MONO)
        pl.move_to([2.9, -0.72, 0])
        rule = txt("success = 12      pair works when spell × potion ≥ 12",
                   size=28, color=YELLOW, weight=BOLD, font=MONO)
        if rule.width > 11.8: rule.scale_to_fit_width(11.8)
        rule.move_to([0, -1.55, 0])
        self.play(FadeIn(card), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in spells],
                              lag_ratio=0.12, run_time=0.8),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in potions],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(sl), FadeIn(pl))
        self.say("Spells 4, 2, 7. Potions 5, 1, 3, 2, 6. Success is 12.")
        self.wait(2.8)
        self.play(FadeIn(rule, shift=UP * 0.12), run_time=0.6)
        self.say("A pair succeeds when spell times potion reaches 12.")
        self.wait(3.2)
        self.clear(badge, title_row, hook, card, spells, sl, potions, pl, rule)

    def main_scene(self):
        head = header("THE IDEA", "Sort potions once, then find a threshold")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        idea = txt("spell × potion ≥ success   ⇔   potion ≥ ceil(success / spell)",
                   size=30, color=YELLOW, weight=BOLD, font=MONO)
        if idea.width > 12.2: idea.scale_to_fit_width(12.2)
        idea.move_to([0, 2.0, 0])
        raw = potion_row(POTIONS_RAW, [BLUE] * 5, y=0.55, size=0.85)
        raw_lab = txt("potions as given", size=24, color=MUTED, font=MONO)
        raw_lab.move_to([0, -0.25, 0])
        self.play(FadeIn(idea, shift=UP * 0.12), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in raw],
                              lag_ratio=0.1, run_time=0.8), FadeIn(raw_lab))
        self.say("Every pair is wasteful. Turn the product into a minimum potion.")
        self.wait(2.4)
        sorted_row = potion_row(POTIONS, [BLUE] * 5, y=0.55, size=0.85)
        sort_lab = txt("sorted potions: every success is a suffix",
                       size=26, color=GREEN, weight=BOLD, font=MONO)
        sort_lab.move_to([0, -0.25, 0])
        self.play(FadeTransform(raw, sorted_row), FadeTransform(raw_lab, sort_lab),
                  run_time=0.9)
        self.say("Sorted once, the working potions always form a suffix.")
        self.wait(2.6)
        self.play(FadeOut(idea), FadeOut(sorted_row), FadeOut(sort_lab), run_time=0.45)
        # live stage
        row = potion_row(POTIONS, [BLUE] * 5)
        idx = index_labels()
        status_card = panel(10.6, 1.95).move_to([0, -1.35, 0])
        ans_lab = txt("answer", size=25, color=GREEN, weight=BOLD, font=MONO)
        ans_lab.move_to([-2.6, -2.72, 0])
        ans_slots = VGroup()
        for i in range(3):
            s = chip("?", MUTED, 0.62, font_size=28)
            s.move_to([-1.5 + i * 0.85, -2.72, 0]); ans_slots.add(s)
        self.mark("04")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in row],
                              lag_ratio=0.1, run_time=0.8),
                  FadeIn(idx), FadeIn(status_card), FadeIn(ans_lab), FadeIn(ans_slots))
        status = [None]
        marker = txt("▲", size=30, color=ORANGE, weight=BOLD)
        def set_status(lines):
            g = VGroup(*[txt(s, size=29, color=c, weight=BOLD, font=MONO)
                         for s, c in lines]).arrange(DOWN, buff=0.26)
            g.move_to([0, -1.35, 0])
            if status[0] is None:
                self.play(FadeIn(g, shift=UP * 0.12), run_time=0.5)
            else:
                self.play(FadeTransform(status[0], g), run_time=0.5)
            status[0] = g
        def paint_suffix(first, color=GREEN):
            # rebuild whole row with new colours and transform
            colors = [color if i >= first else MUTED for i in range(5)]
            new_row = potion_row(POTIONS, colors)
            self.play(FadeTransform(row, new_row), run_time=0.7)
            return new_row
        def fill_answer(slot, value):
            new = chip(value, GREEN, 0.62, font_size=30)
            new.move_to(ans_slots[slot].get_center())
            self.play(FadeTransform(ans_slots[slot], new), run_time=0.55)
            ans_slots[slot] = new
        # spell 4: need 3, bisect walk mid=2 then mid=1
        set_status([("spell = 4    need = ceil(12 / 4) = 3", ORANGE),
                    ("find first potion ≥ 3", YELLOW)])
        self.say("Spell 4 needs a potion of at least 3. Binary-search for it.")
        self.wait(2.2)
        marker.move_to([PX[2], PY - 1.25, 0])
        mid_lab = txt("mid = 2 → potion 3 ≥ 3, search left", size=27,
                      color=ORANGE, weight=BOLD, font=MONO)
        mid_lab.move_to([0, -0.10, 0])
        ring = SurroundingRectangle(row[2], color=ORANGE, buff=0.07,
                                    stroke_width=4, corner_radius=0.1)
        self.play(FadeIn(marker, shift=UP * 0.12), Create(ring), FadeIn(mid_lab),
                  run_time=0.65)
        self.say("Middle potion is 3 — strong enough, so search left of it.")
        self.wait(2.0)
        ring2 = SurroundingRectangle(row[1], color=ORANGE, buff=0.07,
                                     stroke_width=4, corner_radius=0.1)
        mid_lab2 = txt("mid = 1 → potion 2 < 3, search right",
                       size=27, color=RED, weight=BOLD, font=MONO)
        mid_lab2.move_to([0, -0.10, 0])
        self.play(marker.animate.move_to([PX[1], PY - 1.25, 0]),
                  FadeTransform(ring, ring2),
                  FadeTransform(mid_lab, mid_lab2),
                  run_time=0.8)
        ring = ring2; mid_lab = mid_lab2
        self.say("Potion 2 is too weak. The first strong potion is index 2.")
        self.wait(2.0)
        self.play(FadeOut(marker), FadeOut(ring), FadeOut(mid_lab), run_time=0.45)
        row = paint_suffix(2)
        self.mark("05")
        set_status([("first index = 2    count = 5 - 2 = 3", GREEN),
                    ("4×3=12   4×5=20   4×6=24", MUTED)])
        fill_answer(0, 3)
        self.say("The suffix from index 2 works: spell 4 scores 3.")
        self.wait(2.4)
        # spell 2: need 6, index 4
        set_status([("spell = 2    need = ceil(12 / 2) = 6", ORANGE),
                    ("first potion ≥ 6 is at index 4", YELLOW)])
        self.say("Spell 2 needs a potion of 6. Only the last one qualifies.")
        self.wait(2.0)
        marker.move_to([PX[4], PY - 1.25, 0])
        self.play(FadeIn(marker, shift=UP * 0.12), run_time=0.5)
        row = paint_suffix(4)
        self.play(FadeOut(marker), run_time=0.4)
        set_status([("count = 5 - 4 = 1", GREEN), ("2 × 6 = 12", MUTED)])
        fill_answer(1, 1)
        self.say("One success for spell 2. The answer is 3, 1, so far.")
        self.wait(2.2)
        # spell 7: need 2, index 1
        self.mark("06")
        set_status([("spell = 7    need = ceil(12 / 7) = 2", ORANGE),
                    ("first potion ≥ 2 is at index 1", YELLOW)])
        self.say("Spell 7 needs just 2, since 7 times 2 is 14.")
        self.wait(2.0)
        marker.move_to([PX[1], PY - 1.25, 0])
        self.play(FadeIn(marker, shift=UP * 0.12), run_time=0.5)
        row = paint_suffix(1)
        self.play(FadeOut(marker), run_time=0.4)
        set_status([("count = 5 - 1 = 4", GREEN),
                    ("answer = [3, 1, 4]", GREEN)])
        fill_answer(2, 4)
        self.say("Four potions qualify. Final answer: 3, 1, 4.")
        self.wait(2.8)
        self.clear(head, row, idx, status_card, status[0], ans_lab, ans_slots)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Equality, impossible needs, duplicates")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cols = [
            ("exact equality", [3], "4 × 3 = 12 counts", "≥ includes the boundary", BLUE),
            ("need too high", [6], "need 13 → index 5", "count = 5 - 5 = 0", ORANGE),
            ("duplicates", [3, 3, 3], "bisect_left → index 0", "every duplicate counts", GREEN),
        ]
        groups = []
        for j, (title, vals, result, note, color) in enumerate(cols):
            x = -4.15 + 4.15 * j
            card = panel(3.85, 3.9).move_to([x, -0.35, 0])
            t = txt(title, size=29, color=color, weight=BOLD, font=MONO)
            if t.width > 3.5: t.scale_to_fit_width(3.5)
            t.move_to([x, 1.05, 0])
            r = VGroup(*[chip(v, color, 0.62) for v in vals]).arrange(RIGHT, buff=0.14)
            r.move_to([x, 0.25, 0])
            res = txt(result, size=24, color=YELLOW, weight=BOLD, font=MONO)
            if res.width > 3.5: res.scale_to_fit_width(3.5)
            res.move_to([x, -0.65, 0])
            n = txt(note, size=24, color=MUTED)
            if n.width > 3.5: n.scale_to_fit_width(3.5)
            n.move_to([x, -1.45, 0])
            g = VGroup(card, t, r, res, n); groups.append(g)
            self.play(FadeIn(g, shift=UP * 0.18), run_time=0.75)
            self.wait(1.0)
        self.say("Equality counts, impossible needs give zero, duplicates all count.")
        self.wait(3.6)
        self.clear(head, *groups)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Sort, threshold, bisect, count the suffix")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("from bisect import bisect_left", MUTED, 0),
            ("def successfulPairs(spells, potions, success):", YELLOW, 0),
            ("potions.sort()", BLUE, 1),
            ("ans = []", INK, 1),
            ("for s in spells:", BLUE, 1),
            ("need = (success + s - 1) // s", ORANGE, 2),
            ("i = bisect_left(potions, need)", ORANGE, 2),
            ("ans.append(len(potions) - i)", GREEN, 2),
            ("return ans", GREEN, 1),
        ], height=4.3, size=27)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Sort the potions, then compute each spell's minimum potion.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.2, run_time=2.2))
        self.wait(2.0)
        box = SurroundingRectangle(lines[5], color=ORANGE, buff=0.1,
                                   stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Ceiling division gives the need, with no floating point.")
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[6], lines[7]), color=GREEN,
                                    buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Bisect left finds the first strong potion; count the suffix.")
        self.wait(3.6)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("One sort, then a binary search per spell. That is it.")
        self.wait(2.8)
        self.clear(head, card, lines)
