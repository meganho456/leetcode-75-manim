"""
136. Single Number -- LeetCode 75, Batch 7, seq 68.

Render a draft (720p) from the folder containing this file:
    manim -qm 68-lc136_single_number.py SingleNumberVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 68-lc136_single_number.py SingleNumberVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc136_narration_script.md onto this render. That voice is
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

NUMS=[7,3,5,3,7]
STEPS=[(0,7,7),(7,3,4),(4,5,1),(1,3,2),(2,7,5)]
def bit_stack(rows):
    # rows: list of (label, bits, color)
    g=VGroup()
    for r,(lab,bits,color) in enumerate(rows):
        y=-r*0.78
        t=txt(lab,size=27,color=color,weight=BOLD,font=MONO); t.move_to([-1.55,y,0]); g.add(t)
        for i,b in enumerate(bits):
            c=chip(b,color if b=="1" else MUTED,0.62)
            c.move_to([-0.55+i*0.76,y,0]); g.add(c)
    return g

class SingleNumberVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("136. Single Number — solved.",
            "Pairs cancel.\nThe loner survives.",
            [7,3,5],[BLUE,ORANGE,GREEN],
            "O(n)","one pass, XOR-ing each value once",
            "O(1)","a single accumulator, no hash set",
            "Linear time, constant extra space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   EASY   •   BIT MANIPULATION","136.","Single Number",
            "Every value appears exactly twice — except one. Find the loner.")
        xs=[-4.6,-2.3,0.0,2.3,4.6]
        cols=[BLUE,ORANGE,GREEN,ORANGE,BLUE]
        chips=VGroup()
        for i,v in enumerate(NUMS):
            c=chip(v,cols[i],0.95); c.move_to([xs[i],-0.35,0]); chips.add(c)
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.2) for c in chips],lag_ratio=0.12,run_time=1.0))
        self.say("Everything appears twice, except one value.")
        self.wait(3.4)
        self.mark("02")
        pair1=VGroup(Line([-4.6,0.42,0],[4.6,0.42,0],color=BLUE,stroke_width=3),
                     Line([-4.6,0.42,0],[-4.6,0.22,0],color=BLUE,stroke_width=3),
                     Line([4.6,0.42,0],[4.6,0.22,0],color=BLUE,stroke_width=3),
                     txt("7 pair",size=24,color=BLUE,weight=BOLD,font=MONO).move_to([-3.45,0.72,0]))
        pair2=VGroup(Line([-2.3,-1.12,0],[2.3,-1.12,0],color=ORANGE,stroke_width=3),
                     Line([-2.3,-1.12,0],[-2.3,-0.92,0],color=ORANGE,stroke_width=3),
                     Line([2.3,-1.12,0],[2.3,-0.92,0],color=ORANGE,stroke_width=3),
                     txt("3 pair",size=24,color=ORANGE,weight=BOLD,font=MONO).move_to([1.35,-1.42,0]))
        ring=SurroundingRectangle(chips[2],color=GREEN,buff=0.12,stroke_width=4.5,corner_radius=0.12)
        note=txt("7s pair up, 3s pair up  ->  5 is left alone",size=31,color=GREEN,weight=BOLD,font=MONO)
        note.move_to([0,-2.1,0])
        self.play(FadeIn(pair1),FadeIn(pair2),Create(ring),FadeIn(note,shift=UP*0.12),run_time=0.8)
        self.say("Seven, three, five, three, seven. Five stands alone.")
        self.wait(5.2)
        self.clear(badge,title_row,hook,chips,pair1,pair2,ring,note)

    def main_scene(self):
        head=header("THE IDEA","XOR: same bits cancel, different bits stay")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        rules=[("0 ^ 0 = 0",MUTED),("0 ^ 1 = 1",BLUE),("1 ^ 0 = 1",BLUE),("1 ^ 1 = 0",RED)]
        cards=VGroup()
        for j,(r,color) in enumerate(rules):
            x=-4.65+3.1*j
            card=panel(2.8,1.7).move_to([x,0.85,0])
            t=txt(r,size=34,color=color,weight=BOLD,font=MONO); t.move_to([x,0.85,0])
            cards.add(VGroup(card,t))
        note=txt("XOR compares bits column by column: equal -> 0, different -> 1",
                 size=28,color=MUTED); note.move_to([0,-0.55,0])
        note2=txt("written  ^  in Python",size=26,color=YELLOW,weight=BOLD,font=MONO)
        note2.move_to([0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in cards],lag_ratio=0.18,run_time=1.1))
        self.play(FadeIn(note),FadeIn(note2),run_time=0.6)
        self.say("XOR: same bits give zero, different bits give one.")
        self.wait(4.6)
        self.mark("04")
        self.play(FadeOut(cards),FadeOut(note),FadeOut(note2),run_time=0.5)
        left=bit_stack([("7","111",BLUE),("^ 7","111",BLUE),("= 0","000",RED)])
        left.move_to([-3.3,0.95,0])
        right=bit_stack([("5","101",GREEN),("^ 0","000",MUTED),("= 5","101",GREEN)])
        right.move_to([3.3,0.95,0])
        lnote=txt("x ^ x = 0\npairs erase themselves",size=27,color=RED,weight=BOLD)
        lnote.move_to([-3.3,-1.75,0])
        rnote=txt("x ^ 0 = x\nzero changes nothing",size=27,color=GREEN,weight=BOLD)
        rnote.move_to([3.3,-1.75,0])
        self.play(FadeIn(left,shift=UP*0.15),run_time=0.8)
        self.play(FadeIn(right,shift=UP*0.15),FadeIn(lnote),FadeIn(rnote),run_time=0.8)
        self.say("Any number XOR itself is zero. XOR zero changes nothing.")
        self.wait(5.0)
        self.play(FadeOut(left),FadeOut(right),FadeOut(lnote),FadeOut(rnote),run_time=0.5)
        # running accumulator
        xs=[-4.6,-2.3,0.0,2.3,4.6]
        cols=[BLUE,ORANGE,GREEN,ORANGE,BLUE]
        chips=VGroup()
        for i,v in enumerate(NUMS):
            c=chip(v,cols[i],0.85); c.move_to([xs[i],1.55,0]); chips.add(c)
        acc_card=panel(5.6,1.9).move_to([-2.9,-0.55,0])
        acc_lab=txt("accumulator ans",size=25,color=MUTED,weight=BOLD); acc_lab.move_to([-2.9,0.05,0])
        acc_val=txt("0  =  000",size=42,color=YELLOW,weight=BOLD,font=MONO); acc_val.move_to([-2.9,-0.95,0])
        panel_box=panel(6.3,1.9).move_to([3.05,-0.55,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in chips],lag_ratio=0.08,run_time=0.8),
                  FadeIn(acc_card),FadeIn(acc_lab),FadeIn(acc_val),FadeIn(panel_box))
        decision=None; ring=None
        captions=[
            "Start at zero. XOR seven: ans is seven.",
            "XOR three: seven becomes four.",
            "XOR five: four becomes one.",
            "XOR three again: one becomes two.",
            "XOR seven again: two becomes five. Done!",
        ]
        for i,(old,x,new) in enumerate(STEPS):
            if i==0: self.mark("05")
            if i==2: self.mark("06")
            new_ring=SurroundingRectangle(chips[i],color=YELLOW,buff=0.1,stroke_width=4,corner_radius=0.1)
            new_acc=txt(f"{new}  =  {format(new,'03b')}",size=42,color=YELLOW,weight=BOLD,font=MONO)
            new_acc.move_to([-2.9,-0.95,0])
            dtext=f"{old} ^ {x} = {new}\n{format(old,'03b')} ^ {format(x,'03b')} = {format(new,'03b')}"
            new_dec=txt(dtext,size=31,color=GREEN,weight=BOLD,font=MONO); new_dec.move_to([3.05,-0.55,0])
            anims=[FadeTransform(acc_val,new_acc)]
            anims.append(Create(new_ring) if ring is None else FadeTransform(ring,new_ring))
            anims.append(FadeIn(new_dec) if decision is None else FadeTransform(decision,new_dec))
            self.play(*anims,run_time=0.65)
            ring=new_ring; acc_val=new_acc; decision=new_dec
            self.say(captions[i])
            self.wait([2.4,2.2,2.4,2.2,3.0][i])
        final=txt("both pairs cancelled  ->  answer = 5",size=32,color=GREEN,weight=BOLD,font=MONO)
        final.move_to([0,-2.35,0])
        self.play(FadeIn(final,shift=UP*0.12),run_time=0.55)
        self.wait(2.4)
        self.clear(head,chips,acc_card,acc_lab,acc_val,panel_box,decision,ring,final)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Loner zero, loner negative")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("one element","[9] -> 9","it is its own answer",BLUE),
            ("loner is zero","[0, 5, 5] -> 0","zero survives the pair",ORANGE),
            ("negatives","[-3, 7, -3] -> 7","Python XOR handles sign too",GREEN),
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
        self.say("One element answers itself. Zero and negatives work too.")
        self.wait(4.2)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Fold everything into one accumulator")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def singleNumber(nums):",YELLOW,0),
            ("ans = 0",INK,1),
            ("for x in nums:",BLUE,1),
            ("ans ^= x",ORANGE,2),
            ("return ans",GREEN,1),
        ],height=3.6,size=28)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Start the accumulator at zero, the identity.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.25,run_time=2.0))
        box=SurroundingRectangle(lines[1],color=YELLOW,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.5)
        self.wait(1.8)
        self.mark("09")
        box2=SurroundingRectangle(lines[3],color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("XOR each number in. Pairs cancel wherever they sit.")
        self.wait(4.6)
        box3=SurroundingRectangle(lines[4],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box2,box3),run_time=0.55)
        self.say("Return the accumulator: the single number.")
        self.wait(3.4)
        self.clear(head,card,lines,box3)
