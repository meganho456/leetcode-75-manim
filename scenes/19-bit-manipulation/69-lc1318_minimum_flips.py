"""
1318. Minimum Flips to Make a OR b Equal to c -- LeetCode 75, Batch 7, seq 69.

Render a draft (720p) from the folder containing this file:
    manim -qm 69-lc1318_minimum_flips.py MinFlipsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 69-lc1318_minimum_flips.py MinFlipsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1318_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
    SurroundingRectangle, Text, VGroup, Write,
)
BG="#0B1020"; PANEL="#151D33"; PANEL_EDGE="#2A3656"; INK="#F4F7FF"
MUTED="#9AA7C7"; BLUE="#4DA3FF"; ORANGE="#FF9F43"; GREEN="#3DDC84"
YELLOW="#FFD166"; RED="#FF6B6B"; PURPLE="#B388FF"; SANS="Noto Sans"; MONO="DejaVu Sans Mono"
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
def word_chip(word,color,w=2.2):
    box=RoundedRectangle(corner_radius=0.14,width=w,height=0.62,stroke_color=color,stroke_width=3,fill_color=color,fill_opacity=0.14)
    lab=txt(word,size=28,weight=BOLD,font=MONO)
    if lab.width>w-0.15: lab.scale_to_fit_width(w-0.15)
    lab.move_to(box.get_center()); return VGroup(box,lab)
def code_card(lines_spec,width=11.9,height=4.3,size=24):
    card=panel(width,height).move_to([0,-0.25,0]); lines=VGroup()
    top_y=card.get_center()[1]+height/2-0.42
    step=(height-0.8)/max(len(lines_spec)-1,1)
    for k,(s,color,indent) in enumerate(lines_spec):
        line=txt(s,size=size,color=color,font=MONO)
        if line.width>width-1.0: line.scale_to_fit_width(width-1.0)
        line.move_to([0,top_y-k*step,0])
        line.shift(RIGHT*(-(width/2-0.45)+indent*0.42+line.width/2)); lines.add(line)
    return card,lines
def cost_card(title,big,note,color):
    card=panel(5.55,2.25); note_t=txt(note,size=23,color=MUTED)
    if note_t.width>5.0: note_t.scale_to_fit_width(5.0)
    inner=VGroup(txt(title,size=27,color=color,weight=BOLD),txt(big,size=40,weight=BOLD,font=MONO),note_t).arrange(DOWN,buff=0.2)
    inner.move_to(card.get_center()); return VGroup(card,inner)
def node_circle(label,color,r=0.34,end=False):
    c=Circle(radius=r,stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.18)
    lab=txt(label,size=28,weight=BOLD,font=MONO); lab.move_to(c.get_center())
    g=VGroup(c,lab)
    if end:
        ring=Circle(radius=r+0.11,stroke_color=GREEN,stroke_width=3)
        g=VGroup(ring,c,lab)
    return g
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
        title=txt(title_text,size=48,weight=BOLD)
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
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(3.4)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(2.4)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.4,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([2.9,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(3.4)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.4)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)

A_BITS=[0,1,1,0]; B_BITS=[0,1,0,1]; C_BITS=[1,0,1,0]; COSTS=[1,2,0,1]
COLX=[-2.55,-0.85,0.85,2.55]
def bit_table(cy=0.0,highlight=None,show_costs=False,dim_ok=False):
    rows=[("a = 6",A_BITS,BLUE),("b = 5",B_BITS,PURPLE),("c = 10",C_BITS,YELLOW)]
    g=VGroup()
    for r,(label,bits,color) in enumerate(rows):
        y=cy+0.92-r*0.92
        lab=txt(label,size=30,color=color,weight=BOLD,font=MONO); lab.move_to([-4.55,y,0]); g.add(lab)
        for i,bit in enumerate(bits):
            col=color
            if highlight is not None and i!=highlight: col=MUTED
            if dim_ok and COSTS[i]==0: col=MUTED
            c=chip(bit,col,0.82); c.move_to([COLX[i],y,0]); g.add(c)
    if show_costs:
        lab=txt("flips",size=28,color=GREEN,weight=BOLD,font=MONO); lab.move_to([-4.55,cy-1.85,0]); g.add(lab)
        for i,cost in enumerate(COSTS):
            col=GREEN if cost else MUTED
            if highlight is not None and i!=highlight: col=MUTED
            c=chip(cost,col,0.82); c.move_to([COLX[i],cy-1.85,0]); g.add(c)
    if highlight is not None:
        ring=RoundedRectangle(corner_radius=0.16,width=1.15,height=3.55,stroke_color=ORANGE,stroke_width=4)
        ring.move_to([COLX[highlight],cy,0]); g.add(ring)
    return g

class MinFlipsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("1318. Minimum Flips — solved.",
            "Judge every column\non its own.",
            [1,2,0,1],[GREEN,ORANGE,MUTED,GREEN],
            "O(1)","at most 31 bit columns to check",
            "O(1)","just a flip counter",
            "Constant time, constant space.")
    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BIT MANIPULATION","1318.",
            "Minimum Flips to Make a OR b Equal to c",
            "Flip bits in a or b until a OR b matches c.")
        table=bit_table(cy=-0.75)
        self.play(FadeIn(table,shift=UP*0.2),run_time=0.9)
        self.say("Flip bits in a or b until their OR equals c.")
        self.wait(3.6)
        self.mark("02")
        table2=bit_table(cy=-0.35,show_costs=True)
        ans=txt("total flips = 1 + 2 + 0 + 1 = 4",size=32,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.88,0])
        self.play(FadeOut(table),FadeIn(table2),FadeIn(ans,shift=UP*0.15),run_time=0.8)
        self.say("a = 6, b = 5, c = 10. The answer is 4 flips.")
        self.wait(5.4)
        self.clear(badge,title_row,hook,table2,ans)
    def main_scene(self):
        head=header("THE IDEA","Bit columns never interact")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        cols=VGroup()
        for i in range(4):
            card=panel(2.5,2.9).move_to([-4.5+3.0*i,0.1,0])
            inner=VGroup(chip(A_BITS[i],BLUE,0.7),chip(B_BITS[i],PURPLE,0.7),chip(C_BITS[i],YELLOW,0.7)).arrange(DOWN,buff=0.22)
            inner.move_to([-4.5+3.0*i,0.1,0])
            cols.add(VGroup(card,inner))
        note=txt("OR works column by column — no carries, no borrowing.",size=29,color=MUTED)
        note.move_to([0,-1.95,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.18) for c in cols],lag_ratio=0.15,run_time=1.2),FadeIn(note))
        self.say("Each column is independent. Judge and fix it alone.")
        self.wait(5.6)
        self.play(FadeOut(cols),FadeOut(note),run_time=0.5)
        # mark 04: c = 1 cases
        self.mark("04")
        title=txt("c bit = 1  →  the OR must be 1",size=34,color=YELLOW,weight=BOLD,font=MONO)
        title.move_to([0,1.78,0]); self.play(FadeIn(title),run_time=0.6)
        cases=[(0,0,"flip either one","cost 1",ORANGE),(1,0,"already 1","cost 0",GREEN),(0,1,"already 1","cost 0",GREEN)]
        groups=self.case_cards(cases,1)
        self.say("c = 1 needs a one. Both zero? Flip either: cost 1.")
        self.wait(5.8)
        self.play(FadeOut(title),FadeOut(groups),run_time=0.5)
        # mark 05: c = 0 cases
        self.mark("05")
        title=txt("c bit = 0  →  both bits must be 0",size=34,color=YELLOW,weight=BOLD,font=MONO)
        title.move_to([0,1.78,0]); self.play(FadeIn(title),run_time=0.6)
        cases=[(0,0,"already 0","cost 0",GREEN),(1,0,"flip the one","cost 1",ORANGE),(1,1,"flip BOTH ones","cost 2",RED)]
        groups=self.case_cards(cases,0)
        self.say("c = 0 needs both zero. Two ones cost two flips!")
        self.wait(6.2)
        self.play(FadeOut(title),FadeOut(groups),run_time=0.5)
        # mark 06: walk columns
        self.mark("06")
        total_lab=txt("running total = 0",size=32,color=GREEN,weight=BOLD,font=MONO)
        total_lab.move_to([4.25,1.75,0])
        table=bit_table(cy=0.15,show_costs=True)
        self.play(FadeIn(table),FadeIn(total_lab),run_time=0.8)
        self.say("Walk the columns and add each column's cost.")
        running=0; ring=None
        notes=["c=1, both 0 → flip one (+1)","c=0, both 1 → flip both (+2)","c=1, OR already 1 (+0)","c=0, one stray 1 (+1)"]
        for i in range(4):
            running+=COSTS[i]
            new_ring=RoundedRectangle(corner_radius=0.16,width=1.15,height=3.95,stroke_color=ORANGE,stroke_width=4)
            new_ring.move_to([COLX[i],-0.32,0])
            new_total=txt(f"running total = {running}",size=32,color=GREEN,weight=BOLD,font=MONO)
            new_total.move_to([4.25,1.75,0])
            note=txt(notes[i],size=29,color=ORANGE,weight=BOLD,font=MONO); note.move_to([-2.5,1.75,0])
            anims=[FadeTransform(total_lab,new_total),FadeIn(note)]
            if ring is None: anims.append(Create(new_ring))
            else: anims.append(FadeTransform(ring,new_ring))
            self.play(*anims,run_time=0.7)
            total_lab=new_total; ring=new_ring
            self.wait(1.55)
            self.play(FadeOut(note),run_time=0.3)
        ans=txt("answer = 4 flips",size=36,color=GREEN,weight=BOLD,font=MONO); ans.move_to([0,-2.75,0])
        self.play(FadeIn(ans,shift=UP*0.15),run_time=0.6)
        self.say("1 + 2 + 0 + 1 = 4 flips.")
        self.wait(2.8)
        self.clear(head,table,total_lab,ring,ans)
    def case_cards(self,cases,cbit):
        groups=VGroup()
        for j,(abit,bbit,action,cost,color) in enumerate(cases):
            x=-4.15+4.15*j
            card=panel(3.85,3.7).move_to([x,-0.65,0])
            rows=VGroup(
                txt(f"a = {abit}",size=30,color=BLUE,weight=BOLD,font=MONO),
                txt(f"b = {bbit}",size=30,color=PURPLE,weight=BOLD,font=MONO),
                txt(f"c = {cbit}",size=30,color=YELLOW,weight=BOLD,font=MONO),
            ).arrange(DOWN,buff=0.18); rows.move_to([x,0.35,0])
            act=txt(action,size=26,color=MUTED); act.move_to([x,-1.15,0])
            cst=txt(cost,size=34,color=color,weight=BOLD,font=MONO); cst.move_to([x,-1.82,0])
            g=VGroup(card,rows,act,cst); groups.add(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.55)
        return groups
    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Already matching, zeros, wide numbers")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[("already equal","a=1, b=2, c=3","cost 0","OR already matches",GREEN),
              ("all zeros","a=0, b=0, c=0","cost 0","nothing to flip",BLUE),
              ("c needs bits","a=0, b=0, c=7","cost 3","one flip per 1 in c",ORANGE)]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=29,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            v=txt(vals,size=28,weight=BOLD,font=MONO); v.move_to([x,0.25,0])
            r=txt(result,size=32,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.75,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.55,0])
            g=VGroup(card,t,v,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75); self.wait(0.8)
        self.say("Matching costs 0. Cover enough bits for the largest number.")
        self.wait(3.2)
        self.clear(head,*groups)
    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Read the lowest bit, then shift")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def minFlips(a, b, c):",YELLOW,0),
            ("flips = 0",INK,1),
            ("while a or b or c:",BLUE,1),
            ("abit, bbit, cbit = a & 1, b & 1, c & 1",INK,2),
            ("if cbit == 1:",YELLOW,2),
            ("if abit == 0 and bbit == 0: flips += 1",ORANGE,3),
            ("else:",YELLOW,2),
            ("flips += abit + bbit",RED,3),
            ("a >>= 1; b >>= 1; c >>= 1",BLUE,2),
            ("return flips",GREEN,1),
        ],height=4.5,size=24)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Loop while bits remain, reading the lowest bit of each.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.2))
        self.wait(5.2)
        box=SurroundingRectangle(lines[5],color=ORANGE,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("c = 1 with both zero adds 1; c = 0 adds the ones present.")
        self.wait(3.4)
        box2=SurroundingRectangle(lines[7],color=RED,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55); self.wait(2.6)
        box3=SurroundingRectangle(lines[8],color=BLUE,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box2,box3),run_time=0.55)
        self.say("Shift right and repeat for the next column.")
        self.wait(2.8)
        self.clear(head,card,lines,box3)
