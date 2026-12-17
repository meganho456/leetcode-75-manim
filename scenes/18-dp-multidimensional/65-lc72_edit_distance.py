"""
72. Edit Distance -- LeetCode 75, Batch 7 (DP multidimensional), seq 65.

Render a draft (720p) from the folder containing this file:
    manim -qm 65-lc72_edit_distance.py EditDistanceVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 65-lc72_edit_distance.py EditDistanceVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc72_narration_script.md onto this render. That voice is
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

A="flour"; B="flower"
DP=[[0,1,2,3,4,5,6],[1,0,1,2,3,4,5],[2,1,0,1,2,3,4],
    [3,2,1,0,1,2,3],[4,3,2,1,1,2,3],[5,4,3,2,2,2,2]]

class EditDistanceVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.table_scene()
        self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("72. Edit Distance — solved.",
            "Three neighbors,\nthree possible edits.",
            [2],[GREEN],
            "O(m · n)","every cell of the table is filled once",
            "O(n)","only the previous row is kept",
            "m times n time, one stored row of space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP MULTIDIMENSIONAL","72.",
            "Edit Distance",
            "Insert, delete, or replace — fewest edits to turn one word into another.")
        row_a=letter_row(A); row_a.move_to([-2.7,-0.3,0])
        arrow=Arrow([-0.55,-0.3,0],[0.55,-0.3,0],color=YELLOW,stroke_width=6,buff=0.05)
        row_b=letter_row(B); row_b.move_to([3.15,-0.3,0])
        lab_a=txt('word1 = "flour"',size=26,color=MUTED,font=MONO); lab_a.move_to([-2.7,0.5,0])
        lab_b=txt('word2 = "flower"',size=26,color=MUTED,font=MONO); lab_b.move_to([3.15,0.5,0])
        self.play(FadeIn(lab_a),FadeIn(lab_b),
                  LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in row_a],lag_ratio=0.08,run_time=0.8),
                  Create(arrow),
                  LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in row_b],lag_ratio=0.08,run_time=0.8))
        self.say("Insert, delete, replace: fewest edits between two words.")
        self.wait(5.0)
        self.mark("02")
        rings=VGroup(SurroundingRectangle(row_a[3],color=ORANGE,buff=0.06,stroke_width=4,corner_radius=0.1),
                     SurroundingRectangle(row_b[3],color=ORANGE,buff=0.06,stroke_width=4,corner_radius=0.1),
                     SurroundingRectangle(row_b[4],color=GREEN,buff=0.06,stroke_width=4,corner_radius=0.1))
        ops=txt("replace u → w,   insert e   →   answer 2",size=34,color=GREEN,weight=BOLD,font=MONO)
        ops.move_to([0,-1.75,0])
        note=txt("f, l, o, r already match — only the middle changes",size=25,color=MUTED)
        note.move_to([0,-2.45,0])
        self.play(FadeIn(rings),run_time=0.6)
        self.play(FadeIn(ops,shift=UP*0.12),FadeIn(note),run_time=0.6)
        self.say("Flour to flower: replace u with w, insert e. Two edits.")
        self.wait(6.0)
        self.clear(badge,title_row,hook,row_a,row_b,lab_a,lab_b,arrow,rings,ops,note)

    def idea_scene(self):
        self.mark("03")
        head=header("THE IDEA","Cheapest edit for every pair of prefixes")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        defi=txt("dp[i][j] = edits from a[:i] to b[:j]",size=36,color=YELLOW,weight=BOLD,font=MONO)
        defi.move_to([0,1.55,0])
        sub=txt("first i letters of flour   →   first j letters of flower",size=26,color=MUTED,font=MONO)
        sub.move_to([0,0.85,0])
        f1=txt("letters match:    dp[i][j] = dp[i-1][j-1]        (free)",size=29,color=GREEN,weight=BOLD,font=MONO)
        if f1.width>12.2: f1.scale_to_fit_width(12.2)
        f1.move_to([0,-0.1,0])
        f2=txt("letters differ:   dp[i][j] = 1 + min( above, left, diagonal )",size=29,color=ORANGE,weight=BOLD,font=MONO)
        if f2.width>12.2: f2.scale_to_fit_width(12.2)
        f2.move_to([0,-0.9,0])
        note=txt("above = delete   •   left = insert   •   diagonal = replace",size=27,color=BLUE,weight=BOLD,font=MONO)
        note.move_to([0,-1.8,0])
        self.play(FadeIn(defi,shift=UP*0.12),FadeIn(sub),run_time=0.8)
        self.say("dp[i][j]: cheapest edits between the two prefixes.")
        self.wait(1.6)
        self.play(FadeIn(f1,shift=RIGHT*0.15),run_time=0.7); self.wait(0.8)
        self.play(FadeIn(f2,shift=RIGHT*0.15),FadeIn(note),run_time=0.7)
        self.say("Match: free. Differ: one plus the cheapest neighbor.")
        self.wait(2.8)
        self.clear(head,defi,sub,f1,f2,note)

    def table_scene(self):
        head=header("FILL THE TABLE","flour  →  flower")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        grid=DPGrid(A,B,DP,x0=-5.55,y0=1.35,pitch=0.64)
        self.play(FadeIn(grid.labels),FadeIn(grid.squares),run_time=0.8)
        panel_box=panel(6.3,2.5).move_to([3.05,0.85,0])
        self.play(FadeIn(panel_box),run_time=0.5)
        decision=None
        def decide(text,color=GREEN):
            nonlocal decision
            t=txt(text,size=28,color=color,weight=BOLD,font=MONO)
            if t.width>5.9: t.scale_to_fit_width(5.9)
            t.move_to([3.05,0.85,0])
            if decision is None: self.play(FadeIn(t),run_time=0.45)
            else: self.play(FadeTransform(decision,t),run_time=0.45)
            decision=t
        def fill_row(i,run_time=0.85):
            vals=VGroup(*[grid.vals[(i,j)] for j in range(grid.ncols)])
            self.play(LaggedStart(*[FadeIn(v,scale=0.6) for v in vals],
                                  lag_ratio=0.08,run_time=run_time))
        def fill_col0():
            vals=VGroup(*[grid.vals[(i,0)] for i in range(1,grid.nrows)])
            self.play(LaggedStart(*[FadeIn(v,scale=0.6) for v in vals],
                                  lag_ratio=0.1,run_time=0.7))
        # segment 04: base row/col count up
        self.mark("04")
        decide("empty → prefix:\ninsert every letter",BLUE)
        fill_row(0)
        self.say("Building from empty: insert each letter. The row counts up.")
        self.wait(2.2)
        decide("prefix → empty:\ndelete every letter",BLUE)
        fill_col0()
        self.wait(3.0)
        # segment 05: f, l, o match for free
        self.mark("05")
        for i,ch in ((1,"f"),(2,"l"),(3,"o")):
            fill_row(i,run_time=0.8)
            ring=grid.ring(i,i,color=GREEN)
            arr=grid.arrow(i-1,i-1,i,i,color=GREEN)
            self.play(Create(ring),Create(arr),run_time=0.5)
            decide(f'"{ch}" = "{ch}"  →  copy diagonal\ncost stays 0')
            if i==1: self.say("f, l, o already match: diagonal copies, cost zero.")
            self.wait(0.9)
            self.play(FadeOut(ring),FadeOut(arr),run_time=0.35)
        self.wait(0.7)
        # segment 06: u vs w, then finish
        self.mark("06")
        fill_row(4)
        ring=grid.ring(4,4,color=ORANGE)
        a1=grid.arrow(3,4,4,4,color=RED)
        a2=grid.arrow(4,3,4,4,color=BLUE)
        a3=grid.arrow(3,3,4,4,color=GREEN)
        self.play(Create(ring),Create(a1),Create(a2),Create(a3),run_time=0.65)
        decide('"u" vs "w": 1 + min(\ndel 1, ins 1, repl 0) = 1',ORANGE)
        self.say("u versus w: replace is cheapest. One plus zero.")
        self.wait(2.4)
        self.play(FadeOut(ring),FadeOut(a1),FadeOut(a2),FadeOut(a3),run_time=0.35)
        fill_row(5)
        ring=grid.ring(5,6,color=GREEN,width=4.5)
        self.play(Create(ring),run_time=0.5)
        decide("insert e, then r matches\nbottom-right = 2")
        ans=txt("answer = dp[5][6] = 2",size=30,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([3.05,-1.55,0])
        ops=txt("replace u→w  +  insert e",size=26,color=MUTED,font=MONO)
        ops.move_to([3.05,-2.25,0])
        self.play(FadeIn(ans,shift=UP*0.12),FadeIn(ops),run_time=0.6)
        self.wait(2.6)
        self.clear(head,grid.labels,grid.squares,
                   VGroup(*grid.vals.values()),panel_box,decision,ring,ans,ops)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Free, all inserts, or all replaces")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("identical words",'"cat" → "cat"',"answer 0","diagonal copies all the way",GREEN),
            ("empty word",'" " → "abc"',"answer 3","insert all three letters",BLUE),
            ("nothing matches",'"abc" → "xyz"',"answer 3","replace letter by letter",ORANGE),
        ]
        groups=[]
        for k,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*k
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD,font=MONO)
            if t.width>3.55: t.scale_to_fit_width(3.55)
            t.move_to([x,1.15,0])
            v=txt(vals,size=29,color=INK,weight=BOLD,font=MONO)
            if v.width>3.5: v.scale_to_fit_width(3.5)
            v.move_to([x,0.25,0])
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.75,0])
            n=txt(note,size=22,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.55,0])
            g=VGroup(card,t,v,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.9)
        self.say("Identical: zero. Empty: all insertions. No matches: replace.")
        self.wait(3.0)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Keep only the previous row")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def min_distance(a, b):",YELLOW,0),
            ("prev = list(range(len(b) + 1))",INK,1),
            ("for i, ca in enumerate(a, 1):",BLUE,1),
            ("cur = [i]",INK,2),
            ("for j, cb in enumerate(b, 1):",BLUE,2),
            ("if ca == cb:",INK,3),
            ("cur.append(prev[j-1])",GREEN,4),
            ("else:",INK,3),
            ("cur.append(1 + min(prev[j],",ORANGE,4),
            ("                   cur[j-1], prev[j-1]))",ORANGE,4),
            ("prev = cur",INK,2),
            ("return prev[-1]",GREEN,1),
        ],height=4.5,size=24)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Previous row starts counting up: building from empty.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.15,run_time=2.2))
        self.wait(3.8)
        box=SurroundingRectangle(VGroup(lines[6],lines[8],lines[9]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("Match copies diagonal; else one plus the minimum neighbor.")
        self.wait(4.2)
        box2=SurroundingRectangle(lines[11],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("The last row's final entry is the edit distance.")
        self.wait(2.8)
        self.clear(head,card,lines,box2)
