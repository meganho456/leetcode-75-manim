"""
1143. Longest Common Subsequence -- LeetCode 75, Batch 7 (DP multidimensional), seq 63.

Render a draft (720p) from the folder containing this file:
    manim -qm 63-lc1143_longest_common_subsequence.py LongestCommonSubsequenceVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 63-lc1143_longest_common_subsequence.py LongestCommonSubsequenceVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1143_narration_script.md onto this render. That voice is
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

A="planet"; B="plate"
DP=[[0,0,0,0,0,0],[0,1,1,1,1,1],[0,1,2,2,2,2],[0,1,2,3,3,3],
    [0,1,2,3,3,3],[0,1,2,3,3,4],[0,1,2,3,4,4]]

class LongestCommonSubsequenceVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.table_scene()
        self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("1143. Longest Common Subsequence — solved.",
            "Match diagonally,\nor carry the best.",
            list("plat"),[GREEN]*4,
            "O(m · n)","every cell of the table is filled once",
            "O(n)","only the previous row is kept",
            "m times n time, one stored row of space.")

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   DP MULTIDIMENSIONAL","1143.",
            "Longest Common Subsequence",
            "The longest sequence hidden, in order, inside both strings.")
        row_a=letter_row(A); row_a.move_to([-2.6,-0.35,0])
        row_b=letter_row(B); row_b.move_to([2.9,-0.35,0])
        lab_a=txt('a = "planet"',size=26,color=MUTED,font=MONO); lab_a.move_to([-2.6,0.45,0])
        lab_b=txt('b = "plate"',size=26,color=MUTED,font=MONO); lab_b.move_to([2.9,0.45,0])
        self.play(FadeIn(lab_a),FadeIn(lab_b),
                  LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in row_a],lag_ratio=0.08,run_time=0.8),
                  LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in row_b],lag_ratio=0.08,run_time=0.8))
        self.say("Find the longest sequence hidden, in order, in both strings.")
        self.wait(2.8)
        self.mark("02")
        # highlight p l a t in both rows (a: idx 0,1,2,5 ; b: idx 0,1,2,3)
        rings=VGroup()
        for k in (0,1,2,5): rings.add(SurroundingRectangle(row_a[k],color=GREEN,buff=0.06,stroke_width=4,corner_radius=0.1))
        for k in (0,1,2,3): rings.add(SurroundingRectangle(row_b[k],color=GREEN,buff=0.06,stroke_width=4,corner_radius=0.1))
        dim=VGroup(txt("skip n, e",size=23,color=RED,font=MONO).move_to([-2.6,-1.25,0]),
                   txt("skip final e",size=23,color=RED,font=MONO).move_to([2.9,-1.25,0]))
        ans=txt('"plat"  →  answer 4',size=36,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([0,-2.15,0])
        self.play(FadeIn(rings),FadeIn(dim),run_time=0.7)
        self.play(FadeIn(ans,shift=UP*0.15),run_time=0.6)
        self.say('Keep p, l, a, t from both, in order. Answer: 4.')
        self.wait(3.4)
        self.clear(badge,title_row,hook,row_a,row_b,lab_a,lab_b,rings,dim,ans)

    def idea_scene(self):
        self.mark("03")
        head=header("THE IDEA","Compare prefixes, cell by cell")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        defi=txt("dp[i][j] = LCS of a[:i] and b[:j]",size=36,color=YELLOW,weight=BOLD,font=MONO)
        defi.move_to([0,1.55,0])
        sub=txt("first i letters of a   vs   first j letters of b",size=26,color=MUTED,font=MONO)
        sub.move_to([0,0.85,0])
        f1=txt("letters match:    dp[i][j] = dp[i-1][j-1] + 1",size=30,color=GREEN,weight=BOLD,font=MONO)
        f1.move_to([0,-0.15,0])
        f2=txt("letters differ:   dp[i][j] = max(dp[i-1][j], dp[i][j-1])",size=30,color=BLUE,weight=BOLD,font=MONO)
        if f2.width>12.2: f2.scale_to_fit_width(12.2)
        f2.move_to([0,-0.95,0])
        note=txt("match: extend the diagonal answer   •   differ: skip a letter, keep the best",
                 size=25,color=MUTED)
        note.move_to([0,-1.85,0])
        self.play(FadeIn(defi,shift=UP*0.12),FadeIn(sub),run_time=0.8)
        self.say("dp[i][j]: best answer for the first i and first j letters.")
        self.wait(1.4)
        self.play(FadeIn(f1,shift=RIGHT*0.15),run_time=0.7)
        self.wait(0.8)
        self.play(FadeIn(f2,shift=RIGHT*0.15),FadeIn(note),run_time=0.7)
        self.say("Match: diagonal plus one. Differ: best of above and left.")
        self.wait(2.6)
        self.clear(head,defi,sub,f1,f2,note)

    def table_scene(self):
        head=header("FILL THE TABLE","planet  ×  plate")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        grid=DPGrid(A,B,DP,x0=-5.25,y0=1.45,pitch=0.66)
        self.play(FadeIn(grid.labels),FadeIn(grid.squares),run_time=0.8)
        # right-hand decision panel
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
                                  lag_ratio=0.09,run_time=run_time))
        # segment 04: zero row/col + matching rows p, l, a
        self.mark("04")
        decide("empty prefix matches\nnothing → zeros")
        fill_row(0)
        self.say("Empty prefix: zeros. Then p, l, a match diagonally.")
        for i,ch in ((1,"p"),(2,"l"),(3,"a")):
            ring=grid.ring(i,i,color=GREEN)
            arr=grid.arrow(i-1,i-1,i,i,color=GREEN)
            fill_row(i,run_time=0.75)
            self.play(Create(ring),Create(arr),run_time=0.5)
            decide(f'"{ch}" = "{ch}"  →  diagonal + 1\n= {i}')
            self.wait(0.75)
            self.play(FadeOut(ring),FadeOut(arr),run_time=0.35)
        self.wait(0.8)
        # segment 05: n row carries, e row
        self.mark("05")
        decide('"n" matches nothing\nin "plate"')
        fill_row(4)
        ring=grid.ring(4,4,color=BLUE)
        a1=grid.arrow(3,4,4,4,color=BLUE); a2=grid.arrow(4,3,4,4,color=BLUE)
        self.play(Create(ring),Create(a1),Create(a2),run_time=0.55)
        decide("differ → max(above 3,\nleft 3) = 3, no growth",BLUE)
        self.say("n matches nothing: carry max of above and left. No growth.")
        self.wait(2.0)
        self.play(FadeOut(ring),FadeOut(a1),FadeOut(a2),run_time=0.35)
        fill_row(5)
        ring=grid.ring(5,5,color=GREEN); arr=grid.arrow(4,4,5,5,color=GREEN)
        self.play(Create(ring),Create(arr),run_time=0.5)
        decide('"e" = "e" at the end\n→ diagonal + 1 = 4')
        self.wait(1.2)
        self.play(FadeOut(ring),FadeOut(arr),run_time=0.35)
        # segment 06: t row + backtrack plat
        self.mark("06")
        fill_row(6)
        ring=grid.ring(6,4,color=GREEN); arr=grid.arrow(5,3,6,4,color=GREEN)
        self.play(Create(ring),Create(arr),run_time=0.5)
        decide('"t" = "t"  →  3 + 1 = 4\nbottom-right = answer')
        self.say("Final t matches: four. Trace back to spell the subsequence.")
        self.wait(1.8)
        self.play(FadeOut(ring),FadeOut(arr),run_time=0.35)
        path=[(6,4),(3,3),(2,2),(1,1)]
        letters="plat"
        rings=VGroup(); chips=VGroup()
        for k,(i,j) in enumerate(path):
            rings.add(grid.ring(i,j,color=GREEN,width=4.5))
        for k,ch in enumerate(letters):
            c=chip(ch,GREEN,0.62); c.move_to([1.55+k*0.78,-1.55,0]); chips.add(c)
        back_lab=txt("backtrack:",size=25,color=MUTED,font=MONO); back_lab.move_to([0.35,-1.55,0])
        ans=txt("answer = dp[6][5] = 4",size=30,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([3.05,-2.45,0])
        self.play(LaggedStart(*[Create(r) for r in rings],lag_ratio=0.18,run_time=1.0),
                  FadeIn(back_lab),
                  LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in chips],lag_ratio=0.18,run_time=1.0))
        self.play(FadeIn(ans,shift=UP*0.12),run_time=0.55)
        self.wait(2.6)
        self.clear(head,grid.labels,grid.squares,
                   VGroup(*grid.vals.values()),panel_box,decision,rings,chips,back_lab,ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Nothing shared, or everything shared")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("no common letters","abc","def","answer 0","every cell carries 0",RED),
            ("identical strings","plate","plate","answer 5","diagonal match every time",GREEN),
            ("one string inside","plat","planet","answer 4","the whole shorter string",BLUE),
        ]
        groups=[]
        for k,(title,a,b,result,note,color) in enumerate(cols):
            x=-4.15+4.15*k
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=27,color=color,weight=BOLD,font=MONO)
            if t.width>3.55: t.scale_to_fit_width(3.55)
            t.move_to([x,1.15,0])
            ra=letter_row(a,size=0.5); ra.move_to([x,0.35,0])
            rb=letter_row(b,size=0.5); rb.move_to([x,-0.45,0])
            r=txt(result,size=27,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-1.25,0])
            n=txt(note,size=22,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.85,0])
            g=VGroup(card,t,ra,rb,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.7)
            self.wait(0.9)
        self.say("No shared letters: zero. Identical: the whole string matches.")
        self.wait(2.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Keep only the previous row")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def longest_common_subsequence(a, b):",YELLOW,0),
            ("prev = [0] * (len(b) + 1)",INK,1),
            ("for ca in a:",BLUE,1),
            ("cur = [0]",INK,2),
            ("for j, cb in enumerate(b, 1):",BLUE,2),
            ("if ca == cb:",INK,3),
            ("cur.append(prev[j-1] + 1)",GREEN,4),
            ("else:",INK,3),
            ("cur.append(max(prev[j], cur[j-1]))",ORANGE,4),
            ("prev = cur",INK,2),
            ("return prev[-1]",GREEN,1),
        ],height=4.35,size=24)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Keep the previous row only, starting as all zeros.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.16,run_time=2.2))
        self.wait(3.6)
        box=SurroundingRectangle(VGroup(lines[6],lines[8]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55)
        self.mark("09")
        self.say("Match: diagonal plus one. Else: larger of above and left.")
        self.wait(3.6)
        box2=SurroundingRectangle(lines[10],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("After the last row, its final entry is the answer.")
        self.wait(2.4)
        self.clear(head,card,lines,box2)
