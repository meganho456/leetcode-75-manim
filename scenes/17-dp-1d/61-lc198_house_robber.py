"""
198. House Robber -- LeetCode 75, Batch 6 (DP 1D), seq 61.

Render a draft (720p) from the folder containing this file:
    manim -qm 61-lc198_house_robber.py HouseRobberVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 61-lc198_house_robber.py HouseRobberVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc198_narration_script.md onto this render. That voice is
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

NUMS=[2,7,9,3,1]
BEST=[2,7,11,11,12]
# (skip value or None, take value, winner text)
STEPS=[(None,2,"take 2"),(2,7,"take 7"),(7,11,"take 9"),(11,10,"skip 3"),(11,12,"take 1")]
HX=[-4.6,-2.3,0.0,2.3,4.6]

def house(amount,color=BLUE):
    body=RoundedRectangle(corner_radius=0.1,width=1.25,height=1.05,
                          stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.15)
    body.move_to([0,-0.28,0])
    roof=Polygon([-0.78,0.28,0],[0.78,0.28,0],[0,0.88,0],
                 stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.28)
    amt=txt(str(amount),size=38,weight=BOLD,font=MONO); amt.move_to([0,-0.28,0])
    return VGroup(roof,body,amt)

class HouseRobberVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("198. House Robber — solved.",
            "At every house:\ntake it, or skip it.",
            [2,9,1],[GREEN,GREEN,GREEN],
            "O(n)","one left-to-right pass over the houses",
            "O(1)","only the last two best values are kept",
            "Linear time, constant extra space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP 1D","198.","House Robber",
            "Maximize the loot — but never two neighboring houses.")
        houses=VGroup()
        for i,v in enumerate(NUMS):
            h=house(v,GREEN if i in (0,2,4) else MUTED); h.move_to([HX[i],-0.15,0]); houses.add(h)
        self.play(LaggedStart(*[FadeIn(h,shift=UP*0.2) for h in houses],lag_ratio=0.12,run_time=1.1))
        self.say("Pick houses for the most loot, never two in a row.")
        self.wait(3.4)
        self.mark("02")
        plan=txt("take 2 + 9 + 1 = 12",size=36,color=GREEN,weight=BOLD,font=MONO)
        plan.move_to([0,-1.75,0])
        cross=VGroup(*[txt("skip",size=24,color=RED,weight=BOLD,font=MONO).move_to([HX[i],-1.15,0]) for i in (1,3)])
        self.play(FadeIn(plan,shift=UP*0.15),FadeIn(cross),run_time=0.7)
        self.say("Houses hold 2, 7, 9, 3, 1. Best plan: 2 + 9 + 1 = 12.")
        self.wait(6.0)
        self.clear(badge,title_row,hook,houses,plan,cross)

    def main_scene(self):
        head=header("THE IDEA","At each house: skip it, or take it")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        formula=txt("best[i] = max( best[i-1] ,  best[i-2] + nums[i] )",
                    size=34,color=YELLOW,weight=BOLD,font=MONO)
        formula.move_to([0,1.55,0])
        sub=txt("skip house i            take house i (neighbor skipped)",
                size=26,color=MUTED,font=MONO)
        sub.move_to([0,0.75,0])
        demo=VGroup()
        for i,v in enumerate([2,7,9]):
            h=house(v,ORANGE if i==2 else BLUE); h.move_to([-2.3+2.3*i,-0.85,0]); demo.add(h)
        ban=txt("✕",size=44,color=RED,weight=BOLD); ban.move_to([-1.15,-0.55,0])
        ban2=txt("✕",size=44,color=RED,weight=BOLD); ban2.move_to([1.15,-0.55,0])
        self.play(FadeIn(formula,shift=UP*0.12),FadeIn(sub),run_time=0.8)
        self.play(LaggedStart(*[FadeIn(h,shift=UP*0.15) for h in demo],lag_ratio=0.12,run_time=0.8),
                  FadeIn(ban),FadeIn(ban2))
        self.say("One choice per house: skip it, or take it and skip its neighbor.")
        self.wait(5.2)
        self.play(FadeOut(formula),FadeOut(sub),FadeOut(demo),FadeOut(ban),FadeOut(ban2),run_time=0.5)
        # houses + dp row + decision panel
        houses=VGroup(); idx_labels=VGroup()
        for i,v in enumerate(NUMS):
            h=house(v,BLUE); h.move_to([HX[i],1.35,0]); houses.add(h)
            lab=txt(f"nums[{i}]",size=22,color=MUTED,font=MONO); lab.move_to([HX[i],0.28,0]); idx_labels.add(lab)
        dp_label=txt("best[i] =",size=26,color=YELLOW,weight=BOLD,font=MONO); dp_label.move_to([-5.85,-0.55,0])
        panel_box=panel(11.9,1.35).move_to([0,-1.95,0])
        self.play(LaggedStart(*[FadeIn(h,shift=UP*0.15) for h in houses],lag_ratio=0.08,run_time=0.9),
                  FadeIn(idx_labels),FadeIn(dp_label),FadeIn(panel_box))
        dp_chips=VGroup(); decision=None; ring=None
        captions=[
            "best[0] = 2.  Take the only house.",
            "best[1] = max(skip 2, take 7) = 7.",
            "best[2] = max(skip 7, take 2 + 9) = 11.",
            "best[3] = max(skip 11, take 7 + 3) = 11. Skip the 3.",
            "best[4] = max(skip 11, take 11 + 1) = 12.",
        ]
        marks={0:"04",2:"05",3:"06"}
        for i in range(5):
            if i in marks: self.mark(marks[i])
            skip,take,winner=STEPS[i]
            new_ring=SurroundingRectangle(houses[i],color=ORANGE,buff=0.12,stroke_width=4,corner_radius=0.12)
            if ring is None: self.play(Create(new_ring),run_time=0.45)
            else: self.play(FadeTransform(ring,new_ring),run_time=0.45)
            ring=new_ring
            self.say(captions[i])
            if skip is None:
                dtext=f"house {i} ({NUMS[i]}):  only option is take  →  best = {BEST[i]}"
            else:
                base=BEST[i-2] if i>=2 else 0
                dtext=(f"skip → {skip}      take → {base} + {NUMS[i]} = {take}"
                       f"      winner: {winner}  →  best[{i}] = {BEST[i]}")
            new_dec=txt(dtext,size=29,color=GREEN,weight=BOLD,font=MONO)
            if new_dec.width>11.3: new_dec.scale_to_fit_width(11.3)
            new_dec.move_to([0,-1.95,0])
            c=chip(BEST[i],GREEN if winner.startswith("take") else YELLOW,0.72)
            c.move_to([HX[i],-0.55,0]); dp_chips.add(c)
            arrow=Arrow([HX[i],0.05,0],[HX[i],-0.12,0],color=MUTED,stroke_width=4)
            anims=[FadeIn(c,shift=UP*0.12),FadeIn(arrow)]
            if decision is None: anims.append(FadeIn(new_dec))
            else: anims.append(FadeTransform(decision,new_dec))
            self.play(*anims,run_time=0.7)
            decision=new_dec
            self.wait([3.8,3.8,5.5,3.0,2.6][i])
        # highlight chosen houses
        rings=VGroup(*[SurroundingRectangle(houses[i],color=GREEN,buff=0.12,stroke_width=4.5,corner_radius=0.12)
                       for i in (0,2,4)])
        ans=txt("answer = best[4] = 12   (houses 0, 2, 4)",size=32,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-1.95,0])
        self.play(FadeOut(ring),FadeIn(rings),FadeTransform(decision,ans),run_time=0.7)
        self.say("The table ends at 12 — houses 0, 2, and 4.")
        self.wait(3.0)
        self.clear(head,houses,idx_labels,dp_label,panel_box,dp_chips,rings,ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","One house, two houses, ties")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("one house",[5],"best = 5","just take it",BLUE),
            ("two houses",[5,9],"best = 9","the larger, never both",ORANGE),
            ("ties",[4,4,4],"best = 8","take both ends, skip middle",GREEN),
        ]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=29,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            row=VGroup()
            for k,v in enumerate(vals):
                h=house(v,color); h.scale(0.72)
                h.move_to([x+(k-(len(vals)-1)/2)*1.25,0.15,0]); row.add(h)
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.95,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.65,0])
            g=VGroup(card,t,row,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.8)
        self.say("One house: take it. Two: take the larger. Ties are fine.")
        self.wait(2.6)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Keep only the last two best values")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def rob(nums):",YELLOW,0),
            ("prev2 = prev1 = 0",INK,1),
            ("for x in nums:",BLUE,1),
            ("prev2, prev1 = prev1, max(prev1, prev2 + x)",ORANGE,2),
            ("return prev1",GREEN,1),
        ],height=3.6,size=28)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Keep two numbers: best up to the previous house, and the one before.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.25,run_time=2.0))
        self.wait(5.6)
        box=SurroundingRectangle(lines[3],color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("New best: max of skip (prev1) or take (prev2 + x). Then shift.")
        self.wait(5.0)
        box2=SurroundingRectangle(lines[4],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("After the loop, prev1 is the best total. Return it.")
        self.wait(3.8)
        self.clear(head,card,lines,box2)
