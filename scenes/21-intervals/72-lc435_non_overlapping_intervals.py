"""
435. Non-overlapping Intervals -- LeetCode 75, Batch 7 (Intervals), seq 72.

Render a draft (720p) from the folder containing this file:
    manim -qm 72-lc435_non_overlapping_intervals.py NonOverlappingIntervalsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 72-lc435_non_overlapping_intervals.py NonOverlappingIntervalsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc435_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it. Problem paraphrased; example and
code are our own.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut,
    DashedLine, Dot, Ellipse, FadeTransform, LaggedStart, Line, Polygon, Rectangle, RoundedRectangle, Scene,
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


INPUT=[(3,5),(1,3),(5,7),(2,4),(4,6),(1,7)]
SORTED=[(1,3),(2,4),(3,5),(4,6),(5,7),(1,7)]
KEEP=[True,False,True,False,True,False]
def X435(v): return -5.2+1.3*v
def bar435(s,e,y,color,label=True):
    w=(e-s)*1.3-0.1
    b=RoundedRectangle(corner_radius=0.16,width=w,height=0.42,
        stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.22)
    b.move_to([(X435(s)+X435(e))/2,y,0])
    parts=[b]
    if label:
        t=txt(f"[{s}, {e}]",size=25,weight=BOLD,font=MONO); t.move_to(b.get_center()); parts.append(t)
    return VGroup(*parts)
def axis435(y=-2.35):
    g=VGroup(Line([X435(0),y,0],[X435(8),y,0],color=MUTED,stroke_width=2.5))
    for v in range(9):
        g.add(Line([X435(v),y-0.09,0],[X435(v),y+0.09,0],color=MUTED,stroke_width=2.5))
        t=txt(str(v),size=21,color=MUTED,font=MONO); t.move_to([X435(v),y-0.34,0]); g.add(t)
    return g

class NonOverlappingIntervalsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("435. Non-overlapping Intervals — solved.",
            "Earliest finish first\nleaves maximum room.",
            [1,3,5],[GREEN,GREEN,GREEN],
            "O(n log n)","sorting by end time dominates the scan",
            "O(1)","extra space beyond the sort itself",
            "n log n time, constant extra space beyond the sort.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   INTERVALS","435.","Non-overlapping Intervals",
            "Remove as few intervals as possible so none overlap.")
        rows=[0.78-0.53*i for i in range(6)]
        bars=VGroup(*[bar435(s,e,rows[i],BLUE) for i,(s,e) in enumerate(INPUT)])
        self.play(LaggedStart(*[FadeIn(b,shift=LEFT*0.2) for b in bars],lag_ratio=0.1,run_time=1.2))
        self.say("Six intervals. Remove the fewest so the rest never overlap.")
        self.wait(5.2)
        self.mark("02")
        keep_input=[True,True,True,False,False,False]  # [3,5],[1,3],[5,7] kept
        new_bars=VGroup(*[bar435(s,e,rows[i],GREEN if keep_input[i] else RED)
                          for i,(s,e) in enumerate(INPUT)])
        stamps=VGroup()
        for i in range(6):
            st=txt("KEEP" if keep_input[i] else "REMOVE",size=21,
                   color=GREEN if keep_input[i] else RED,weight=BOLD,font=MONO)
            st.move_to([6.05,rows[i],0]); stamps.add(st)
        ans=txt("keep [1,3] [3,5] [5,7]   →   removals = 3",size=31,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.55,0])
        self.play(FadeTransform(bars,new_bars),FadeIn(stamps),run_time=0.9)
        bars=new_bars
        self.play(FadeIn(ans,shift=UP*0.15),run_time=0.6)
        self.say("Keep [1,3], [3,5], [5,7] — touching is fine. Answer: 3 removals.")
        self.wait(6.2)
        self.clear(badge,title_row,hook,bars,stamps,ans)

    def main_scene(self):
        head=header("THE IDEA","Keep whichever interval ends earliest")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        b1=bar435(1,3,1.15,GREEN); b2=bar435(1,7,-0.15,RED)
        room1=Rectangle(width=X435(8)-X435(3),height=0.42,stroke_color=GREEN,stroke_width=2,
                        fill_color=GREEN,fill_opacity=0.10)
        room1.move_to([(X435(3)+X435(8))/2,1.15,0])
        room2=Rectangle(width=X435(8)-X435(7),height=0.42,stroke_color=RED,stroke_width=2,
                        fill_color=RED,fill_opacity=0.10)
        room2.move_to([(X435(7)+X435(8))/2,-0.15,0])
        lab1=txt("ends at 3 → room from 3 onward",size=26,color=GREEN,weight=BOLD)
        lab1.move_to([0,1.75,0])
        lab2=txt("ends at 7 → almost no room left",size=26,color=RED,weight=BOLD)
        lab2.move_to([0,-0.78,0])
        note=txt("An earlier finish can never hurt: everything that fit after a later end still fits.",
                 size=27,color=YELLOW,weight=BOLD)
        if note.width>12.2: note.scale_to_fit_width(12.2)
        note.move_to([0,-1.75,0])
        self.play(FadeIn(b1,shift=LEFT*0.2),FadeIn(lab1),run_time=0.8)
        self.play(FadeIn(room1),run_time=0.6)
        self.say("Keep the earliest-ending interval: it leaves the most room.")
        self.play(FadeIn(b2,shift=LEFT*0.2),FadeIn(lab2),FadeIn(room2),run_time=0.8)
        self.wait(2.4)
        self.play(FadeIn(note,shift=UP*0.15),run_time=0.7)
        self.wait(3.4)
        self.clear(head,b1,b2,room1,room2,lab1,lab2,note,run_time=0.55)
        # sorted scan
        head=header("THE SCAN","Sort by end, then keep or remove")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("04")
        rows=[1.55-0.56*i for i in range(6)]
        bars=[bar435(s,e,rows[i],BLUE) for i,(s,e) in enumerate(SORTED)]
        end_labs=VGroup()
        for i,(s,e) in enumerate(SORTED):
            t=txt(f"end {e}",size=21,color=YELLOW,weight=BOLD,font=MONO)
            t.move_to([X435(e)+0.62,rows[i],0]); end_labs.add(t)
        ax=axis435(-2.05)
        sort_note=txt("sorted by end:  3, 4, 5, 6, 7, 7",size=28,color=YELLOW,weight=BOLD,font=MONO)
        sort_note.move_to([0,-2.78,0])
        self.play(LaggedStart(*[FadeIn(b,shift=LEFT*0.2) for b in bars],lag_ratio=0.09,run_time=1.2),
                  FadeIn(ax),FadeIn(end_labs))
        self.say("Sort by end time: 3, 4, 5, 6, 7 — the long [1,7] goes last.")
        self.play(FadeIn(sort_note,shift=UP*0.12),run_time=0.6)
        self.wait(5.6)
        self.play(FadeOut(sort_note),FadeOut(end_labs),run_time=0.45)
        status=txt("last kept end = −∞      removals = 0",size=29,color=YELLOW,weight=BOLD,font=MONO)
        status.move_to([0,-2.78,0])
        self.play(FadeIn(status),run_time=0.5)
        sweep=None; stamps=VGroup()
        steps=[
            ("keep [1,3]:  start 1 ≥ −∞  →  last kept end = 3",3,0),
            ("remove [2,4]:  start 2 < 3  →  it overlaps [1,3]",3,1),
            ("keep [3,5]:  start 3 ≥ 3  →  touching is allowed!",5,1),
            ("remove [4,6]:  start 4 < 5  →  it overlaps [3,5]",5,2),
            ("keep [5,7]:  start 5 ≥ 5  →  touching again, keep it",7,2),
            ("remove [1,7]:  start 1 < 7  →  the long one goes",7,3),
        ]
        for i,(cap,last_end,rem) in enumerate(steps):
            if i==0: self.mark("05")
            if i==3: self.mark("06")
            s,e=SORTED[i]; keep=KEEP[i]
            ring=SurroundingRectangle(bars[i],color=ORANGE,buff=0.09,stroke_width=4,corner_radius=0.12)
            self.play(Create(ring),run_time=0.4)
            self.say(cap)
            new_bar=bar435(s,e,rows[i],GREEN if keep else RED)
            st=txt("KEEP" if keep else "REMOVE",size=21,color=GREEN if keep else RED,
                   weight=BOLD,font=MONO)
            st.move_to([6.05,rows[i],0]); stamps.add(st)
            new_status=txt(f"last kept end = {last_end}      removals = {rem}",
                           size=29,color=YELLOW,weight=BOLD,font=MONO)
            new_status.move_to([0,-2.78,0])
            new_sweep=DashedLine([X435(last_end),1.95,0],[X435(last_end),-1.85,0],
                                 color=YELLOW,stroke_width=3)
            anims=[FadeTransform(bars[i],new_bar),FadeIn(st),FadeTransform(status,new_status),
                   FadeOut(ring)]
            if sweep is None: anims.append(Create(new_sweep))
            else: anims.append(FadeTransform(sweep,new_sweep))
            self.play(*anims,run_time=0.65)
            bars[i]=new_bar; status=new_status; sweep=new_sweep
            self.wait(1.75)
        ans=txt("removals = 3   ✓",size=32,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.78,0])
        self.play(FadeTransform(status,ans),run_time=0.6)
        self.wait(2.0)
        self.clear(head,*bars,ax,stamps,sweep,ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Single, identical, touching")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        def mini(s,e,x,y,color,scale=0.62):
            w=(e-s)*scale
            b=RoundedRectangle(corner_radius=0.14,width=w,height=0.4,stroke_color=color,
                               stroke_width=3,fill_color=color,fill_opacity=0.22)
            b.move_to([x+(s+e)/2*scale-2.5*scale,y,0])
            t=txt(f"[{s},{e}]",size=22,weight=BOLD,font=MONO); t.move_to(b.get_center())
            return VGroup(b,t)
        cols=[
            ("one interval",[(2,5)],"removals = 0","nothing to clash with",BLUE,[GREEN]),
            ("identical ×3",[(2,4),(2,4),(2,4)],"removals = 2","keep one, drop the copies",ORANGE,[GREEN,RED,RED]),
            ("touching",[(1,3),(3,5)],"removals = 0","end = next start is OK",GREEN,[GREEN,GREEN]),
        ]
        groups=[]
        for j,(title,ivs,result,note,color,bar_colors) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            row=VGroup()
            for k,(s,e) in enumerate(ivs):
                row.add(mini(s,e,x,0.45-0.55*k,bar_colors[k]))
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-1.15,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.8,0])
            g=VGroup(card,t,row,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(1.1)
        self.say("One interval: 0. Identical copies must go. Touching never overlaps.")
        self.wait(3.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Sort by end, track the last kept end")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def eraseOverlapIntervals(intervals):",YELLOW,0),
            ("intervals.sort(key=lambda p: p[1])",INK,1),
            ("kept_end = float('-inf')",INK,1),
            ("removals = 0",INK,1),
            ("for start, end in intervals:",BLUE,1),
            ("if start >= kept_end:   # touching OK",ORANGE,2),
            ("kept_end = end",GREEN,3),
            ("else:",BLUE,2),
            ("removals += 1",RED,3),
            ("return removals",GREEN,1),
        ],height=4.35,size=25)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Sort by end value; track the last kept end, starting at −∞.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.2))
        self.wait(4.6)
        box=SurroundingRectangle(VGroup(lines[5],lines[6],lines[8]),color=ORANGE,buff=0.1,
                                 stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("Start at or after kept_end: keep and update. Otherwise, count a removal.")
        self.wait(5.4)
        box2=SurroundingRectangle(lines[9],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("One scan after the sort gives the minimum removals.")
        self.wait(3.2)
        self.clear(head,card,lines,box2)
