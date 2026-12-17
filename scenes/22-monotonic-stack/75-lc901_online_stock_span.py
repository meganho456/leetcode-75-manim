"""
901. Online Stock Span -- LeetCode 75, Batch 7 (Monotonic Stack), seq 75.

Render a draft (720p) from the folder containing this file:
    manim -qm 75-lc901_online_stock_span.py OnlineStockSpanVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 75-lc901_online_stock_span.py OnlineStockSpanVideo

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


PRICES=[90,80,85,70,75,95]
SPANS=[1,1,2,1,2,6]
BASE_Y=-1.55
def bar_x(i): return -5.3+1.18*i
def make_bar(i,color=BLUE):
    h=(PRICES[i]-60)*0.075
    rect=RoundedRectangle(corner_radius=0.07,width=0.85,height=h,
                          stroke_color=color,stroke_width=3,
                          fill_color=color,fill_opacity=0.35)
    rect.move_to([bar_x(i),BASE_Y+h/2,0])
    lab=txt(str(PRICES[i]),size=28,color=color,weight=BOLD,font=MONO)
    lab.move_to([bar_x(i),BASE_Y+h+0.3,0])
    idx=txt(f"day {i+1}",size=20,color=MUTED,font=MONO)
    idx.move_to([bar_x(i),BASE_Y-0.28,0])
    return VGroup(rect,lab,idx)
def stack_entry(text,color):
    box=RoundedRectangle(corner_radius=0.1,width=3.6,height=0.56,
                         stroke_color=color,stroke_width=2.5,
                         fill_color=color,fill_opacity=0.16)
    lab=txt(text,size=26,weight=BOLD,font=MONO)
    lab.move_to(box.get_center())
    return VGroup(box,lab)

class OnlineStockSpanVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.walk_scene()
        self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("901. Online Stock Span — solved.   75 / 75 complete!",
            "Merge finished runs;\nthe stack remembers.",
            SPANS,[BLUE,BLUE,GREEN,BLUE,GREEN,GREEN],
            "O(1) amortized","per price; each entry popped at most once",
            "O(n)","the stack can hold every price",
            "Amortized linear time, linear space — series complete!")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   MONOTONIC STACK","901.","Online Stock Span",
            "Prices arrive one at a time — how far back does today reach?")
        bars=VGroup(*[make_bar(i) for i in range(6)]); bars.shift(DOWN*0.38)
        base=Line([bar_x(0)-0.65,BASE_Y-0.38,0],[bar_x(5)+0.65,BASE_Y-0.38,0],color=PANEL_EDGE,stroke_width=3)
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.2) for b in bars],lag_ratio=0.12,run_time=1.2),
                  FadeIn(base))
        self.say("For each price, count consecutive days no higher than today.")
        self.wait(4.6)
        self.mark("02")
        answers=VGroup()
        for i,s in enumerate(SPANS):
            c=chip(s,GREEN if s>1 else BLUE,0.58); c.move_to([bar_x(i),-2.78,0]); answers.add(c)
        alab=txt("span →",size=22,color=MUTED,font=MONO); alab.move_to([bar_x(0)-1.05,-2.78,0])
        self.play(FadeIn(alab),
                  LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in answers],lag_ratio=0.12,run_time=1.1))
        self.say("90, 80, 85, 70, 75, 95  →  spans 1, 1, 2, 1, 2, 6.")
        self.wait(5.6)
        self.clear(badge,title_row,hook,bars,base,answers,alab)

    def idea_scene(self):
        head=header("THE IDEA","Compress each finished run into one entry")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        cards=[]
        specs=[("walk backward\nevery day","old prices rechecked\nagain and again",RED),
               ("one stack entry\nper finished run","it remembers how\nlong the run was",GREEN)]
        for j,(title,note,color) in enumerate(specs):
            x=-3.1+6.2*j
            card=panel(5.4,2.9).move_to([x,0.55,0])
            t=txt(title,size=31,color=color,weight=BOLD); t.move_to([x,1.05,0])
            n=txt(note,size=26,color=MUTED); n.move_to([x,-0.15,0])
            g=VGroup(card,t,n); cards.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.9)
        self.say("Walking backward repeats work; compress finished runs instead.")
        self.wait(4.6)
        self.play(*[FadeOut(c) for c in cards],run_time=0.5)
        self.mark("04")
        entries=VGroup(stack_entry("(90, span 1)",BLUE),stack_entry("(85, span 2)",ORANGE))
        entries[0].move_to([-1.6,-0.55,0]); entries[1].move_to([-1.6,0.14,0])
        toplab=txt("← top",size=26,color=YELLOW,weight=BOLD); toplab.move_to([1.15,0.14,0])
        rule=txt("entry = (price, span)   ·   prices decrease up the stack",
                 size=30,color=YELLOW,weight=BOLD,font=MONO)
        if rule.width>12.2: rule.scale_to_fit_width(12.2)
        rule.move_to([0,1.35,0])
        why=txt("while top price ≤ today: pop it and add its span to today's",
                size=29,color=GREEN,weight=BOLD,font=MONO)
        if why.width>12.2: why.scale_to_fit_width(12.2)
        why.move_to([0,-1.55,0])
        self.play(FadeIn(rule,shift=UP*0.12),run_time=0.6)
        self.play(LaggedStart(*[FadeIn(e,shift=UP*0.15) for e in entries],lag_ratio=0.25,run_time=0.9),
                  FadeIn(toplab))
        self.say("Each entry stores price and span; merge while top ≤ today.")
        self.play(FadeIn(why,shift=UP*0.12),run_time=0.6)
        self.wait(5.2)
        self.clear(head,entries,toplab,rule,why)

    def walk_scene(self):
        head=header("THE WALK","Today absorbs every cheaper run behind it")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        bars=[make_bar(i) for i in range(6)]
        base=Line([bar_x(0)-0.65,BASE_Y,0],[bar_x(5)+0.65,BASE_Y,0],color=PANEL_EDGE,stroke_width=3)
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.15) for b in bars],lag_ratio=0.08,run_time=0.9),
                  FadeIn(base))
        spanel=panel(4.25,4.15).move_to([4.35,-0.05,0])
        stitle=txt("stack (price, span)",size=26,color=YELLOW,weight=BOLD,font=MONO)
        stitle.move_to([4.35,1.72,0])
        self.play(FadeIn(spanel),FadeIn(stitle),run_time=0.5)
        answers=[None]*6
        qmarks=VGroup()
        for i in range(6):
            c=chip("?",MUTED,0.58); c.move_to([bar_x(i),-2.55,0]); qmarks.add(c)
        self.play(FadeIn(qmarks),run_time=0.5)
        stack=[]  # (price, span, entry)
        def entry_pos(k): return [4.35,-1.55+0.7*k,0]
        def arrive(i):
            arrow=txt("▼",size=30,color=YELLOW,weight=BOLD)
            h=(PRICES[i]-60)*0.075
            arrow.move_to([bar_x(i),BASE_Y+h+0.75,0])
            self.play(FadeIn(arrow,shift=DOWN*0.15),run_time=0.4)
            span=1; merged=[]
            while stack and stack[-1][0]<=PRICES[i]:
                p,s,e=stack.pop(); span+=s; merged.append(s)
                note=txt(f"merge ({p}, {s})",size=27,color=ORANGE,weight=BOLD,font=MONO)
                note.move_to([4.35,1.05,0])
                self.play(FadeOut(e,shift=RIGHT*0.35),FadeIn(note,shift=UP*0.1),run_time=0.7)
                self.wait(0.75)
                self.play(FadeOut(note),run_time=0.3)
            e=stack_entry(f"({PRICES[i]}, span {span})",GREEN if span>1 else BLUE)
            e.move_to(entry_pos(len(stack)))
            stack.append((PRICES[i],span,e))
            ans=chip(span,GREEN if span>1 else BLUE,0.58); ans.move_to([bar_x(i),-2.55,0])
            answers[i]=ans
            self.play(FadeIn(e,shift=LEFT*0.25),FadeTransform(qmarks[i],ans),run_time=0.6)
            self.play(FadeOut(arrow),run_time=0.3)
            return span
        # segment 05: 90, 80, 85 absorbs 80
        self.mark("05")
        arrive(0); self.wait(0.6)
        arrive(1)
        self.say("90 spans 1, 80 spans 1. Now 85 arrives.")
        arrive(2)
        self.say("85 absorbs 80: span 1 + 1 = 2, below 90.")
        self.wait(3.6)
        # segment 06: 70, 75 absorbs 70
        self.mark("06")
        arrive(3); self.wait(0.6)
        self.say("70 spans 1; 75 absorbs it and spans 2.")
        arrive(4)
        self.say("85 and 90 still block anything further back.")
        self.wait(3.8)
        # segment 07: 95 absorbs all
        self.mark("07")
        self.say("95 absorbs 75, 85, and 90 — every run behind it.")
        arrive(5)
        total=txt("span = 1 + 2 + 2 + 1 = 6",size=30,color=GREEN,weight=BOLD,font=MONO)
        total.move_to([-2.35,-2.55,0])
        # place above answer row to avoid covering chips: shift up
        total.move_to([-3.15,1.55,0])
        self.play(FadeIn(total,shift=UP*0.12),run_time=0.6)
        self.say("One plus two plus two plus one: span 6.")
        self.wait(4.0)
        rest=VGroup(*bars,base,spanel,stitle,qmarks,total,
                    *[e for _,_,e in stack],*[x for x in answers if x is not None])
        self.clear(head,rest)

    def edge_scene(self):
        self.mark("08")
        head=header("EDGE CASES","Equal prices merge too")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[("[50, 50, 50] → [1, 2, 3]","rule is ≤, so equal\nprices keep merging",ORANGE),
              ("[95, 90, 85] → [1, 1, 1]","strictly falling:\neach spans only itself",BLUE),
              ("[42] → [1]","the first price\nalways spans one",GREEN)]
        groups=[]
        for j,(title,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.6).move_to([x,-0.3,0])
            t=txt(title,size=25,color=color,weight=BOLD,font=MONO)
            if t.width>3.55: t.scale_to_fit_width(3.55)
            t.move_to([x,0.75,0])
            n=txt(note,size=25,color=MUTED)
            if n.width>3.55: n.scale_to_fit_width(3.55)
            n.move_to([x,-0.55,0])
            g=VGroup(card,t,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.9)
        self.say("Equal merges (≤); falling prices span one each.")
        self.wait(5.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("09")
        head=header("THE SOLUTION","Pop, add the span, push")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("class StockSpanner:",YELLOW,0),
            ("def __init__(self):",INK,1),
            ("self.stack = []   # (price, span), decreasing",BLUE,2),
            ("def next(self, price):",INK,1),
            ("span = 1",BLUE,2),
            ("while self.stack and self.stack[-1][0] <= price:",ORANGE,2),
            ("span += self.stack.pop()[1]",ORANGE,3),
            ("self.stack.append((price, span))",INK,2),
            ("return span",GREEN,2),
        ],height=4.4,size=25)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Start span at one; pop and add entries priced at or below today.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.2))
        self.wait(2.4)
        box=SurroundingRectangle(VGroup(lines[5],lines[6]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.say("Then push today's price with its full merged span.")
        self.wait(4.4)
        self.clear(head,card,lines,box)
