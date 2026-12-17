"""
17. Letter Combinations of a Phone Number -- LeetCode 75, Batch 6 (Backtracking), seq 57.

Render a draft (720p) from the folder containing this file:
    manim -qm 57-lc17_letter_combinations.py LetterCombinationsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 57-lc17_letter_combinations.py LetterCombinationsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc17_narration_script.md onto this render. That voice is not Megan's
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


KEYS = {"2": "abc", "3": "def"}
ROOT = (-2.6, 1.95)
CHILD_X = [-5.15, -2.6, -0.05]
CHILD_Y = 0.8
LEAF_Y = -0.55
LEAF_DX = [-0.95, 0.0, 0.95]
GRID_X = [3.05, 4.15, 5.25]
GRID_Y = [1.35, 0.55, -0.25]
PATH_X = [-4.85, -3.85]
PATH_Y = -1.75


def wide_chip(value, color, w=0.95, h=0.58):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.16)
    lab = txt(str(value), size=28, weight=BOLD, font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box, lab)


class LetterCombinationsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene()
        self.main_scene()
        self.edge_scene()
        self.code_scene()
        self.mark("10")
        self.wrap_up(
            "17. Letter Combinations of a Phone Number — solved.",
            "Choose, explore, undo —\nevery leaf is an answer.",
            ["ad", "ae", "af", "…", "cf"],
            [GREEN, GREEN, GREEN, MUTED, GREEN],
            "O(n · 4^n)", "up to 4^n strings, each n letters long",
            "O(n)", "the path and call stack, besides the output",
            "n times four-to-the-n time; n extra space.")

    # ---------- helpers ----------
    def node(self, label, color, pos, dim=False):
        nd = tnode(label, color, 0.34)
        nd.move_to([pos[0], pos[1], 0])
        if dim:
            nd.set_opacity(0.32)
        return nd

    def edge_line(self, p, q, color=MUTED, width=3.0, dim=False):
        ln = Line([p[0], p[1], 0], [q[0], q[1], 0], color=color, stroke_width=width)
        if dim:
            ln.set_opacity(0.3)
        return ln

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BACKTRACKING", "17.",
            "Letter Combinations of a Phone Number",
            "Every digit offers a few letters — list every string they can spell.")
        self.say("Each digit offers a few letters. List every string they can spell.")
        self.wait(4.6)
        self.mark("02")
        card = panel(11.9, 3.1).move_to([0, -0.65, 0])
        self.play(FadeIn(card), run_time=0.5)
        keys = VGroup()
        for j, d in enumerate(["2", "3"]):
            x = -3.9 + 4.8 * j
            key = wide_chip(d, YELLOW, w=0.85, h=0.85)
            key.move_to([x, 0.15, 0])
            arrow = txt("→", size=34, color=MUTED, weight=BOLD, font=MONO)
            arrow.move_to([x + 0.85, 0.15, 0])
            letters = VGroup(*[chip(c, BLUE, 0.62) for c in KEYS[d]]).arrange(RIGHT, buff=0.12)
            letters.move_to([x + 2.05, 0.15, 0])
            keys.add(key, arrow, letters)
        self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.12) for g in keys],
                              lag_ratio=0.15, run_time=1.1))
        self.say("Two means a, b, c. Three means d, e, f.")
        self.wait(2.2)
        combos = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        row = VGroup(*[wide_chip(c, GREEN, w=0.92) for c in combos]).arrange(RIGHT, buff=0.14)
        row.move_to([0, -1.35, 0])
        count = txt("3 × 3 = 9 combinations", size=28, color=YELLOW, weight=BOLD, font=MONO)
        count.move_to([0, -2.05, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in row],
                              lag_ratio=0.08, run_time=1.0), FadeIn(count))
        self.say("Nine combinations in all, from a-d to c-f.")
        self.wait(3.4)
        self.clear(badge, title_row, hook, card, keys, row, count)

    def main_scene(self):
        head = header("BACKTRACKING", "Walk the tree: choose, explore, undo")
        self.mark("03")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        # dim skeleton tree
        root = self.node("·", YELLOW, ROOT, dim=True)
        root_lab = txt("start", size=22, color=MUTED, weight=BOLD, font=MONO)
        root_lab.move_to([ROOT[0] + 0.95, ROOT[1], 0])
        children, leaves, edges = {}, {}, []
        for j, ch in enumerate("abc"):
            cp = (CHILD_X[j], CHILD_Y)
            edges.append(self.edge_line(ROOT, cp, dim=True))
            children[ch] = self.node(ch, BLUE, cp, dim=True)
            for i, lf in enumerate("def"):
                lp = (CHILD_X[j] + LEAF_DX[i], LEAF_Y)
                edges.append(self.edge_line(cp, lp, dim=True))
                leaves[(ch, lf)] = self.node(lf, BLUE, lp, dim=True)
        tree = VGroup(*edges, root, root_lab, *children.values(), *leaves.values())
        level1 = txt("digit 2", size=23, color=YELLOW, weight=BOLD, font=MONO)
        level1.move_to([1.68, CHILD_Y, 0])
        level2 = txt("digit 3", size=23, color=YELLOW, weight=BOLD, font=MONO)
        level2.move_to([1.68, LEAF_Y, 0])
        # results panel
        rpanel = panel(3.7, 3.7).move_to([4.15, 0.55, 0])
        rlab = txt("collected", size=25, color=GREEN, weight=BOLD, font=MONO)
        rlab.move_to([4.15, 2.12, 0])
        count = txt("0 / 9", size=27, color=YELLOW, weight=BOLD, font=MONO)
        count.move_to([4.15, -1.0, 0])
        # path slots
        plab = txt("path", size=25, color=ORANGE, weight=BOLD, font=MONO)
        plab.move_to([-5.95, PATH_Y, 0])
        slots = VGroup()
        for x in PATH_X:
            s = RoundedRectangle(corner_radius=0.12, width=0.72, height=0.72,
                                 stroke_color=MUTED, stroke_width=2)
            s.move_to([x, PATH_Y, 0])
            slots.add(s)
        mantra = txt("choose  →  explore  →  undo", size=29, color=YELLOW,
                     weight=BOLD, font=MONO)
        mantra.move_to([-3.4, -2.55, 0])
        self.play(FadeIn(tree), FadeIn(level1), FadeIn(level2), FadeIn(rpanel),
                  FadeIn(rlab), FadeIn(count), FadeIn(plab), FadeIn(slots),
                  run_time=0.9)
        self.say("Picture a tree: each level answers one digit, each branch picks a letter.")
        self.play(FadeIn(mantra, shift=UP * 0.12), run_time=0.6)
        self.wait(4.7)

        state = {"count": 0, "count_mob": count, "path": [None, None]}
        added = []

        def set_count():
            new = txt(f"{state['count']} / 9", size=27, color=YELLOW,
                      weight=BOLD, font=MONO)
            new.move_to([4.15, -1.0, 0])
            self.play(FadeTransform(state["count_mob"], new), run_time=0.35)
            state["count_mob"] = new

        def choose(slot, letter, from_pos, color=ORANGE):
            c = chip(letter, color, 0.66)
            c.move_to([from_pos[0], from_pos[1], 0])
            self.play(FadeIn(c), run_time=0.3)
            self.play(c.animate.move_to([PATH_X[slot], PATH_Y, 0]), run_time=0.55)
            state["path"][slot] = c

        def undo(slot):
            c = state["path"][slot]
            if c is not None:
                self.play(c.animate.shift(DOWN * 0.45).set_opacity(0), run_time=0.45)
                self.remove(c)
                state["path"][slot] = None

        def branch(ch, caption, leaf_wait, first=False):
            j = "abc".index(ch)
            cp = (CHILD_X[j], CHILD_Y)
            bright = self.node(ch, ORANGE, cp)
            ring = Circle(radius=0.46, stroke_color=ORANGE, stroke_width=4)
            ring.move_to([cp[0], cp[1], 0])
            self.say(caption)
            edge = self.edge_line(ROOT, cp, ORANGE, 4.5)
            added.extend([bright, edge])
            self.play(FadeTransform(children[ch], bright), Create(ring),
                      Create(edge), run_time=0.6)
            children[ch] = bright
            choose(0, ch, cp)
            self.wait(0.7 if first else 0.4)
            for i, lf in enumerate("def"):
                lp = (CHILD_X[j] + LEAF_DX[i], LEAF_Y)
                lring = Circle(radius=0.46, stroke_color=GREEN, stroke_width=4)
                lring.move_to([lp[0], lp[1], 0])
                bright_leaf = self.node(lf, GREEN, lp)
                ledge = self.edge_line(cp, lp, GREEN, 4.5)
                added.extend([bright_leaf, ledge])
                self.play(Create(ledge),
                          FadeTransform(leaves[(ch, lf)], bright_leaf),
                          Create(lring), run_time=0.55)
                leaves[(ch, lf)] = bright_leaf
                choose(1, lf, lp, GREEN)
                result = wide_chip(ch + lf, GREEN)
                result.move_to([GRID_X[i], GRID_Y[j], 0])
                added.append(result)
                self.play(FadeIn(result, shift=UP * 0.15), run_time=0.5)
                state["count"] += 1
                set_count()
                self.wait(leaf_wait)
                undo(1)
                self.play(FadeOut(lring), run_time=0.3)
            self.play(FadeOut(ring), run_time=0.35)

        self.mark("04")
        branch("a", "Choose a. Explore d, e, f: save a-d, a-e, a-f.", 1.15, first=True)
        self.mark("05")
        self.say("Undo a, choose b: the same endings give b-d, b-e, b-f.")
        undo(0)
        branch("b", "Now the b branch, same three endings.", 0.75)
        self.mark("06")
        self.say("Undo b, choose c: c-d, c-e, c-f complete the nine.")
        undo(0)
        branch("c", "Finally the c branch.", 0.75)
        undo(0)
        done = txt("9 / 9 — nothing repeated, nothing missed", size=28,
                   color=GREEN, weight=BOLD, font=MONO)
        done.move_to([-2.6, -2.55, 0])
        self.play(FadeTransform(mantra, done), run_time=0.6)
        self.say("All nine leaves collected. The tree visited every string exactly once.")
        self.wait(3.6)
        self.clear(head, tree, level1, level2, rpanel, rlab, state["count_mob"],
                   plab, slots, done, *added)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Empty input, and the four-letter keys")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card1 = panel(5.6, 3.9).move_to([-3.15, -0.35, 0])
        t1 = txt('digits = ""', size=30, color=BLUE, weight=BOLD, font=MONO)
        t1.move_to([-3.15, 0.95, 0])
        r1 = txt("return  [ ]", size=38, color=GREEN, weight=BOLD, font=MONO)
        r1.move_to([-3.15, -0.1, 0])
        n1 = txt("no digits, no strings —\nnot one empty string", size=25, color=MUTED)
        n1.move_to([-3.15, -1.25, 0])
        g1 = VGroup(card1, t1, r1, n1)
        card2 = panel(5.6, 3.9).move_to([3.15, -0.35, 0])
        t2 = txt('digits = "7"', size=30, color=ORANGE, weight=BOLD, font=MONO)
        t2.move_to([3.15, 0.95, 0])
        row2 = VGroup(*[chip(c, ORANGE, 0.66) for c in "pqrs"]).arrange(RIGHT, buff=0.16)
        row2.move_to([3.15, -0.1, 0])
        n2 = txt("7 and 9 carry four letters,\nso branching can reach 4", size=25, color=MUTED)
        n2.move_to([3.15, -1.25, 0])
        g2 = VGroup(card2, t2, row2, n2)
        self.play(FadeIn(g1, shift=UP * 0.18), run_time=0.8)
        self.say("Empty digits return an empty list — not a list with an empty string.")
        self.wait(2.6)
        self.play(FadeIn(g2, shift=UP * 0.18), run_time=0.8)
        self.say("And seven alone gives p, q, r, s: four letters on one key.")
        self.wait(3.4)
        self.clear(head, g1, g2)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "Depth-first search over digit positions")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def letterCombinations(digits):", YELLOW, 0),
            ("if not digits: return []", RED, 1),
            ('keys = {"2":"abc", "3":"def", "4":"ghi", "5":"jkl",', INK, 1),
            ('        "6":"mno", "7":"pqrs", "8":"tuv", "9":"wxyz"}', INK, 1),
            ("out, path = [], []", INK, 1),
            ("def dfs(i):", BLUE, 1),
            ("if i == len(digits):", BLUE, 2),
            ('out.append("".join(path)); return', GREEN, 3),
            ("for ch in keys[digits[i]]:", ORANGE, 2),
            ("path.append(ch)    # choose", ORANGE, 3),
            ("dfs(i + 1)         # explore", BLUE, 3),
            ("path.pop()         # undo", RED, 3),
            ("dfs(0)", INK, 1),
            ("return out", GREEN, 1),
        ], height=4.7, size=24)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Map each digit to its letters, return early if empty, then search by position.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.16, run_time=2.4))
        box = SurroundingRectangle(VGroup(lines[1], lines[2], lines[3]),
                                   color=YELLOW, buff=0.1, stroke_width=3.5,
                                   corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.wait(3.6)
        self.mark("09")
        box2 = SurroundingRectangle(VGroup(lines[9], lines[10], lines[11]),
                                    color=ORANGE, buff=0.1, stroke_width=3.5,
                                    corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Append a letter, recurse to the next digit, then pop it — that pop is the undo.")
        self.wait(3.6)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Reaching the last digit saves the joined path as one answer.")
        self.wait(2.8)
        self.clear(head, card, lines)
