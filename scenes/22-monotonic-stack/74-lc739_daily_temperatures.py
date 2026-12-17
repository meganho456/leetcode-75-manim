"""
739. Daily Temperatures -- LeetCode 75, Batch 7 (Monotonic Stack), seq 74.

Render a draft (720p) from the folder containing this file:
    manim -qm 74-lc739_daily_temperatures.py DailyTemperaturesVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 74-lc739_daily_temperatures.py DailyTemperaturesVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in the narration manifest onto this render. That voice is
not Megan's voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, Polygon, RoundedRectangle, Scene,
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
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(3.2)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(2.2)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.2,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([3.0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(3.2)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.2)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)


TEMPS=[68,71,69,72,70,74,73]
WAITS=[1,2,1,2,1,0,0]
BASE_Y=-1.55
def bar_x(i): return -5.55+1.08*i
def make_bar(i,color=BLUE):
    h=(TEMPS[i]-64)*0.27
    rect=RoundedRectangle(corner_radius=0.07,width=0.78,height=h,
                          stroke_color=color,stroke_width=3,
                          fill_color=color,fill_opacity=0.35)
    rect.move_to([bar_x(i),BASE_Y+h/2,0])
    lab=txt(f"{TEMPS[i]}°",size=27,color=color,weight=BOLD,font=MONO)
    lab.move_to([bar_x(i),BASE_Y+h+0.28,0])
    idx=txt(f"i={i}",size=20,color=MUTED,font=MONO)
    idx.move_to([bar_x(i),BASE_Y-0.28,0])
    return VGroup(rect,lab,idx)
def stack_entry(text,color):
    box=RoundedRectangle(corner_radius=0.1,width=3.5,height=0.54,
                         stroke_color=color,stroke_width=2.5,
                         fill_color=color,fill_opacity=0.16)
    lab=txt(text,size=26,weight=BOLD,font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box,lab)

class DailyTemperaturesVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.walk_scene()
        self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("739. Daily Temperatures — solved.",
            "A decreasing stack\nremembers the waiting.",
            WAITS,[GREEN]*5+[MUTED]*2,
            "O(n)","each index pushed and popped at most once",
            "O(n)","the stack can hold every index",
            "Linear time, linear space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   MONOTONIC STACK","739.","Daily Temperatures",
            "For each day: how long until a strictly warmer day?")
        bars=VGroup(*[make_bar(i) for i in range(7)]); bars.shift(DOWN*0.38)
        base=Line([bar_x(0)-0.6,BASE_Y-0.38,0],[bar_x(6)+0.6,BASE_Y-0.38,0],color=PANEL_EDGE,stroke_width=3)
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.2) for b in bars],lag_ratio=0.12,run_time=1.2),
                  FadeIn(base))
        self.say("How many days until a strictly warmer day arrives?")
        self.wait(4.2)
        self.mark("02")
        answers=VGroup()
        for i,w in enumerate(WAITS):
            c=chip(w,GREEN if w else MUTED,0.58); c.move_to([bar_x(i),-2.78,0]); answers.add(c)
        alab=txt("wait →",size=22,color=MUTED,font=MONO); alab.move_to([bar_x(0)-0.95,-2.78,0])
        self.play(FadeIn(alab),
                  LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in answers],lag_ratio=0.12,run_time=1.1))
        self.say("68, 71, 69, 72, 70, 74, 73  →  waits 1, 2, 1, 2, 1, 0, 0.")
        self.wait(5.6)
        self.clear(badge,title_row,hook,bars,base,answers,alab)

    def idea_scene(self):
        head=header("THE IDEA","Keep only the days still waiting")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        cards=[]
        specs=[("scan forward\nfrom every day","same comparisons\nrepeated again",RED),
               ("keep unresolved\ndays on a stack","each day waits\nin one place",GREEN)]
        for j,(title,note,color) in enumerate(specs):
            x=-3.1+6.2*j
            card=panel(5.4,2.9).move_to([x,0.55,0])
            t=txt(title,size=31,color=color,weight=BOLD); t.move_to([x,1.05,0])
            n=txt(note,size=26,color=MUTED); n.move_to([x,-0.15,0])
            g=VGroup(card,t,n); cards.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.9)
        self.say("Rescanning repeats work. Keep only days still waiting for warmth.")
        self.wait(4.6)
        self.play(*[FadeOut(c) for c in cards],run_time=0.5)
        self.mark("04")
        entries=VGroup(*[stack_entry(s,c) for s,c in
                         [("i=1 · 71°",BLUE),("i=2 · 69°",ORANGE)]])
        entries[0].move_to([0,-0.55,0]); entries[1].move_to([0,0.12,0])
        toplab=txt("← top: coldest waiting day",size=26,color=YELLOW,weight=BOLD)
        toplab.move_to([3.9,0.12,0])
        rule=txt("stack temperatures strictly decrease, bottom → top",
                 size=30,color=YELLOW,weight=BOLD,font=MONO)
        if rule.width>12.2: rule.scale_to_fit_width(12.2)
        rule.move_to([0,1.35,0])
        why=txt("a warmer today pops every colder day on top — their wait ends now",
                size=28,color=GREEN,weight=BOLD)
        if why.width>12.2: why.scale_to_fit_width(12.2)
        why.move_to([0,-1.55,0])
        self.play(FadeIn(rule,shift=UP*0.12),run_time=0.6)
        self.play(LaggedStart(*[FadeIn(e,shift=UP*0.15) for e in entries],lag_ratio=0.25,run_time=0.9),
                  FadeIn(toplab))
        self.say("Waiting days decrease up the stack; warmth pops the cold top.")
        self.play(FadeIn(why,shift=UP*0.12),run_time=0.6)
        self.wait(5.0)
        self.clear(head,entries,toplab,rule,why)

    def walk_scene(self):
        head=header("THE WALK","Bars pop off the stack when warmth arrives")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        bars=[make_bar(i) for i in range(7)]
        base=Line([bar_x(0)-0.6,BASE_Y,0],[bar_x(6)+0.6,BASE_Y,0],color=PANEL_EDGE,stroke_width=3)
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.15) for b in bars],lag_ratio=0.08,run_time=0.9),
                  FadeIn(base))
        spanel=panel(4.15,4.15).move_to([4.35,-0.05,0])
        stitle=txt("stack of indices",size=26,color=YELLOW,weight=BOLD,font=MONO)
        stitle.move_to([4.35,1.72,0])
        self.play(FadeIn(spanel),FadeIn(stitle),run_time=0.5)
        answers=[None]*7
        qmarks=VGroup()
        for i in range(7):
            c=chip("?",MUTED,0.58); c.move_to([bar_x(i),-2.55,0]); qmarks.add(c)
        self.play(FadeIn(qmarks),run_time=0.5)
        stack=[]  # list of (index, entry VGroup)
        def entry_pos(k): return [4.35,-1.55+0.68*k,0]
        def push(i):
            e=stack_entry(f"i={i} · {TEMPS[i]}°",ORANGE if stack else BLUE)
            e.move_to(entry_pos(len(stack)))
            stack.append((i,e))
            self.play(FadeIn(e,shift=LEFT*0.25),run_time=0.55)
        def resolve(i):
            # today i pops colder tops
            while stack and TEMPS[stack[-1][0]]<TEMPS[i]:
                j,e=stack.pop()
                wait=i-j
                note=txt(f"wait[{j}] = {i} − {j} = {wait}",size=28,color=GREEN,
                         weight=BOLD,font=MONO)
                note.move_to([4.35,1.05,0])
                ans=chip(wait,GREEN,0.58); ans.move_to([bar_x(j),-2.55,0])
                answers[j]=ans
                self.play(FadeOut(e,shift=RIGHT*0.35),FadeIn(note,shift=UP*0.1),
                          FadeTransform(qmarks[j],ans),run_time=0.75)
                self.wait(0.85)
                self.play(FadeOut(note),run_time=0.3)
        def today(i):
            arrow=txt("▼",size=30,color=YELLOW,weight=BOLD)
            h=(TEMPS[i]-64)*0.27
            arrow.move_to([bar_x(i),BASE_Y+h+0.72,0])
            self.play(FadeIn(arrow,shift=DOWN*0.15),run_time=0.4)
            return arrow
        # segment 05: 68, 71 pops it, 69 waits
        self.mark("05")
        a=today(0); push(0); self.wait(0.7)
        self.say("68 waits. 71 arrives warmer and pops it: wait 1.")
        self.play(FadeOut(a),run_time=0.3)
        a=today(1); resolve(1); push(1); self.wait(0.7)
        self.play(FadeOut(a),run_time=0.3)
        a=today(2); push(2)
        self.say("71 and 69 now wait — hottest at the bottom.")
        self.wait(3.4)
        self.play(FadeOut(a),run_time=0.3)
        # segment 06: 72 pops 69 then 71
        self.mark("06")
        a=today(3)
        self.say("72 beats both: it pops 69, then 71.")
        resolve(3); push(3)
        self.say("Waits 1 and 2 recorded; 72 joins the stack.")
        self.wait(3.6)
        self.play(FadeOut(a),run_time=0.3)
        # segment 07: 70 waits, 74 pops both, 73 waits, zeros remain
        self.mark("07")
        a=today(4); push(4); self.wait(0.6)
        self.play(FadeOut(a),run_time=0.3)
        a=today(5)
        self.say("74 pops 70 and 72 — waits 1 and 2.")
        resolve(5); push(5)
        self.play(FadeOut(a),run_time=0.3)
        a=today(6); push(6)
        zeros=VGroup()
        for j in (5,6):
            z=chip(0,MUTED,0.58); z.move_to([bar_x(j),-2.55,0]); zeros.add(z)
            answers[j]=z
        self.play(FadeTransform(qmarks[5],zeros[0]),FadeTransform(qmarks[6],zeros[1]),run_time=0.7)
        self.say("74 and 73 never get warmer, so their waits stay 0.")
        self.wait(4.2)
        self.play(FadeOut(a),run_time=0.3)
        rest=VGroup(*bars,base,spanel,stitle,qmarks,
                    *[e for _,e in stack],*[x for x in answers if x is not None],zeros)
        self.clear(head,rest)

    def edge_scene(self):
        self.mark("08")
        head=header("EDGE CASES","Equal is not warmer")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[("[70, 70, 71] → [2, 1, 0]","equal days stay waiting;\nonly 71 resolves them",ORANGE),
              ("[74, 72, 70] → [0, 0, 0]","strictly decreasing:\nnothing ever pops",BLUE),
              ("[69] → [0]","a single day\nwaits forever",GREEN)]
        groups=[]
        for j,(title,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.6).move_to([x,-0.3,0])
            t=txt(title,size=26,color=color,weight=BOLD,font=MONO)
            if t.width>3.55: t.scale_to_fit_width(3.55)
            t.move_to([x,0.75,0])
            n=txt(note,size=25,color=MUTED)
            if n.width>3.55: n.scale_to_fit_width(3.55)
            n.move_to([x,-0.55,0])
            g=VGroup(card,t,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.9)
        self.say("Equal is not warmer; decreasing or single days answer 0.")
        self.wait(5.2)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("09")
        head=header("THE SOLUTION","Store indices, pop while colder")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def dailyTemperatures(temps):",YELLOW,0),
            ("ans = [0] * len(temps)",INK,1),
            ("stack = []          # indices, decreasing temps",BLUE,1),
            ("for i, t in enumerate(temps):",BLUE,1),
            ("while stack and temps[stack[-1]] < t:",ORANGE,2),
            ("j = stack.pop()",ORANGE,3),
            ("ans[j] = i - j",GREEN,3),
            ("stack.append(i)",INK,2),
            ("return ans",GREEN,1),
        ],height=4.4,size=26)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Store indices; pop while the stack top is colder than today.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.2))
        self.wait(2.4)
        box=SurroundingRectangle(VGroup(lines[4],lines[5],lines[6]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.say("Each pop records today's index minus the waiting index.")
        self.wait(4.4)
        self.clear(head,card,lines,box)
