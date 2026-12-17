"""
309. Best Time to Buy and Sell Stock with Cooldown -- LeetCode 75, Batch 7, seq 66.

Render a draft (720p) from the folder containing this file:
    manim -qm 66-lc309_stock_cooldown.py StockCooldownVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 66-lc309_stock_cooldown.py StockCooldownVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc309_narration_script.md onto this render. That voice is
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

PRICES=[2,5,3,1,4]
ROWS=[("start","-","-inf","0","0"),("0","2","-2","-","0"),("1","5","-2","3","0"),
      ("2","3","-2","1","3"),("3","1","2","-1","3"),("4","4","2","6","3")]
COLX=[-4.9,-2.45,0.0,2.45,4.9]

def state_node(name,sub,color):
    circ=Circle(radius=0.92,stroke_color=color,stroke_width=4,fill_color=color,fill_opacity=0.16)
    lab=txt(name,size=31,color=color,weight=BOLD,font=MONO); lab.move_to(circ.get_center())
    s=txt(sub,size=23,color=MUTED); s.move_to([0,-1.28,0])
    return VGroup(circ,lab,s)

class StockCooldownVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("309. Stock with Cooldown — solved.",
            "Hold, sold, rest —\ncooldown built in.",
            [3,3],[GREEN,GREEN],
            "O(n)","one pass over the trading days",
            "O(1)","just three state values are kept",
            "Linear time, constant extra space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP STATE MACHINE","309.",
            "Best Time to Buy and Sell Stock with Cooldown",
            "Trade as often as you like — but selling forces one day of rest.")
        xs=[-4.6,-2.3,0.0,2.3,4.6]
        chips=VGroup(); days=VGroup()
        for i,v in enumerate(PRICES):
            c=chip(v,BLUE,0.95); c.move_to([xs[i],-0.35,0]); chips.add(c)
            d=txt(f"day {i}",size=22,color=MUTED,font=MONO); d.move_to([xs[i],0.45,0]); days.add(d)
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.2) for c in chips],lag_ratio=0.12,run_time=1.0),
                  FadeIn(days))
        self.say("After selling, you must sit out one full day.")
        self.wait(3.8)
        self.mark("02")
        acts=[("buy 2",GREEN),("sell 5",ORANGE),("rest",RED),("buy 1",GREEN),("sell 4",ORANGE)]
        labels=VGroup()
        for i,(a,col) in enumerate(acts):
            t=txt(a,size=26,color=col,weight=BOLD,font=MONO); t.move_to([xs[i],-1.25,0]); labels.add(t)
        plan=txt("profit = (5 - 2) + (4 - 1) = 6",size=34,color=GREEN,weight=BOLD,font=MONO)
        plan.move_to([0,-2.05,0])
        self.play(LaggedStart(*[FadeIn(t,shift=UP*0.12) for t in labels],lag_ratio=0.15,run_time=1.0),
                  FadeIn(plan,shift=UP*0.15))
        self.say("Prices 2, 5, 3, 1, 4. Best plan earns 3 + 3 = 6.")
        self.wait(6.2)
        self.clear(badge,title_row,hook,chips,days,labels,plan)

    def main_scene(self):
        head=header("THE IDEA","Three states describe every day")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        hold=state_node("HOLD","holding a share",ORANGE); hold.move_to([-4.1,0.75,0])
        sold=state_node("SOLD","just sold today",RED); sold.move_to([0,0.75,0])
        rest=state_node("REST","free to buy",GREEN); rest.move_to([4.1,0.75,0])
        self.play(LaggedStart(FadeIn(hold,shift=UP*0.15),FadeIn(sold,shift=UP*0.15),
                              FadeIn(rest,shift=UP*0.15),lag_ratio=0.25,run_time=1.2))
        a1=Arrow([-3.05,1.15,0],[-1.05,1.15,0],color=ORANGE,stroke_width=5,buff=0.05)
        l1=txt("sell",size=24,color=ORANGE,weight=BOLD,font=MONO); l1.move_to([-2.05,1.5,0])
        a2=Arrow([1.05,1.15,0],[3.05,1.15,0],color=RED,stroke_width=5,buff=0.05)
        l2=txt("cooldown",size=24,color=RED,weight=BOLD,font=MONO); l2.move_to([2.05,1.5,0])
        a3=Arrow([3.6,-1.0,0],[-3.6,-1.0,0],color=GREEN,stroke_width=5,buff=0.05)
        l3=txt("buy  (only from REST — never straight after selling)",size=25,color=GREEN,weight=BOLD,font=MONO)
        l3.move_to([0,-1.45,0])
        note=txt("waiting is allowed too: HOLD and REST can carry forward unchanged",
                 size=24,color=MUTED); note.move_to([0,-2.15,0])
        self.play(Create(a1),FadeIn(l1),run_time=0.55)
        self.play(Create(a2),FadeIn(l2),run_time=0.55)
        self.play(Create(a3),FadeIn(l3),FadeIn(note),run_time=0.7)
        self.say("Each day ends in one state: hold, sold, or rest.")
        self.wait(3.6)
        self.mark("04")
        self.play(FadeOut(hold),FadeOut(sold),FadeOut(rest),FadeOut(a1),FadeOut(a2),
                  FadeOut(a3),FadeOut(l1),FadeOut(l2),FadeOut(l3),FadeOut(note),run_time=0.5)
        formulas=VGroup(
            txt("hold' = max( hold ,  rest - price )",size=33,color=ORANGE,weight=BOLD,font=MONO),
            txt("sold' = hold + price",size=33,color=RED,weight=BOLD,font=MONO),
            txt("rest' = max( rest ,  sold )",size=33,color=GREEN,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.42,aligned_edge=LEFT)
        formulas.move_to([-0.4,0.65,0])
        subs=VGroup(
            txt("keep holding, or buy from rest",size=23,color=MUTED),
            txt("sell the share you held yesterday",size=23,color=MUTED),
            txt("keep resting, or finish yesterday's cooldown",size=23,color=MUTED),
        )
        for s,f in zip(subs,formulas):
            s.next_to(f,RIGHT,buff=0.45)
            if s.get_right()[0]>6.6: s.scale_to_fit_width(6.6-f.get_right()[0]-0.45)
        warn=txt("every right-hand side uses yesterday's values",size=27,color=YELLOW,weight=BOLD)
        warn.move_to([0,-1.75,0])
        self.play(LaggedStart(*[FadeIn(f,shift=RIGHT*0.15) for f in formulas],lag_ratio=0.3,run_time=1.3),
                  LaggedStart(*[FadeIn(s) for s in subs],lag_ratio=0.3,run_time=1.3))
        self.play(FadeIn(warn,shift=UP*0.12),run_time=0.5)
        self.say("Buy only from rest. Selling forces tomorrow's rest.")
        self.wait(4.6)
        self.play(FadeOut(formulas),FadeOut(subs),FadeOut(warn),run_time=0.5)
        # state table, one row per day
        heads=["day","price","hold","sold","rest"]
        hcols=[MUTED,MUTED,ORANGE,RED,GREEN]
        hrow=VGroup()
        for x,h,c in zip(COLX,heads,hcols):
            t=txt(h,size=27,color=c,weight=BOLD,font=MONO); t.move_to([x,1.85,0]); hrow.add(t)
        panel_box=panel(12.2,0.95).move_to([0,-2.35,0])
        self.play(FadeIn(hrow),FadeIn(panel_box),run_time=0.6)
        decisions=[
            "start: hold = -inf (no share yet), sold = rest = 0",
            "day 0, price 2: buy from rest  ->  hold = 0 - 2 = -2",
            "day 1, price 5: sell  ->  sold = -2 + 5 = 3",
            "day 2, price 3: cooldown day  ->  rest = max(0, 3) = 3",
            "day 3, price 1: buy from rest  ->  hold = 3 - 1 = 2",
            "day 4, price 4: sell  ->  sold = 2 + 4 = 6  =  answer",
        ]
        captions=[
            "Before day 0, resting with profit zero.",
            "Day 0: buy at 2, so hold is minus 2.",
            "Day 1: sell at 5, banking a profit of 3.",
            "Day 2 is the forced cooldown: rest becomes 3.",
            "Day 3: buy at 1 from that rest; hold is now 2.",
            "Day 4: sell at 4. Sold reaches 6 — the answer.",
        ]
        row_groups=[]; decision=None; ring=None
        for r,row in enumerate(ROWS):
            if r==1: self.mark("05")
            if r==4: self.mark("06")
            y=1.22-r*0.58
            g=VGroup()
            for x,val in zip(COLX,row):
                col=INK if val not in ("-","-inf") else MUTED
                t=txt(val,size=29,color=col,weight=BOLD,font=MONO); t.move_to([x,y,0]); g.add(t)
            row_groups.append(g)
            new_ring=RoundedRectangle(corner_radius=0.12,width=11.6,height=0.52,
                                      stroke_color=YELLOW,stroke_width=3,fill_opacity=0)
            new_ring.move_to([0,y,0])
            new_dec=txt(decisions[r],size=28,color=GREEN,weight=BOLD,font=MONO)
            if new_dec.width>11.6: new_dec.scale_to_fit_width(11.6)
            new_dec.move_to([0,-2.35,0])
            anims=[FadeIn(g,shift=UP*0.1)]
            anims.append(Create(new_ring) if ring is None else FadeTransform(ring,new_ring))
            anims.append(FadeIn(new_dec) if decision is None else FadeTransform(decision,new_dec))
            self.play(*anims,run_time=0.6)
            ring=new_ring; decision=new_dec
            self.say(captions[r])
            self.wait([1.6,2.2,2.2,3.4,2.6,3.2][r])
        self.clear(head,hrow,panel_box,ring,decision,*row_groups)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","When not trading wins")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("falling prices",[5,4,3],"answer = 0","never buy; rest stays 0",BLUE),
            ("one day only",[7],"answer = 0","no later day to sell on",ORANGE),
            ("cooldown trap",[1,2,1,2],"answer = 1","sell at 2, but day 2 rebuy is banned",GREEN),
        ]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO); t.move_to([x,1.15,0])
            row=VGroup()
            for k,v in enumerate(vals):
                c=chip(v,color,0.72); c.move_to([x+(k-(len(vals)-1)/2)*0.92,0.25,0]); row.add(c)
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.75,0])
            n=txt(note,size=22,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.55,0])
            g=VGroup(card,t,row,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.9)
        self.say("Falling prices: never buy. The cooldown really bites.")
        self.wait(4.2)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Update all three states at once")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def maxProfit(prices):",YELLOW,0),
            ("hold, sold, rest = float(\"-inf\"), 0, 0",INK,1),
            ("for price in prices:",BLUE,1),
            ("hold, sold, rest = (max(hold, rest - price),",ORANGE,2),
            ("hold + price,",RED,5),
            ("max(rest, sold))",GREEN,5),
            ("return max(sold, rest)",GREEN,1),
        ],height=4.2,size=26)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Hold starts at minus infinity; sold and rest at zero.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.22,run_time=2.2))
        box=SurroundingRectangle(lines[1],color=YELLOW,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.5)
        self.wait(2.8)
        self.mark("09")
        box2=SurroundingRectangle(VGroup(lines[3],lines[4],lines[5]),color=ORANGE,buff=0.1,
                                  stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("One tuple update: today's sale can't fund today's buy.")
        self.wait(5.4)
        box3=SurroundingRectangle(lines[6],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box2,box3),run_time=0.55)
        self.say("End holding nothing: answer is max of sold and rest.")
        self.wait(3.6)
        self.clear(head,card,lines,box3)
