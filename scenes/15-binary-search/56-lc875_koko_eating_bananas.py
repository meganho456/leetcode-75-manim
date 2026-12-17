"""
875. Koko Eating Bananas -- LeetCode 75, Batch 6 (Binary Search), seq 56.

Render a draft (720p) from the folder containing this file:
    manim -qm 56-lc875_koko_eating_bananas.py KokoVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 56-lc875_koko_eating_bananas.py KokoVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc875_narration_script.md onto this render. That voice is not Megan's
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
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(3.0)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(2.0)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.2,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([3.0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(3.0)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.0)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)

PILES=[4,7,11]; H=8
def hours(k): return [ -(-p//k) for p in PILES ]
class KokoVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("875. Koko Eating Bananas — solved.",
            "Binary-search the answer:\ntest a speed, keep the feasible side.",
            [4,7,11],[GREEN,BLUE,BLUE],
            "O(n log max)","each check scans n piles; log max speeds tried",
            "O(1)","just lo, hi and a running total",
            "n log max time, constant extra space.")
    def strip(self,known):
        # known: dict speed->True feasible / False infeasible
        parts=[]; lab=txt("speed k:",size=24,color=MUTED,weight=BOLD,font=MONO)
        lab.move_to([-5.6,-2.35,0]); parts.append(lab)
        for k in range(1,12):
            color=MUTED
            if k in known: color=GREEN if known[k] else RED
            c=chip(k,color,0.58); c.move_to([-4.55+(k-1)*0.82,-2.35,0])
            if k not in known: c.set_opacity(0.55)
            parts.append(c)
        return VGroup(*parts)
    def piles_row(self,k=None):
        parts=[]
        for i,p in enumerate(PILES):
            x=-3.6+i*3.6
            bar=RoundedRectangle(corner_radius=0.1,width=1.5,height=p*0.22,
                stroke_color=YELLOW,stroke_width=3,fill_color=YELLOW,fill_opacity=0.45)
            bar.move_to([x,-0.55+p*0.11,0]); parts.append(bar)
            lab=txt(str(p),size=36,weight=BOLD,font=MONO); lab.move_to([x,-0.55+p*0.22+0.4,0]); parts.append(lab)
            if k is not None:
                htxt=txt(f"ceil({p}/{k}) = {hours(k)[i]}h",size=26,color=BLUE,weight=BOLD,font=MONO)
                htxt.move_to([x,-1.15,0]); parts.append(htxt)
        return VGroup(*parts)
    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY SEARCH","875.",
            "Koko Eating Bananas",
            "Slowest eating speed that still finishes in time?")
        self.say("One pile per hour at most. Find the slowest speed that finishes.")
        self.wait(4.2)
        self.mark("02")
        piles=self.piles_row(); piles.scale(0.72); piles.shift(DOWN*0.95)
        note=txt("piles = [4, 7, 11]      h = 8 hours      answer k = 4",
                 size=30,color=YELLOW,weight=BOLD,font=MONO); note.move_to([0,-2.35,0])
        self.play(FadeIn(piles,shift=UP*0.2),run_time=1.0)
        self.say("Piles of four, seven, eleven; eight hours. The answer is four per hour.")
        self.play(FadeIn(note),run_time=0.6); self.wait(4.0)
        self.clear(badge,title_row,hook,piles,note)
    def idea_scene(self):
        self.mark("03")
        head=header("THE IDEA","Feasibility is monotonic in the speed")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        known={k:(k>=4) for k in range(1,12)}
        strip=self.strip(known); strip.shift(UP*1.15)
        labels=VGroup(txt("too slow",size=27,color=RED,weight=BOLD),
                      txt("fast enough",size=27,color=GREEN,weight=BOLD))
        labels[0].move_to([-3.3,-0.35,0]); labels[1].move_to([2.2,-0.35,0])
        rule=txt("if k works, every faster speed works too",size=32,color=YELLOW,weight=BOLD)
        rule.move_to([0,1.75,0])
        check=txt("check(k):  hours = sum of ceil(pile / k)   ≤   h ?",
                  size=30,color=INK,weight=BOLD,font=MONO); check.move_to([0,-2.4,0])
        self.play(FadeIn(rule,shift=UP*0.12),run_time=0.7)
        self.play(FadeIn(strip,shift=UP*0.15),FadeIn(labels),run_time=0.9)
        self.say("Too slow, too slow, then fast enough forever. That boundary is binary-searchable.")
        self.wait(3.4)
        self.play(FadeIn(check,shift=UP*0.12),run_time=0.6); self.wait(3.2)
        self.clear(head,strip,labels,rule,check)
    def check_scene(self,head,k,known,caption,verdict_text,verdict_color,wait=3.0):
        piles=self.piles_row(k=k)
        title=txt(f"try k = {k}",size=36,color=ORANGE,weight=BOLD,font=MONO); title.move_to([0,2.0,0])
        total=sum(hours(k))
        calc=txt(" + ".join(str(x) for x in hours(k))+f" = {total} hours",
                 size=32,weight=BOLD,font=MONO); calc.move_to([0,-1.75,0])
        strip=self.strip(known)
        self.play(FadeIn(title,shift=DOWN*0.12),FadeIn(piles,shift=UP*0.15),run_time=0.9)
        self.say(caption)
        self.play(FadeIn(calc),FadeIn(strip),run_time=0.7); self.wait(wait)
        verdict=txt(verdict_text,size=29,color=verdict_color,weight=BOLD,font=MONO)
        if verdict.width>12.2: verdict.scale_to_fit_width(12.2)
        verdict.move_to([0,2.0,0])
        self.play(FadeTransform(title,verdict),run_time=0.6); self.wait(2.8)
        self.play(FadeOut(piles),FadeOut(calc),FadeOut(strip),FadeOut(verdict),run_time=0.5)
    def main_scene(self):
        head=header("WATCH IT NARROW","Binary search the speed, 1 to 11")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("04")
        self.check_scene(head,6,{k:True for k in range(6,12)},
            "Mid speed six: one, plus two, plus two hours. Five total, within eight.",
            "5 ≤ 8  feasible  →  hi = 6  (maybe slower works)",GREEN)
        self.mark("05")
        known={1:False,2:False,3:False}; known.update({k:True for k in range(6,12)})
        self.check_scene(head,3,known,
            "Try three: two, plus three, plus four. Nine hours — too slow.",
            "9 > 8  infeasible  →  lo = 4  (must go faster)",RED)
        self.mark("06")
        known2=dict(known); known2.update({5:True,6:True,7:True,8:True,9:True,10:True,11:True})
        self.check_scene(head,5,known2,
            "Five also works: six hours. So hi drops to five; only four remains untested.",
            "6 ≤ 8  feasible  →  hi = 5",GREEN,wait=2.6)
        known3={k:(k>=4) for k in range(1,12)}
        piles=self.piles_row(k=4)
        title=txt("try k = 4",size=36,color=ORANGE,weight=BOLD,font=MONO); title.move_to([0,2.0,0])
        calc=txt("1 + 2 + 3 = 6 hours  ≤  8",size=32,color=GREEN,weight=BOLD,font=MONO); calc.move_to([0,-1.75,0])
        strip=self.strip(known3)
        ring=Circle(radius=0.48,stroke_color=GREEN,stroke_width=5); ring.move_to([-4.55+3*0.82,-2.35,0])
        self.play(FadeIn(title),FadeIn(piles,shift=UP*0.15),run_time=0.9)
        self.say("Four works too, and three failed. Four is the slowest feasible speed.")
        self.play(FadeIn(calc),FadeIn(strip),Create(ring),run_time=0.8); self.wait(3.8)
        self.clear(head,piles,title,calc,strip,ring)
    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","When the bounds are forced")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[("h = #piles","[4, 7, 11], h = 3","k = 11","one hour each: k = max pile",BLUE),
              ("one pile","[30], h = 5","k = 6","ceil(30 / 6) = 5 hours",GREEN),
              ("plenty of time","[4, 7, 11], h = 22","k = 1","slowest possible already works",ORANGE)]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=29,color=color,weight=BOLD); t.move_to([x,1.05,0])
            v=txt(vals,size=27,weight=BOLD,font=MONO)
            if v.width>3.5: v.scale_to_fit_width(3.5)
            v.move_to([x,0.25,0])
            r=txt(result,size=32,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.65,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.45,0])
            g=VGroup(card,t,v,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75); self.wait(0.9)
        self.say("Bounds one to max pile always contain the answer, edges included.")
        self.wait(3.8)
        self.clear(head,*groups)
    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Check a speed, then halve the range")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def minEatingSpeed(piles, h):",YELLOW,0),
            ("lo, hi = 1, max(piles)",INK,1),
            ("while lo < hi:",BLUE,1),
            ("mid = (lo + hi) // 2",INK,2),
            ("hours = sum((p + mid - 1) // mid for p in piles)",BLUE,2),
            ("if hours <= h:",GREEN,2),
            ("hi = mid          # feasible: try slower",GREEN,3),
            ("else:",ORANGE,2),
            ("lo = mid + 1      # too slow: go faster",ORANGE,3),
            ("return lo",YELLOW,1),
        ],height=4.4,size=25)
        self.play(FadeIn(card),run_time=0.5)
        self.say("The check sums ceiling divisions: partial hours round up.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.16,run_time=2.4))
        self.wait(2.2)
        box=SurroundingRectangle(lines[4],color=BLUE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(2.8)
        self.mark("09")
        box2=SurroundingRectangle(VGroup(lines[5],lines[6],lines[8]),color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Feasible keeps mid as a candidate; infeasible discards it and everything slower.")
        self.wait(3.8)
        self.play(FadeOut(box2),run_time=0.4)
        self.say("lo lands on the first feasible speed. Return it.")
        self.wait(3.0)
        self.clear(head,card,lines)
