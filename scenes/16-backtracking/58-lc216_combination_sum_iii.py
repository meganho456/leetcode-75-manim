"""
216. Combination Sum III -- LeetCode 75, Batch 6 (Backtracking), seq 58.

Render a draft (720p) from the folder containing this file:
    manim -qm 58-lc216_combination_sum_iii.py CombinationSumIIIVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 58-lc216_combination_sum_iii.py CombinationSumIIIVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc216_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
)
BG="#0B1020"; PANEL="#151D33"; PANEL_EDGE="#2A3656"; INK="#F4F7FF"
MUTED="#9AA7C7"; BLUE="#4DA3FF"; ORANGE="#FF9F43"; GREEN="#3DDC84"
YELLOW="#FFD166"; RED="#FF6B6B"; SANS="Noto Sans"; MONO="DejaVu Sans Mono"
def txt(s,size=30,color=INK,weight=None,font=SANS):
    return Text(s,font=font,font_size=size,color=color,weight=weight if weight else "NORMAL")
def panel(w,h):
    return RoundedRectangle(corner_radius=0.18,width=w,height=h,stroke_color=PANEL_EDGE,stroke_width=2,fill_color=PANEL,fill_opacity=0.92)
def caption_bar(text):
    bar=RoundedRectangle(corner_radius=0.16,width=12.4,height=0.66,stroke_color=PANEL_EDGE,stroke_width=1.5,fill_color="#0E1528",fill_opacity=0.95)
    bar.move_to([0,-3.42,0]); t=txt(text,size=27)
    if t.width>11.9: t.scale_to_fit_width(11.9)
    t.move_to(bar.get_center()); return VGroup(bar,t)
def header(kicker,title):
    k=txt(kicker,size=22,color=YELLOW,weight=BOLD); k.to_edge(LEFT,buff=0.65).shift(UP*3.32)
    t=txt(title,size=40,weight=BOLD); t.next_to(k,DOWN,buff=0.12,aligned_edge=LEFT)
    if t.width>12.4: t.scale_to_fit_width(12.4)
    rule=Line(LEFT*6.45,RIGHT*6.45,color=PANEL_EDGE,stroke_width=2); rule.next_to(t,DOWN,buff=0.22)
    return VGroup(k,t,rule)
def chip(value,color,size=0.62):
    box=RoundedRectangle(corner_radius=0.12,width=size,height=size,stroke_color=color,stroke_width=3,fill_color=color,fill_opacity=0.16)
    lab=txt(str(value),size=30,weight=BOLD,font=MONO)
    if lab.width>size-0.08: lab.scale_to_fit_width(size-0.08)
    lab.move_to(box.get_center()); return VGroup(box,lab)
def tnode(value,color=BLUE,radius=0.38):
    circ=Circle(radius=radius,stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.16)
    lab=txt(str(value),size=30,weight=BOLD,font=MONO)
    if lab.width>radius*1.7: lab.scale_to_fit_width(radius*1.7)
    lab.move_to(circ.get_center()); return VGroup(circ,lab)
def code_card(lines_spec,width=11.6,height=4.1,size=25):
    card=panel(width,height).move_to([0,-0.2,0]); lines=VGroup()
    top_y=card.get_center()[1]+height/2-0.45
    step=(height-0.8)/max(len(lines_spec)-1,1)
    for k,(s,color,indent) in enumerate(lines_spec):
        line=txt(s,size=size,color=color,font=MONO)
        if line.width>width-1.0: line.scale_to_fit_width(width-1.0)
        line.move_to([0,top_y-k*step,0])
        line.shift(RIGHT*(-(width/2-0.45)+indent*0.45+line.width/2)); lines.add(line)
    return card,lines
def cost_card(title,big,note,color):
    card=panel(5.55,2.25); note_t=txt(note,size=23,color=MUTED)
    if note_t.width>5.0: note_t.scale_to_fit_width(5.0)
    inner=VGroup(txt(title,size=27,color=color,weight=BOLD),txt(big,size=44,weight=BOLD),note_t).arrange(DOWN,buff=0.2)
    inner.move_to(card.get_center()); return VGroup(card,inner)
class BaseVideo(Scene):
    def mark(self,label):
        if os.environ.get("LC_MARK"): print(f"MARK {label} {self.time:.2f}",flush=True)
    def say(self,text,run_time=0.45):
        new=caption_bar(text)
        if self.caption is None: self.play(FadeIn(new,shift=UP*0.15),run_time=run_time)
        else: self.play(FadeTransform(self.caption,new),run_time=run_time)
        self.caption=new
    def clear(self,*groups,run_time=0.6):
        anims=[FadeOut(g,shift=UP*0.2) for g in groups if g is not None]
        if self.caption is not None: anims.append(FadeOut(self.caption)); self.caption=None
        if anims: self.play(*anims,run_time=run_time)
    def title_card(self,badge_text,num_text,title_text,hook_text):
        badge=txt(badge_text,size=23,color=YELLOW,weight=BOLD); badge.move_to([0,2.95,0])
        num=txt(num_text,size=40,color=YELLOW,weight=BOLD,font=MONO)
        title=txt(title_text,size=50,weight=BOLD)
        if title.width>10.5: title.scale_to_fit_width(10.5)
        title_row=VGroup(num,title).arrange(RIGHT,buff=0.35); title_row.move_to([0,2.15,0])
        hook=txt(hook_text,size=30,color=MUTED)
        if hook.width>12.2: hook.scale_to_fit_width(12.2)
        hook.move_to([0,1.38,0])
        self.play(FadeIn(badge,shift=DOWN*0.2),run_time=0.6)
        self.play(Write(title_row),run_time=1.1)
        self.play(FadeIn(hook,shift=UP*0.15),run_time=0.6)
        return badge,title_row,hook
    def wrap_up(self,end_text,recap_text,row_values,row_colors,time_big,time_note,space_big,space_note,caption):
        head=header("WRAP-UP","Cost and the pattern to remember")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        tc=cost_card("TIME",time_big,time_note,BLUE); tc.move_to([-2.95,0.85,0])
        sc=cost_card("EXTRA SPACE",space_big,space_note,ORANGE); sc.move_to([2.95,0.85,0])
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(2.8)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(1.8)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.2,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([3.0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(2.8)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.0)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)


CAND_X = [-5.2 + 1.3 * i for i in range(9)]
CAND_Y = 1.5
SLOT_X = [-4.7, -3.35, -2.0]
SLOT_Y = -0.45


def wide_chip(value, color, w=1.5, h=0.62):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=28, weight=BOLD, font=MONO)
    if lab.width > w - 0.12:
        lab.scale_to_fit_width(w - 0.12)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


class CombinationSumIIIVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "216. Combination Sum III — solved.",
            "Increasing path, pruned early:\nchoose, explore, undo.",
            ["1", "2", "4"],
            [GREEN, GREEN, GREEN],
            "O(k · C(9,k))", "at most C(9,k) increasing paths to explore",
            "O(k)", "the path and call stack, besides the output",
            "k times nine-choose-k time; k extra space.")

    def cand_row(self, states):
        """states: dict value -> color name key in palette below."""
        palette = {"blue": BLUE, "green": GREEN, "orange": ORANGE,
                   "red": RED, "muted": MUTED}
        row = VGroup()
        for v in range(1, 10):
            st = states.get(v, "blue")
            c = chip(v, palette[st], 0.72)
            c.move_to([CAND_X[v - 1], CAND_Y, 0])
            if st in ("red", "muted"):
                c.set_opacity(0.45)
            row.add(c)
            if st == "red":
                x = txt("✗", size=34, color=RED, weight=BOLD, font=MONO)
                x.move_to([CAND_X[v - 1], CAND_Y + 0.55, 0])
                row.add(x)
        return row

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BACKTRACKING", "216.",
            "Combination Sum III",
            "Pick k distinct numbers from 1 to 9 that add up to exactly n.")
        self.say("Pick k distinct numbers from one to nine, summing to exactly n.")
        self.wait(4.3)
        self.mark("02")
        card = panel(11.9, 3.1).move_to([0, -0.65, 0])
        self.play(FadeIn(card), run_time=0.5)
        params = txt("k = 3      n = 7", size=36, color=YELLOW, weight=BOLD, font=MONO)
        params.move_to([0, 0.35, 0])
        row = VGroup(*[chip(v, BLUE, 0.66) for v in range(1, 10)]).arrange(RIGHT, buff=0.16)
        row.move_to([0, -0.55, 0])
        self.play(FadeIn(params),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.07, run_time=0.9))
        self.say("Our example: k equals three, n equals seven.")
        self.wait(2.0)
        ans = wide_chip("[1, 2, 4]", GREEN, w=2.1, h=0.72)
        ans.move_to([-1.6, -1.65, 0])
        note = txt("1 + 2 + 4 = 7 — the only triple", size=28, color=GREEN,
                   weight=BOLD, font=MONO)
        note.move_to([2.2, -1.65, 0])
        self.play(FadeIn(ans, shift=UP * 0.15), FadeIn(note), run_time=0.7)
        self.say("Only one triple works: one, two, four. Now we find it by search.")
        self.wait(3.4)
        self.clear(badge, title_row, hook, card, params, row, ans, note)

    def main_scene(self):
        head = header("BACKTRACKING", "An increasing path, pruned early")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        idea = txt("path only grows upward  →  no repeats, no permutations",
                   size=29, color=YELLOW, weight=BOLD, font=MONO)
        idea.move_to([0, 2.05, 0])
        preview = VGroup(*[chip(v, GREEN, 0.72) for v in [1, 2, 4]]).arrange(RIGHT, buff=0.25)
        preview.move_to([0, 0.9, 0])
        mantra = txt("choose  →  explore  →  undo     (+ prune)", size=30,
                     color=ORANGE, weight=BOLD, font=MONO)
        mantra.move_to([0, -0.15, 0])
        self.play(FadeIn(idea, shift=UP * 0.12), run_time=0.6)
        self.say("Build an increasing path: nothing repeats, and permutations never appear.")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in preview],
                              lag_ratio=0.25, run_time=0.9), FadeIn(mantra))
        self.wait(4.4)
        self.play(FadeOut(idea), FadeOut(preview), FadeOut(mantra), run_time=0.45)

        # stage: candidates, path panel, collected panel, status line
        cand_lab = txt("candidates — always try upward from start", size=24,
                       color=MUTED, weight=BOLD, font=MONO)
        cand_lab.move_to([0, 2.4, 0])
        row = self.cand_row({})
        ppanel = panel(6.3, 2.3).move_to([-3.0, -0.45, 0])
        plab = txt("path (k = 3)", size=25, color=ORANGE, weight=BOLD, font=MONO)
        plab.move_to([-4.6, 0.35, 0])
        slots = VGroup()
        for x in SLOT_X:
            s = RoundedRectangle(corner_radius=0.12, width=0.78, height=0.78,
                                 stroke_color=MUTED, stroke_width=2)
            s.move_to([x, SLOT_Y, 0])
            slots.add(s)
        sum_mob = txt("sum = 0 / 7", size=30, color=YELLOW, weight=BOLD, font=MONO)
        sum_mob.move_to([-0.3, SLOT_Y, 0])
        rpanel = panel(5.1, 2.3).move_to([3.6, -0.45, 0])
        rlab = txt("collected", size=25, color=GREEN, weight=BOLD, font=MONO)
        rlab.move_to([3.6, 0.35, 0])
        empty = txt("(nothing yet)", size=24, color=MUTED, font=MONO)
        empty.move_to([3.6, SLOT_Y, 0])
        status = txt("start = 1", size=30, color=INK, weight=BOLD, font=MONO)
        status.move_to([0, -2.15, 0])
        self.play(FadeIn(cand_lab), FadeIn(row), FadeIn(ppanel), FadeIn(plab),
                  FadeIn(slots), FadeIn(sum_mob), FadeIn(rpanel), FadeIn(rlab),
                  FadeIn(empty), FadeIn(status), run_time=0.9)

        st = {"row": row, "sum": sum_mob, "status": status, "path": [], "vals": []}

        def set_row(states):
            new = self.cand_row(states)
            self.play(FadeTransform(st["row"], new), run_time=0.45)
            st["row"] = new

        def set_status(text, color=INK):
            new = txt(text, size=30, color=color, weight=BOLD, font=MONO)
            if new.width > 12.2:
                new.scale_to_fit_width(12.2)
            new.move_to([0, -2.15, 0])
            self.play(FadeTransform(st["status"], new), run_time=0.4)
            st["status"] = new

        def set_sum(total):
            new = txt(f"sum = {total} / 7", size=30, color=YELLOW,
                      weight=BOLD, font=MONO)
            new.move_to([-0.3, SLOT_Y, 0])
            self.play(FadeTransform(st["sum"], new), run_time=0.35)
            st["sum"] = new

        def choose(v, states, status_text, color=INK):
            set_row(states)
            c = chip(v, ORANGE, 0.72)
            c.move_to([CAND_X[v - 1], CAND_Y, 0])
            self.play(FadeIn(c), run_time=0.25)
            slot = len(st["path"])
            self.play(c.animate.move_to([SLOT_X[slot], SLOT_Y, 0]), run_time=0.55)
            st["path"].append(c)
            st["vals"].append(v)
            set_sum(sum(st["vals"]))
            set_status(status_text, color)

        def undo(status_text=None, color=RED):
            c = st["path"].pop()
            st["vals"].pop()
            self.play(c.animate.shift(DOWN * 0.45).set_opacity(0), run_time=0.45)
            self.remove(c)
            set_sum(sum(st["vals"]))
            if status_text:
                set_status(status_text, color)

        # beat 04: 1, 2, try 3 (short), undo, 4 collect
        self.mark("04")
        self.say("Choose one, then two. Three makes six — too small, so undo it.")
        choose(1, {1: "green"}, "choose 1  →  start = 2")
        self.wait(0.8)
        choose(2, {1: "green", 2: "green"}, "choose 2  →  start = 3")
        self.wait(0.8)
        choose(3, {1: "green", 2: "green", 3: "orange"},
               "1 + 2 + 3 = 6 < 7 — full but short", RED)
        self.wait(1.6)
        undo("undo 3 — try the next candidate")
        self.wait(0.8)
        self.say("Four makes exactly seven. Collect one, two, four.")
        choose(4, {1: "green", 2: "green", 4: "green"},
               "1 + 2 + 4 = 7 — collect it!", GREEN)
        result = wide_chip("[1, 2, 4]", GREEN, w=2.2, h=0.72)
        result.move_to([3.6, SLOT_Y, 0])
        self.play(FadeTransform(empty, result), run_time=0.6)
        self.wait(2.2)

        # beat 05: undo 4, try 5 overshoot break, undo 2, choose 3 prune, undo all
        self.mark("05")
        self.say("Undo four, try five: overshoot, so break — larger only gets worse.")
        undo("undo 4 — keep exploring this level")
        set_row({1: "green", 2: "green", 5: "red", 6: "red", 7: "red",
                 8: "red", 9: "red"})
        set_status("1 + 2 + 5 = 8 > 7 — break, do not try 6…9", RED)
        self.wait(2.4)
        undo("undo 2 — next second choice is 3")
        choose(3, {1: "green", 3: "orange"},
               "path [1, 3]: smallest finish 1 + 3 + 4 = 8 > 7", RED)
        self.say("Back at one-three, even the smallest finish overshoots. Prune it.")
        self.wait(2.6)
        undo()
        undo()
        set_row({1: "muted"})
        set_status("undo 1 — first choice moves to 2", RED)
        self.wait(1.4)

        # beat 06: start 2 pruned wholesale, done
        self.mark("06")
        self.say("Starting at two, the smallest triple is already nine. Stop entirely.")
        set_row({1: "muted", 2: "red", 3: "red", 4: "red", 5: "red",
                 6: "red", 7: "red", 8: "red", 9: "red"})
        set_status("smallest from 2:  2 + 3 + 4 = 9 > 7  →  prune all", RED)
        self.wait(2.8)
        final = wide_chip("answer = [[1, 2, 4]]", GREEN, w=3.6, h=0.78)
        final.move_to([0, -2.15, 0])
        self.play(FadeTransform(st["status"], final), run_time=0.6)
        st["status"] = final
        self.say("Search exhausted. The single collected triple is the answer.")
        self.wait(3.4)
        self.clear(head, cand_lab, st["row"], ppanel, plab, slots, st["sum"],
                   rpanel, rlab, result, st["status"])

    def edge_scene(self):
        self.mark("07")
        head = header("PRUNING RULES", "Cut branches that cannot possibly work")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        cols = [
            ("overshoot → break", "1 + 2 + 5 = 8 > 7",
             "candidates only grow,\nso stop the loop", RED),
            ("full but short → undo", "1 + 2 + 3 = 6 < 7",
             "k numbers chosen,\nsum still not n", ORANGE),
            ("smallest finish > n → stop", "2 + 3 + 4 = 9 > 7",
             "even the cheapest\ncompletion fails", BLUE),
        ]
        groups = []
        for j, (title, example, note, color) in enumerate(cols):
            x = -4.15 + 4.15 * j
            card = panel(3.85, 3.6).move_to([x, -0.1, 0])
            t = txt(title, size=26, color=color, weight=BOLD, font=MONO)
            if t.width > 3.55:
                t.scale_to_fit_width(3.55)
            t.move_to([x, 1.15, 0])
            e = txt(example, size=27, color=YELLOW, weight=BOLD, font=MONO)
            if e.width > 3.55:
                e.scale_to_fit_width(3.55)
            e.move_to([x, 0.3, 0])
            n = txt(note, size=24, color=MUTED)
            n.move_to([x, -0.85, 0])
            g = VGroup(card, t, e, n)
            groups.append(g)
            self.play(FadeIn(g, shift=UP * 0.18), run_time=0.75)
            self.wait(0.7)
        self.say("Overshoot breaks, a short full path undoes, impossible remainders stop early.")
        bounds = txt("for k = 3:  n < 6 or n > 24  →  [ ]", size=28, color=GREEN,
                     weight=BOLD, font=MONO)
        bounds.move_to([0, -2.35, 0])
        self.play(FadeIn(bounds, shift=UP * 0.12), run_time=0.6)
        self.wait(3.2)
        self.clear(head, *groups, bounds)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Search upward, carrying start and total")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def combinationSum3(k, n):", YELLOW, 0),
            ("out, path = [], []", INK, 1),
            ("def dfs(start, total):", BLUE, 1),
            ("if len(path) == k:", BLUE, 2),
            ("if total == n: out.append(path.copy())", GREEN, 3),
            ("return", INK, 3),
            ("for x in range(start, 10):", ORANGE, 2),
            ("if total + x > n: break   # prune", RED, 3),
            ("path.append(x)            # choose", ORANGE, 3),
            ("dfs(x + 1, total + x)     # explore", BLUE, 3),
            ("path.pop()                # undo", RED, 3),
            ("dfs(1, 0)", INK, 1),
            ("return out", GREEN, 1),
        ], height=4.6, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Depth-first search carries the next allowed start, the running sum, and the path.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.17, run_time=2.3))
        box = SurroundingRectangle(VGroup(lines[2], lines[3], lines[4]),
                                   color=BLUE, buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.wait(3.0)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[7], lines[8], lines[9], lines[10]),
                                    color=ORANGE, buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Try candidates upward, recurse with the next number, then pop. Overshoot breaks.")
        self.wait(3.6)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Starting each level above the last pick is what prevents repeats.")
        self.wait(2.8)
        self.clear(head, card, lines)
