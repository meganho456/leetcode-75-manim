"""
452. Minimum Number of Arrows to Burst Balloons -- LeetCode 75, Batch 7 (Intervals), seq 73.

Render a draft (720p) from the folder containing this file:
    manim -qm 73-lc452_minimum_number_of_arrows_to_burst_balloons.py MinArrowsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 73-lc452_minimum_number_of_arrows_to_burst_balloons.py MinArrowsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc452_narration_script.md onto this render. That voice is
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


INPUT=[(1,7),(2,5),(4,8),(10,13),(11,12)]
SORTED=[(2,5),(1,7),(4,8),(11,12),(10,13)]
COLORS=[BLUE,ORANGE,YELLOW,GREEN,RED]
def X452(v): return -5.6+0.8*v
def balloon(s,e,y,color):
    w=(e-s)*0.8-0.06
    b=Ellipse(width=w,height=0.52,stroke_color=color,stroke_width=3.5,
              fill_color=color,fill_opacity=0.22)
    b.move_to([(X452(s)+X452(e))/2,y,0])
    t=txt(f"[{s}, {e}]",size=24 if e-s>=2 else 18,weight=BOLD,font=MONO); t.move_to(b.get_center())
    return VGroup(b,t)
def axis452(y=-2.2):
    g=VGroup(Line([X452(0),y,0],[X452(14),y,0],color=MUTED,stroke_width=2.5))
    for v in range(0,15,2):
        g.add(Line([X452(v),y-0.09,0],[X452(v),y+0.09,0],color=MUTED,stroke_width=2.5))
        t=txt(str(v),size=21,color=MUTED,font=MONO); t.move_to([X452(v),y-0.34,0]); g.add(t)
    return g
def arrow_at(x,top=1.95,bottom=-1.85,color=GREEN):
    line=Line([x,bottom,0],[x,top,0],color=color,stroke_width=5)
    head=Polygon([x-0.16,top-0.34,0],[x+0.16,top-0.34,0],[x,top+0.12,0],
                 stroke_color=color,stroke_width=3,fill_color=color,fill_opacity=0.9)
    return VGroup(line,head)

class MinArrowsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("452. Minimum Number of Arrows — solved.",
            "Shoot at the earliest\nending balloon.",
            [5,12],[GREEN,GREEN],
            "O(n log n)","sorting by end time dominates the scan",
            "O(1)","extra space beyond the sort itself",
            "n log n time, constant extra space beyond the sort.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   INTERVALS","452.","Minimum Number of Arrows to Burst Balloons",
            "One vertical arrow bursts every balloon it passes through.")
        rows=[0.72-0.62*i for i in range(5)]
        bals=VGroup(*[balloon(s,e,rows[i],COLORS[i]) for i,(s,e) in enumerate(INPUT)])
        ax=axis452(-2.35)
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.15) for b in bals],lag_ratio=0.11,run_time=1.1),
                  FadeIn(ax))
        self.say("Each balloon spans an interval. Fewest arrows to burst them all?")
        self.wait(5.6)
        self.mark("02")
        a1=arrow_at(X452(5),top=1.15,bottom=-1.55)
        a2=arrow_at(X452(12),top=1.15,bottom=-1.55)
        l1=txt("arrow @ 5",size=24,color=GREEN,weight=BOLD,font=MONO); l1.move_to([X452(5),-2.02,0])
        l2=txt("arrow @ 12",size=24,color=GREEN,weight=BOLD,font=MONO); l2.move_to([X452(12),-2.02,0])
        self.play(Create(a1),FadeIn(l1),run_time=0.8)
        self.say("Three balloons share a stretch around 5; two more share 12.")
        self.play(Create(a2),FadeIn(l2),run_time=0.8)
        self.wait(0.6)
        self.wait(4.6)
        self.clear(badge,title_row,hook,bals,ax,a1,a2,l1,l2)

    def main_scene(self):
        head=header("THE IDEA","Shoot as far right as safely possible")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        b_ell=Ellipse(width=4.6,height=0.85,stroke_color=ORANGE,stroke_width=4,
                      fill_color=ORANGE,fill_opacity=0.22)
        b_ell.move_to([-0.6,0.95,0])
        b_lab=txt("[2, 5]",size=34,weight=BOLD,font=MONO); b_lab.move_to([-0.6,0.95,0])
        b=VGroup(b_ell,b_lab)
        safe=Rectangle(width=4.6,height=0.85,stroke_color=YELLOW,stroke_width=2,
                       fill_color=YELLOW,fill_opacity=0.14)
        safe.move_to([-0.6,0.95,0])
        lab=txt("any arrow in [2, 5] bursts this balloon",size=28,color=YELLOW,weight=BOLD)
        lab.move_to([0,1.75,0])
        star=txt("★ shoot at 5: the rightmost safe point",size=29,color=GREEN,weight=BOLD)
        star.move_to([0,-0.05,0])
        note=txt("The earliest end is the best shot: furthest right, yet still guaranteed to hit.",
                 size=27,color=INK,weight=BOLD)
        if note.width>12.2: note.scale_to_fit_width(12.2)
        note.move_to([0,-1.15,0])
        a=arrow_at(1.7,top=1.6,bottom=0.3)
        self.play(FadeIn(b,shift=UP*0.15),FadeIn(lab),run_time=0.8)
        self.play(FadeIn(safe),run_time=0.6)
        self.say("For the earliest-ending balloon, shoot at its end: rightmost safe point.")
        self.play(Create(a),FadeIn(star),run_time=0.8)
        self.wait(2.2)
        self.play(FadeIn(note,shift=UP*0.15),run_time=0.7)
        self.wait(3.6)
        self.clear(head,b,safe,lab,star,note,a,run_time=0.55)
        # sorted + overlap
        head=header("THE SCAN","Sort by end, track the shared overlap")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("04")
        rows=[1.45-0.62*i for i in range(5)]
        bals=[balloon(s,e,rows[i],[ORANGE,BLUE,YELLOW,RED,GREEN][i]) for i,(s,e) in enumerate(SORTED)]
        end_labs=VGroup()
        for i,(s,e) in enumerate(SORTED):
            t=txt(f"end {e}",size=21,color=YELLOW,weight=BOLD,font=MONO)
            t.move_to([X452(e)+0.68,rows[i],0]); end_labs.add(t)
        ax=axis452(-2.0)
        sort_note=txt("sorted by end:  5, 7, 8, 12, 13",size=28,color=YELLOW,weight=BOLD,font=MONO)
        sort_note.move_to([0,-2.78,0])
        self.play(LaggedStart(*[FadeIn(b,shift=LEFT*0.2) for b in bals],lag_ratio=0.1,run_time=1.1),
                  FadeIn(ax),FadeIn(end_labs))
        self.say("Sort by end: 5, 7, 8, 12, 13. Track each group's shared overlap.")
        self.play(FadeIn(sort_note,shift=UP*0.12),run_time=0.6)
        self.wait(5.4)
        self.play(FadeOut(sort_note),FadeOut(end_labs),run_time=0.45)
        self.mark("05")
        def band(lo,hi,y_top,y_bot,label):
            r=Rectangle(width=X452(hi)-X452(lo),height=y_top-y_bot,stroke_color=YELLOW,
                        stroke_width=2.5,fill_color=YELLOW,fill_opacity=0.13)
            r.move_to([(X452(lo)+X452(hi))/2,(y_top+y_bot)/2,0])
            t=txt(label,size=25,color=YELLOW,weight=BOLD,font=MONO)
            t.move_to([(X452(lo)+X452(hi))/2,-2.78,0])
            return VGroup(r,t)
        status=None; cur_band=None
        steps=[
            (0,2,5,"group overlap = [2, 5]","[2,5] starts the group: overlap [2, 5]."),
            (1,2,5,"group overlap = [2, 5]  (unchanged)","[1,7] contains [2,5]: overlap stays [2, 5]."),
            (2,4,5,"group overlap = [4, 5]  (shrunk!)","[4,8] shrinks the overlap to [4, 5]."),
        ]
        for i,lo,hi,label,cap in steps:
            ring=SurroundingRectangle(bals[i],color=ORANGE,buff=0.09,stroke_width=4,corner_radius=0.12)
            self.play(Create(ring),run_time=0.4)
            self.say(cap)
            nb=band(lo,hi,rows[0]+0.36,rows[i]-0.36,label)
            anims=[FadeOut(ring)]
            if cur_band is None: anims.append(FadeIn(nb))
            else: anims.append(FadeTransform(cur_band,nb))
            self.play(*anims,run_time=0.7)
            cur_band=nb
            self.wait(1.9)
        self.mark("06")
        a1=arrow_at(X452(5),top=rows[0]+0.55,bottom=rows[2]-0.55)
        burst=VGroup(*[txt("✕",size=36,color=RED,weight=BOLD).move_to([X452(5),rows[i],0])
                       for i in range(3)])
        self.say("Shoot at 5 — the minimum end — bursting all three at once.")
        self.play(Create(a1),run_time=0.7)
        self.play(FadeIn(burst),run_time=0.6)
        self.wait(2.6)
        nb=band(11,12,rows[3]+0.36,rows[4]-0.36,"new group overlap = [11, 12]")
        self.play(FadeTransform(cur_band,nb),run_time=0.7)
        cur_band=nb
        self.say("[11,12] starts after 5: new group, overlap [11, 12].")
        self.wait(2.2)
        a2=arrow_at(X452(12),top=rows[3]+0.55,bottom=rows[4]-0.55)
        burst2=VGroup(*[txt("✕",size=36,color=RED,weight=BOLD).move_to([X452(12),rows[i],0])
                        for i in (3,4)])
        ans=txt("arrows = 2   ✓",size=32,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.78,0])
        self.play(Create(a2),run_time=0.7)
        self.play(FadeIn(burst2),FadeTransform(cur_band,ans),run_time=0.7)
        self.say("Arrow at 12 bursts both. Total: 2 arrows.")
        self.wait(3.0)
        self.clear(head,*bals,ax,a1,a2,burst,burst2,ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Single, touching, separate")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        def mini(s,e,x,y,color,scale=0.55):
            w=max((e-s)*scale,1.15)
            b=Ellipse(width=w,height=0.42,stroke_color=color,stroke_width=3,
                      fill_color=color,fill_opacity=0.22)
            b.move_to([x+(s+e)/2*scale-2.5*scale,y,0])
            t=txt(f"[{s},{e}]",size=19,weight=BOLD,font=MONO); t.move_to(b.get_center())
            return VGroup(b,t)
        cols=[
            ("one balloon",[(2,5)],"arrows = 1","shoot anywhere inside",BLUE),
            ("touching",[(1,3),(3,5)],"arrows = 1","both contain x = 3",ORANGE),
            ("separate",[(1,2),(4,5)],"arrows = 2","no shared point at all",GREEN),
        ]
        groups=[]
        for j,(title,ivs,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            row=VGroup()
            for k,(s,e) in enumerate(ivs):
                row.add(mini(s,e,x,0.45-0.6*k,color))
            if j==1:
                a=arrow_at(x+(3-2.5)*0.55,top=0.85,bottom=-0.5)
                row.add(a)
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-1.15,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.8,0])
            g=VGroup(card,t,row,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(1.1)
        self.say("One balloon: 1 arrow. Touching balloons share a point. Separate: one each.")
        self.wait(3.6)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Remember where the current arrow sits")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def findMinArrowShots(points):",YELLOW,0),
            ("points.sort(key=lambda p: p[1])",INK,1),
            ("arrows = 0",INK,1),
            ("arrow_x = float('-inf')",INK,1),
            ("for start, end in points:",BLUE,1),
            ("if start > arrow_x:   # not burst yet",ORANGE,2),
            ("arrows += 1",GREEN,3),
            ("arrow_x = end   # shoot at its end",GREEN,3),
            ("return arrows",GREEN,1),
        ],height=4.2,size=26)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Sort by end; remember the current arrow, starting before everything.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.2,run_time=2.1))
        self.wait(4.4)
        box=SurroundingRectangle(VGroup(lines[5],lines[6],lines[7]),color=ORANGE,buff=0.1,
                                 stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("Starts after the arrow? Fire a new one at its end. Else it's already burst.")
        self.wait(5.2)
        box2=SurroundingRectangle(lines[8],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Touching counts as burst, because the test is strictly greater.")
        self.wait(3.4)
        self.clear(head,card,lines,box2)
