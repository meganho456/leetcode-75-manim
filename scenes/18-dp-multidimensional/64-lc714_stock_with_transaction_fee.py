"""
714. Best Time to Buy and Sell Stock with Transaction Fee -- LeetCode 75, Batch 7 (DP multidimensional), seq 64.

Render a draft (720p) from the folder containing this file:
    manim -qm 64-lc714_stock_with_transaction_fee.py StockFeeVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 64-lc714_stock_with_transaction_fee.py StockFeeVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc714_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it. Problem paraphrased in our own
words; examples and code are our own.
"""
import os
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn, FadeOut,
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


def letter_row(word,colors=None,size=0.72):
    row=VGroup()
    for k,ch in enumerate(word):
        c=colors[k] if colors else BLUE
        row.add(chip(ch,c,size))
    row.arrange(RIGHT,buff=0.12)
    return row

class DPGrid:
    """A dp table: labels on top/left, values fade in cell by cell."""
    def __init__(self,row_word,col_word,values,x0,y0,pitch=0.66):
        self.values=values; self.x0=x0; self.y0=y0; self.pitch=pitch
        self.nrows=len(values); self.ncols=len(values[0])
        self.cells={}; self.vals={}; self.squares=VGroup(); self.labels=VGroup()
        for j,ch in enumerate("-"+col_word):
            lab=txt(ch,size=26,color=YELLOW if j else MUTED,weight=BOLD,font=MONO)
            lab.move_to([self.cx(j),y0+pitch*0.85,0]); self.labels.add(lab)
        for i,ch in enumerate("-"+row_word):
            lab=txt(ch,size=26,color=ORANGE if i else MUTED,weight=BOLD,font=MONO)
            lab.move_to([x0-pitch*0.85,self.cy(i),0]); self.labels.add(lab)
        for i in range(self.nrows):
            for j in range(self.ncols):
                sq=RoundedRectangle(corner_radius=0.07,width=pitch-0.08,height=pitch-0.08,
                    stroke_color=PANEL_EDGE,stroke_width=2,fill_color=PANEL,fill_opacity=0.92)
                sq.move_to([self.cx(j),self.cy(i),0])
                v=txt(str(values[i][j]),size=26,weight=BOLD,font=MONO)
                v.move_to(sq.get_center())
                self.cells[(i,j)]=sq; self.vals[(i,j)]=v; self.squares.add(sq)
    def cx(self,j): return self.x0+j*self.pitch
    def cy(self,i): return self.y0-i*self.pitch
    def center(self,i,j): return [self.cx(j),self.cy(i),0]
    def ring(self,i,j,color=ORANGE,width=4):
        r=RoundedRectangle(corner_radius=0.09,width=self.pitch-0.02,height=self.pitch-0.02,
            stroke_color=color,stroke_width=width,fill_opacity=0)
        r.move_to(self.center(i,j)); return r
    def arrow(self,i1,j1,i2,j2,color=YELLOW):
        return Arrow(self.center(i1,j1),self.center(i2,j2),color=color,
                     stroke_width=5,buff=self.pitch*0.42,max_tip_length_to_length_ratio=0.35)

PRICES=[2,5,3,9,5,11]; FEE=2
# (cash, hold) after each day
STATES=[(0,-2),(1,-2),(1,-2),(5,-2),(5,0),(9,0)]
PX=[-5.6,-4.35,-3.1,-1.85,-0.6,0.65]

def py_of(p): return -0.15+p*0.19

class StockFeeVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.walk_scene()
        self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("714. Stock with Transaction Fee — solved.",
            "Two states remember\neverything: cash or hold.",
            [9],[GREEN],
            "O(n)","one left-to-right pass over the prices",
            "O(1)","just the cash and hold values",
            "Linear time, constant extra space.")

    def chart(self,highlight=(),show_fee=True):
        g=VGroup()
        axis_x=Line([-6.05,-0.15,0],[1.15,-0.15,0],color=PANEL_EDGE,stroke_width=3)
        axis_y=Line([-6.05,-0.15,0],[-6.05,2.25,0],color=PANEL_EDGE,stroke_width=3)
        g.add(axis_x,axis_y)
        pts=[[PX[i],py_of(PRICES[i]),0] for i in range(6)]
        for i in range(5):
            g.add(Line(pts[i],pts[i+1],color=BLUE,stroke_width=4))
        for i,p in enumerate(PRICES):
            c=GREEN if i in highlight else BLUE
            g.add(Dot(pts[i],radius=0.11,color=c))
            lab=txt(str(p),size=27,color=c,weight=BOLD,font=MONO)
            lab.move_to([PX[i],py_of(p)+0.38,0]); g.add(lab)
            d=txt(f"day {i}",size=20,color=MUTED,font=MONO)
            d.move_to([PX[i],-0.52,0]); g.add(d)
        if show_fee:
            fee=txt("fee = 2 per sale",size=25,color=YELLOW,weight=BOLD,font=MONO)
            fee.move_to([-2.45,2.32,0]); g.add(fee)
        return g

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP MULTIDIMENSIONAL","714.",
            "Stock with Transaction Fee",
            "Trade as often as you like — every sale pays a fee.")
        chart=self.chart(highlight=(0,3,4,5),show_fee=False)
        chart.shift(DOWN*1.15+RIGHT*2.45)
        self.play(FadeIn(chart,shift=UP*0.15),run_time=0.9)
        self.say("Trade as often as you like, but every sale pays a fee.")
        self.wait(3.8)
        self.mark("02")
        t1=txt("buy 2 → sell 9:  9 − 2 − fee 2 = 5",size=29,color=GREEN,weight=BOLD,font=MONO)
        t1.move_to([0,-2.05,0])
        t2=txt("buy 5 → sell 11:  11 − 5 − fee 2 = 4     total 9",size=29,color=GREEN,weight=BOLD,font=MONO)
        t2.move_to([0,-2.62,0])
        self.play(FadeIn(t1,shift=UP*0.12),run_time=0.6)
        self.wait(1.4)
        self.play(FadeIn(t2,shift=UP*0.12),run_time=0.6)
        self.say("Prices 2, 5, 3, 9, 5, 11. Two trades, profit nine.")
        self.wait(5.6)
        self.clear(badge,title_row,hook,chart,t1,t2)

    def idea_scene(self):
        self.mark("03")
        head=header("THE IDEA","Two states: cash, or holding a share")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cash_box=panel(4.6,1.9).move_to([-3.1,0.75,0])
        hold_box=panel(4.6,1.9).move_to([3.1,0.75,0])
        cash_t=VGroup(txt("CASH",size=34,color=GREEN,weight=BOLD,font=MONO),
                      txt("best profit,\nholding nothing",size=24,color=MUTED)).arrange(DOWN,buff=0.14)
        cash_t.move_to(cash_box.get_center())
        hold_t=VGroup(txt("HOLD",size=34,color=ORANGE,weight=BOLD,font=MONO),
                      txt("best profit,\nholding one share",size=24,color=MUTED)).arrange(DOWN,buff=0.14)
        hold_t.move_to(hold_box.get_center())
        buy=Arrow([-0.75,1.15,0],[0.75,1.15,0],color=ORANGE,stroke_width=5,buff=0.08)
        buy_lab=txt("buy:  cash − price",size=24,color=ORANGE,weight=BOLD,font=MONO)
        buy_lab.move_to([0,1.52,0])
        sell=Arrow([0.75,0.35,0],[-0.75,0.35,0],color=GREEN,stroke_width=5,buff=0.08)
        sell_lab=txt("sell:  hold + price − fee",size=24,color=GREEN,weight=BOLD,font=MONO)
        sell_lab.move_to([0,-0.02,0])
        rest=txt("or rest: keep your state unchanged",size=26,color=MUTED,font=MONO)
        rest.move_to([0,-0.85,0])
        f1=txt("cash = max(cash, hold + price − fee)",size=29,color=GREEN,weight=BOLD,font=MONO)
        f1.move_to([0,-1.62,0])
        f2=txt("hold = max(hold, cash − price)     (yesterday's values)",size=29,color=ORANGE,weight=BOLD,font=MONO)
        if f2.width>12.2: f2.scale_to_fit_width(12.2)
        f2.move_to([0,-2.28,0])
        self.play(FadeIn(cash_box),FadeIn(cash_t),FadeIn(hold_box),FadeIn(hold_t),run_time=0.8)
        self.say("Two states: cash, holding nothing; hold, holding one share.")
        self.wait(4.4)
        self.mark("04")
        self.play(Create(buy),FadeIn(buy_lab),run_time=0.6); self.wait(0.7)
        self.play(Create(sell),FadeIn(sell_lab),FadeIn(rest),run_time=0.6)
        self.say("Sell: price minus fee. Buy: minus price. Or rest.")
        self.wait(1.4)
        self.play(FadeIn(f1,shift=UP*0.1),run_time=0.6); self.wait(0.7)
        self.play(FadeIn(f2,shift=UP*0.1),run_time=0.6); self.wait(1.8)
        self.clear(head,cash_box,cash_t,hold_box,hold_t,buy,buy_lab,sell,sell_lab,rest,f1,f2)

    def walk_scene(self):
        head=header("WALK THE DAYS","Update cash and hold at each price")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        chart=self.chart(); chart.shift(DOWN*0.25)
        self.play(FadeIn(chart),run_time=0.7)
        # state boxes right
        cash_box=panel(3.5,1.55).move_to([3.85,1.45,0])
        hold_box=panel(3.5,1.55).move_to([3.85,-0.35,0])
        cash_lab=txt("CASH",size=25,color=GREEN,weight=BOLD,font=MONO); cash_lab.move_to([2.75,1.45,0])
        hold_lab=txt("HOLD",size=25,color=ORANGE,weight=BOLD,font=MONO); hold_lab.move_to([2.75,-0.35,0])
        self.play(FadeIn(cash_box),FadeIn(hold_box),FadeIn(cash_lab),FadeIn(hold_lab),run_time=0.6)
        cash_val=None; hold_val=None
        def set_vals(c,h):
            nonlocal cash_val,hold_val
            nc=txt(str(c),size=44,color=GREEN,weight=BOLD,font=MONO); nc.move_to([4.55,1.45,0])
            nh=txt(str(h),size=44,color=ORANGE,weight=BOLD,font=MONO); nh.move_to([4.55,-0.35,0])
            anims=[]
            anims.append(FadeIn(nc,scale=0.7) if cash_val is None else FadeTransform(cash_val,nc))
            anims.append(FadeIn(nh,scale=0.7) if hold_val is None else FadeTransform(hold_val,nh))
            self.play(*anims,run_time=0.55)
            cash_val,hold_val=nc,nh
        # bottom table strip
        rows_y=[-1.35,-1.82,-2.29]
        row_labs=VGroup()
        for y,s,c in zip(rows_y,["price","cash","hold"],[BLUE,GREEN,ORANGE]):
            lab=txt(s,size=23,color=c,weight=BOLD,font=MONO); lab.move_to([-5.85,y,0]); row_labs.add(lab)
        self.play(FadeIn(row_labs),run_time=0.45)
        decision=None
        def decide(text,color=GREEN):
            nonlocal decision
            t=txt(text,size=27,color=color,weight=BOLD,font=MONO)
            if t.width>12.0: t.scale_to_fit_width(12.0)
            t.move_to([0,-2.78,0])
            # decision sits just above caption bar; caption replaces it visually below
            if decision is None: self.play(FadeIn(t),run_time=0.4)
            else: self.play(FadeTransform(decision,t),run_time=0.4)
            decision=t
        notes=[
            ("day 0, price 2: buy → hold = 0 − 2 = −2",ORANGE),
            ("day 1, price 5: sell nets 1, but holding on wins",GREEN),
            ("day 2, price 3: nothing improves, both states rest",BLUE),
            ("day 3, price 9: sell → cash = −2 + 9 − 2 = 5",GREEN),
            ("day 4, price 5: rebuy → hold = 5 − 5 = 0",ORANGE),
            ("day 5, price 11: sell → cash = 0 + 11 − 2 = 9",GREEN),
        ]
        captions=[
            "Buy at 2: hold = −2, cash stays 0.",
            "At 5, selling nets 1 — but holding on is better.",
            "At 3, nothing improves. Both states rest.",
            "Sell at 9: cash jumps to 5.",
            "Rebuy at 5: hold rises to 0.",
            "Sell at 11, minus fee: cash = 9. Answer!",
        ]
        table_cells=VGroup(); dot=None
        marks={0:"05",3:"06"}
        for i in range(6):
            if i in marks: self.mark(marks[i])
            nd=Dot([PX[i],py_of(PRICES[i])-0.25,0],radius=0.2,color=YELLOW)
            nd.set_stroke(color=YELLOW,width=3); nd.set_fill(opacity=0.25)
            if dot is None: self.play(FadeIn(nd,scale=0.6),run_time=0.4)
            else: self.play(FadeTransform(dot,nd),run_time=0.4)
            dot=nd
            decide(notes[i][0],notes[i][1])
            self.say(captions[i])
            set_vals(*STATES[i])
            cells=VGroup()
            for y,v,c in zip(rows_y,[PRICES[i],STATES[i][0],STATES[i][1]],[BLUE,GREEN,ORANGE]):
                cell=chip(v,c,0.52); cell.move_to([-4.55+i*1.55,y,0]); cells.add(cell)
            table_cells.add(cells)
            self.play(LaggedStart(*[FadeIn(c,shift=UP*0.1) for c in cells],lag_ratio=0.12,run_time=0.6))
            self.wait([0.9,0.9,0.9,0.9,0.8,1.2][i])
        ans=txt("answer = final cash = 9",size=30,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.78,0])
        self.play(FadeTransform(decision,ans),run_time=0.55); decision=ans
        self.wait(1.2)
        self.clear(head,chart,cash_box,hold_box,cash_lab,hold_lab,cash_val,hold_val,
                   row_labs,decision,table_cells,dot)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Never forced to trade")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("prices only fall","[5, 4, 3, 2]","answer 0","cash never leaves zero",RED),
            ("fee eats the gain","[1, 3], fee 5","answer 0","3 − 1 − 5 < 0: skip it",ORANGE),
            ("one single day","[7], fee 2","answer 0","no later day to sell",BLUE),
        ]
        groups=[]
        for k,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*k
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO)
            if t.width>3.55: t.scale_to_fit_width(3.55)
            t.move_to([x,1.15,0])
            v=txt(vals,size=30,color=INK,weight=BOLD,font=MONO)
            if v.width>3.5: v.scale_to_fit_width(3.5)
            v.move_to([x,0.25,0])
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.75,0])
            n=txt(note,size=22,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.55,0])
            g=VGroup(card,t,v,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.9)
        self.say("Falling prices, or a huge fee: never trade, answer zero.")
        self.wait(3.0)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Two variables, one pass")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def max_profit(prices, fee):",YELLOW,0),
            ("cash = 0",GREEN,1),
            ("hold = float(\"-inf\")",ORANGE,1),
            ("for p in prices:",BLUE,1),
            ("cash, hold = (max(cash, hold + p - fee),",INK,2),
            ("              max(hold, cash - p))",INK,2),
            ("return cash",GREEN,1),
        ],height=3.9,size=27)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Cash starts at zero; hold at minus infinity: nothing bought.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.22,run_time=2.0))
        self.wait(4.6)
        box=SurroundingRectangle(VGroup(lines[4],lines[5]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("Update both together, always from yesterday's values.")
        self.wait(4.2)
        box2=SurroundingRectangle(lines[6],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("The best final state is cash: not holding anything.")
        self.wait(2.8)
        self.clear(head,card,lines,box2)
