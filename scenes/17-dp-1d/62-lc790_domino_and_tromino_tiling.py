"""
790. Domino and Tromino Tiling -- LeetCode 75, Batch 6 (DP 1D), seq 62.

Render a draft (720p) from the folder containing this file:
    manim -qm 62-lc790_domino_and_tromino_tiling.py DominoTrominoVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 62-lc790_domino_and_tromino_tiling.py DominoTrominoVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc790_narration_script.md onto this render. That voice is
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

CELL=0.62
def board(n,missing=(),fills=None,cell=CELL):
    """2 x n board centered at origin; fills maps (row,col)->color."""
    fills=fills or {}
    parts=VGroup()
    for r in range(2):
        for c in range(n):
            x=(c-(n-1)/2)*cell; y=(0.5-r)*cell
            if (r,c) in missing:
                sq=RoundedRectangle(corner_radius=0.06,width=cell*0.92,height=cell*0.92,
                                    stroke_color=MUTED,stroke_width=2,fill_opacity=0)
                sq.set_stroke(opacity=0.35)
                cross=txt("·",size=30,color=MUTED); cross.move_to([x,y,0])
                sq.move_to([x,y,0]); parts.add(VGroup(sq,cross))
            else:
                col=fills.get((r,c),BLUE)
                sq=RoundedRectangle(corner_radius=0.06,width=cell*0.92,height=cell*0.92,
                                    stroke_color=col,stroke_width=3,fill_color=col,
                                    fill_opacity=0.45 if (r,c) in fills else 0.13)
                sq.move_to([x,y,0]); parts.add(sq)
    return parts

class DominoTrominoVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("790. Domino and Tromino Tiling — solved.",
            "Two states capture\nevery right edge.",
            [1,2,5,11],[BLUE,BLUE,GREEN,GREEN],
            "O(n)","one pass, two recurrences per column",
            "O(1)","only the last f and g values are kept",
            "Linear time, constant extra space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP 1D","790.","Domino and Tromino Tiling",
            "Count the ways to fill a 2 × n board — no gaps, no overlaps.")
        b=board(4,fills={(0,0):ORANGE,(1,0):ORANGE,(0,1):GREEN,(0,2):GREEN,(1,1):GREEN,
                         (1,2):YELLOW,(1,3):YELLOW,(0,3):YELLOW})
        b.move_to([-2.6,-0.55,0])
        blab=txt("2 × 4 board",size=26,color=MUTED,font=MONO); blab.move_to([-2.6,-1.65,0])
        dom=board(1,fills={(0,0):ORANGE,(1,0):ORANGE}); dom.move_to([1.7,-0.55,0])
        dlab=txt("domino\n2 cells",size=25,color=ORANGE,weight=BOLD); dlab.move_to([1.7,-1.75,0])
        trom=board(2,missing=((1,1),),fills={(0,0):GREEN,(1,0):GREEN,(0,1):GREEN})
        trom.move_to([4.3,-0.55,0])
        tlab=txt("tromino\nL of 3 cells",size=25,color=GREEN,weight=BOLD); tlab.move_to([4.3,-1.75,0])
        self.play(FadeIn(b,shift=UP*0.15),FadeIn(blab),run_time=0.7)
        self.play(FadeIn(dom,shift=UP*0.15),FadeIn(dlab),FadeIn(trom,shift=UP*0.15),FadeIn(tlab),run_time=0.7)
        self.say("Fill a 2-by-n board with dominoes and L-shaped trominoes.")
        self.wait(3.6)
        self.mark("02")
        counts=VGroup()
        for i,v in enumerate([1,2,5,11]):
            c=chip(v,GREEN if i==3 else BLUE,0.66); c.move_to([-3.3+2.2*i,-2.30,0]); counts.add(c)
            lab=txt(f"n={i+1}",size=22,color=MUTED,font=MONO); lab.move_to([-3.3+2.2*i,-2.78,0]); counts.add(lab)
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in counts],lag_ratio=0.08,run_time=0.9))
        self.say("n = 1, 2, 3 give 1, 2, 5 ways. For n = 4, the answer is 11.")
        self.wait(6.4)
        self.clear(badge,title_row,hook,b,blab,dom,dlab,trom,tlab,counts)

    def main_scene(self):
        head=header("THE IDEA","Two states: full board, or one corner filled")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        fb=board(4); fb.move_to([-3.1,0.85,0])
        flab=txt("f[n]  full board",size=28,color=BLUE,weight=BOLD,font=MONO)
        flab.move_to([-3.1,-0.15,0])
        gb=board(4,missing=((0,3),),fills={(0,3):MUTED}); gb.move_to([3.1,0.85,0])
        glab=txt("g[n]  one corner filled",size=28,color=ORANGE,weight=BOLD,font=MONO)
        glab.move_to([3.1,-0.15,0])
        why=txt("a tromino can leave a single corner sticking out — one state is not enough",
                size=27,color=YELLOW,weight=BOLD)
        if why.width>12.2: why.scale_to_fit_width(12.2)
        why.move_to([0,-1.35,0])
        self.play(FadeIn(fb,shift=UP*0.15),FadeIn(flab),run_time=0.7)
        self.play(FadeIn(gb,shift=UP*0.15),FadeIn(glab),run_time=0.7)
        self.say("A tromino can leave a corner sticking out, so track two states.")
        self.play(FadeIn(why,shift=UP*0.12),run_time=0.6)
        self.wait(4.6)
        self.mark("04")
        fdef=txt("f[n] = tilings of the full board",size=29,color=BLUE,weight=BOLD,font=MONO)
        fdef.move_to([0,-2.15,0])
        self.say("f[n]: full board. g[n]: one corner cell already filled.")
        self.play(FadeTransform(why,fdef),run_time=0.6); why=fdef
        self.wait(7.6)
        self.play(FadeOut(fb),FadeOut(flab),FadeOut(gb),FadeOut(glab),FadeOut(why),run_time=0.5)
        # three ways to finish f[n]
        self.mark("05")
        ways=[
            ("vertical domino",board(3,fills={(0,2):ORANGE,(1,2):ORANGE}),"→ f[n-1]",ORANGE),
            ("two horizontal",board(3,fills={(0,1):GREEN,(0,2):GREEN,(1,1):GREEN,(1,2):GREEN}),"→ f[n-2]",GREEN),
            ("tromino (×2 mirrors)",board(3,fills={(0,2):YELLOW,(1,2):YELLOW,(0,1):YELLOW}),"→ g[n-1] each",YELLOW),
        ]
        groups=[]
        for j,(title,bd,result,color) in enumerate(ways):
            x=-4.15+4.15*j
            card=panel(3.85,3.3).move_to([x,0.15,0])
            t=txt(title,size=26,color=color,weight=BOLD,font=MONO)
            if t.width>3.5: t.scale_to_fit_width(3.5)
            t.move_to([x,1.35,0])
            bd.move_to([x,0.45,0])
            r=txt(result,size=28,color=color,weight=BOLD,font=MONO); r.move_to([x,-0.85,0])
            g=VGroup(card,t,bd,r); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.7)
        self.say("Finish the right edge: vertical domino, two horizontals, or a tromino.")
        self.wait(4.8)
        self.mark("06")
        formula=txt("f[n] = f[n-1] + f[n-2] + 2·g[n-1]",size=36,color=YELLOW,weight=BOLD,font=MONO)
        formula.move_to([0,-2.15,0])
        self.play(FadeIn(formula,shift=UP*0.12),run_time=0.6)
        self.say("So f[n] = f[n-1] + f[n-2] + twice g[n-1].")
        self.wait(5.2)
        self.play(FadeOut(formula),*[FadeOut(g) for g in groups],run_time=0.5)
        # g recurrence + table
        self.mark("07")
        gways=[
            ("domino pairs left",board(3,missing=((0,2),),fills={(1,1):ORANGE,(1,2):ORANGE}),"→ g[n-1]",ORANGE),
            ("tromino closes it",board(3,missing=((0,2),),fills={(1,2):GREEN,(1,1):GREEN,(0,1):GREEN}),"→ f[n-2]",GREEN),
        ]
        ggroups=[]
        for j,(title,bd,result,color) in enumerate(gways):
            x=-3.1+6.2*j
            card=panel(5.4,2.9).move_to([x,0.95,0])
            t=txt(title,size=27,color=color,weight=BOLD,font=MONO); t.move_to([x,2.0,0])
            bd.move_to([x,1.15,0])
            r=txt(result,size=28,color=color,weight=BOLD,font=MONO); r.move_to([x,0.05,0])
            g=VGroup(card,t,bd,r); ggroups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
        gformula=txt("g[n] = g[n-1] + f[n-2]",size=34,color=YELLOW,weight=BOLD,font=MONO)
        gformula.move_to([0,-0.95,0])
        self.play(FadeIn(gformula,shift=UP*0.12),run_time=0.6)
        self.say("For g: domino stays in g, tromino returns to f. g[n] = g[n-1] + f[n-2].")
        self.wait(5.6)
        # table n=0..4
        self.play(*[FadeOut(g) for g in ggroups],FadeOut(gformula),run_time=0.5)
        rows=[("n",[0,1,2,3,4],MUTED),("f[n]",[1,1,2,5,11],BLUE),("g[n]",["—",0,1,2,4],ORANGE)]
        table=VGroup()
        for ri,(label,vals,color) in enumerate(rows):
            lab=txt(label,size=28,color=color,weight=BOLD,font=MONO)
            lab.move_to([-4.6,0.9-ri*1.05,0]); table.add(lab)
            for ci,v in enumerate(vals):
                c=chip(v,GREEN if (ri==1 and ci==4) else color,0.72)
                c.move_to([-2.6+1.55*ci,0.9-ri*1.05,0]); table.add(c)
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.1) for c in table],lag_ratio=0.05,run_time=1.4))
        self.say("Filling the table: f grows 1, 1, 2, 5, 11. Answer for n = 4 is 11.")
        self.wait(4.8)
        self.clear(head,table)

    def edge_scene(self):
        self.mark("08")
        head=header("EDGE CASES","Base cases and the modulo")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("f[0] = 1",board(1,missing=((0,0),(1,0))),"empty board:\none way (do nothing)",BLUE),
            ("f[1] = 1, g[1] = 0",board(1,missing=((0,0),),fills={(1,0):ORANGE}),"one column: vertical only;\nlone corner cannot tile",ORANGE),
            ("mod 10^9 + 7",board(2,fills={(0,0):GREEN,(1,0):GREEN,(0,1):YELLOW,(1,1):YELLOW}),"counts explode —\nreduce every step",GREEN),
        ]
        groups=[]
        for j,(title,bd,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=27,color=color,weight=BOLD,font=MONO)
            if t.width>3.5: t.scale_to_fit_width(3.5)
            t.move_to([x,1.15,0])
            bd.move_to([x,0.25,0])
            n=txt(note,size=24,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.25,0])
            g=VGroup(card,t,bd,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.8)
        self.say("Empty board counts as one; g[1] is zero; answer modulo 10^9 + 7.")
        self.wait(6.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("09")
        head=header("THE SOLUTION","Iterate upward, keep the last values")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def numTilings(n):",YELLOW,0),
            ("MOD = 10**9 + 7",MUTED,1),
            ("if n == 1: return 1",INK,1),
            ("f_prev2, f_prev1, g_prev = 1, 1, 0   # f[0], f[1], g[1]",BLUE,1),
            ("for i in range(2, n + 1):",BLUE,1),
            ("f_cur = (f_prev1 + f_prev2 + 2 * g_prev) % MOD",ORANGE,2),
            ("g_cur = (g_prev + f_prev2) % MOD",ORANGE,2),
            ("f_prev2, f_prev1, g_prev = f_prev1, f_cur, g_cur",INK,2),
            ("return f_prev1",GREEN,1),
        ],height=4.4,size=25)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Iterate upward, keeping the last two f values and the latest g.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.2))
        self.wait(2.6)
        box=SurroundingRectangle(VGroup(lines[5],lines[6]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.say("Each step applies both recurrences, then shifts the values forward.")
        self.wait(4.6)
        self.clear(head,card,lines,box)
