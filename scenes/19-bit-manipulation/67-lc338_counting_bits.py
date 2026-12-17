"""
338. Counting Bits -- LeetCode 75, Batch 7, seq 67.

Render a draft (720p) from the folder containing this file:
    manim -qm 67-lc338_counting_bits.py CountingBitsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 67-lc338_counting_bits.py CountingBitsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc338_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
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

ANS=[0,1,1,2,1,2,2,3,1,2,2]
def bit_boxes(bits,color=BLUE,size=0.78):
    g=VGroup()
    for i,b in enumerate(bits):
        c=chip(b,color if b=="1" else MUTED,size)
        c.move_to([(i-(len(bits)-1)/2)*(size+0.14),0,0]); g.add(c)
    return g

class CountingBitsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("338. Counting Bits — solved.",
            "Drop the last bit,\nreuse its count.",
            [0,1,1,2],[BLUE,BLUE,BLUE,GREEN],
            "O(n)","one constant-time step per number",
            "O(n)","the answer list itself; O(1) extra",
            "Linear time; the list is the output.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   EASY   •   BIT MANIPULATION","338.","Counting Bits",
            "Count the 1-bits in every number from 0 to n — in one pass.")
        demo=bit_boxes("1101",BLUE,0.9); demo.move_to([0,-0.35,0])
        lab=txt("13 = 1101 in binary   ->   three 1-bits",size=30,color=MUTED,font=MONO)
        lab.move_to([0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.2) for c in demo],lag_ratio=0.15,run_time=0.9),
                  FadeIn(lab))
        self.say("For each number up to n, how many one bits?")
        self.wait(3.8)
        self.mark("02")
        self.play(FadeOut(demo),FadeOut(lab),run_time=0.45)
        xs=[-4.8+1.6*i for i in range(7)]
        irow=VGroup(); brow=VGroup(); arow=VGroup()
        for i in range(7):
            t=txt(str(i),size=30,weight=BOLD,font=MONO); t.move_to([xs[i],0.55,0]); irow.add(t)
            b=txt(format(i,"03b"),size=26,color=MUTED,font=MONO); b.move_to([xs[i],-0.05,0]); brow.add(b)
            c=chip(ANS[i],GREEN,0.78); c.move_to([xs[i],-0.95,0]); arow.add(c)
        ilab=txt("i =",size=26,color=MUTED,font=MONO); ilab.move_to([-6.05,0.55,0])
        alab=txt("ans =",size=26,color=GREEN,weight=BOLD,font=MONO); alab.move_to([-6.05,-0.95,0])
        note=txt("n = 6   ->   ans = [0, 1, 1, 2, 1, 2, 2]",size=32,color=YELLOW,weight=BOLD,font=MONO)
        note.move_to([0,-2.05,0])
        self.play(FadeIn(ilab),FadeIn(alab),
                  LaggedStart(*[FadeIn(t,shift=UP*0.12) for t in irow],lag_ratio=0.08,run_time=0.8),
                  FadeIn(brow))
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in arow],lag_ratio=0.1,run_time=0.9),
                  FadeIn(note,shift=UP*0.12))
        self.say("For n = 6, the counts are 0, 1, 1, 2, 1, 2, 2.")
        self.wait(5.4)
        self.clear(badge,title_row,hook,irow,brow,arow,ilab,alab,note)

    def main_scene(self):
        head=header("THE IDEA","Shift right: a smaller, solved number")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        before=bit_boxes("1101",BLUE,0.95); before.move_to([-2.6,0.95,0])
        blab=txt("13",size=32,color=BLUE,weight=BOLD,font=MONO); blab.move_to([-5.6,0.95,0])
        after=bit_boxes("0110",ORANGE,0.95); after.move_to([-2.6,-0.75,0])
        alab=txt("13 >> 1 = 6",size=32,color=ORANGE,weight=BOLD,font=MONO); alab.move_to([-5.85,-0.75,0])
        dropped=chip("1",RED,0.95); dropped.move_to([1.6,-0.75,0])
        dlab=txt("dropped bit\n= 13 & 1 = 1",size=26,color=RED,weight=BOLD,font=MONO)
        dlab.move_to([3.9,-0.75,0])
        arrow=Arrow([-2.6,0.3,0],[-2.6,-0.05,0],color=YELLOW,stroke_width=5)
        shift_lab=txt("shift right by 1",size=26,color=YELLOW,weight=BOLD); shift_lab.move_to([-0.4,0.15,0])
        ring=SurroundingRectangle(before[3],color=RED,buff=0.08,stroke_width=4,corner_radius=0.1)
        self.play(FadeIn(blab),LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in before],lag_ratio=0.12,run_time=0.9))
        self.play(Create(ring),run_time=0.45)
        self.play(Create(arrow),FadeIn(shift_lab),run_time=0.55)
        self.play(LaggedStart(*[FadeIn(c,shift=DOWN*0.15) for c in after],lag_ratio=0.12,run_time=0.9),
                  FadeIn(alab),FadeIn(dropped,shift=DOWN*0.3),FadeIn(dlab))
        self.say("Shifting right drops the last bit: 13 becomes 6.")
        self.wait(4.4)
        self.mark("04")
        self.play(FadeOut(before),FadeOut(after),FadeOut(blab),FadeOut(alab),FadeOut(dropped),
                  FadeOut(dlab),FadeOut(arrow),FadeOut(shift_lab),FadeOut(ring),run_time=0.5)
        formula=txt("ans[i]  =  ans[i >> 1]  +  (i & 1)",size=40,color=YELLOW,weight=BOLD,font=MONO)
        formula.move_to([0,1.15,0])
        sub1=txt("already counted",size=25,color=ORANGE,weight=BOLD); sub1.move_to([-0.9,0.35,0])
        sub2=txt("the dropped bit",size=25,color=RED,weight=BOLD); sub2.move_to([3.1,0.35,0])
        ex=txt("ans[13] = ans[6] + 1 = 2 + 1 = 3",size=34,color=GREEN,weight=BOLD,font=MONO)
        ex.move_to([0,-0.75,0])
        why=txt("i >> 1 is always smaller than i, so its answer is ready",
                size=27,color=MUTED); why.move_to([0,-1.65,0])
        self.play(FadeIn(formula,shift=UP*0.12),run_time=0.7)
        self.play(FadeIn(sub1),FadeIn(sub2),FadeIn(ex,shift=UP*0.12),FadeIn(why),run_time=0.8)
        self.say("Answer for i: answer for i shifted right, plus the dropped bit.")
        self.wait(5.2)
        self.play(FadeOut(formula),FadeOut(sub1),FadeOut(sub2),FadeOut(ex),FadeOut(why),run_time=0.5)
        # table 0..10
        xs=[-5.6+1.12*i for i in range(11)]
        irow=VGroup(); brow=VGroup()
        for i in range(11):
            t=txt(str(i),size=27,weight=BOLD,font=MONO); t.move_to([xs[i],1.6,0]); irow.add(t)
            b=txt(format(i,"04b"),size=21,color=MUTED,font=MONO); b.move_to([xs[i],1.05,0]); brow.add(b)
        ilab=txt("i",size=25,color=MUTED,weight=BOLD,font=MONO); ilab.move_to([-6.55,1.6,0])
        alab=txt("ans",size=25,color=GREEN,weight=BOLD,font=MONO); alab.move_to([-6.55,0.15,0])
        panel_box=panel(12.2,0.95).move_to([0,-1.55,0])
        self.play(FadeIn(ilab),FadeIn(alab),FadeIn(irow),FadeIn(brow),FadeIn(panel_box),run_time=0.7)
        chips=VGroup(); decision=None; src_ring=None; cur_ring=None
        for i in range(11):
            if i==0: self.mark("05")
            if i==5: self.mark("06")
            c=chip(ANS[i],GREEN,0.82); c.move_to([xs[i],0.15,0]); chips.add(c)
            if i==0:
                dtext="ans[0] = 0   (zero has no 1-bits)"
            else:
                dtext=f"ans[{i}] = ans[{i>>1}] + {i&1} = {ANS[i>>1]} + {i&1} = {ANS[i]}"
            new_dec=txt(dtext,size=30,color=GREEN,weight=BOLD,font=MONO); new_dec.move_to([0,-1.55,0])
            new_cur=SurroundingRectangle(irow[i],color=YELLOW,buff=0.09,stroke_width=3.5,corner_radius=0.08)
            anims=[FadeIn(c,shift=UP*0.15)]
            anims.append(Create(new_cur) if cur_ring is None else FadeTransform(cur_ring,new_cur))
            if i>0:
                new_src=SurroundingRectangle(chips[i>>1],color=ORANGE,buff=0.07,stroke_width=4,corner_radius=0.1)
                anims.append(Create(new_src) if src_ring is None else FadeTransform(src_ring,new_src))
                src_ring=new_src
            anims.append(FadeIn(new_dec) if decision is None else FadeTransform(decision,new_dec))
            self.play(*anims,run_time=0.5)
            cur_ring=new_cur; decision=new_dec
            if i==0: self.say("Start at zero. Then reuse each smaller answer.")
            if i==4: self.say("Four shifts to two, plus zero: one.")
            if i==5: self.say("Five reuses ans[2]. Six reuses ans[3].")
            if i==10: self.say("By ten, every entry reused an earlier one.")
            self.wait(0.4 if i not in (0,4,5,10) else [2.6,1.4,2.2,2.4][(0,4,5,10).index(i)])
        final=txt("ans = [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2]",size=30,color=YELLOW,weight=BOLD,font=MONO)
        final.move_to([0,-2.5,0])
        self.play(FadeIn(final,shift=UP*0.12),run_time=0.55)
        self.wait(2.2)
        self.clear(head,irow,brow,ilab,alab,panel_box,chips,decision,src_ring,cur_ring,final)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Zero and powers of two")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("n = 0","[0]","just one entry: zero itself",BLUE),
            ("power of two","8 = 1000 -> 1","a single set bit, always 1",ORANGE),
            ("odd vs even","i & 1 is the last bit","odd adds 1, even adds 0",GREEN),
        ]
        groups=[]
        for j,(title,big,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            b=txt(big,size=27,color=YELLOW,weight=BOLD,font=MONO)
            if b.width>3.5: b.scale_to_fit_width(3.5)
            b.move_to([x,0.15,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-0.95,0])
            g=VGroup(card,t,b,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.9)
        self.say("n = 0 gives just [0]. Powers of two give one.")
        self.wait(4.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","One loop, reusing smaller answers")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def countBits(n):",YELLOW,0),
            ("ans = [0] * (n + 1)",INK,1),
            ("for i in range(1, n + 1):",BLUE,1),
            ("ans[i] = ans[i >> 1] + (i & 1)",ORANGE,2),
            ("return ans",GREEN,1),
        ],height=3.6,size=28)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Make n + 1 slots; index zero is already correct.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.25,run_time=2.0))
        box=SurroundingRectangle(lines[1],color=YELLOW,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.5)
        self.wait(2.6)
        self.mark("09")
        box2=SurroundingRectangle(lines[3],color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Each i reuses ans[i >> 1], plus its last bit.")
        self.wait(5.6)
        box3=SurroundingRectangle(lines[4],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box2,box3),run_time=0.55)
        self.say("Return the finished list of counts.")
        self.wait(3.4)
        self.clear(head,card,lines,box3)
