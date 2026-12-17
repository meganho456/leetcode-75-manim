"""
208. Implement Trie (Prefix Tree) -- LeetCode 75, Batch 7, seq 70.

Render a draft (720p) from the folder containing this file:
    manim -qm 70-lc208_implement_trie.py TrieVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 70-lc208_implement_trie.py TrieVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc208_narration_script.md onto this render. That voice is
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

POS={"root":(0,1.75),"c":(0,0.75),"a":(0,-0.3),"t":(-1.7,-1.45),"r":(1.7,-1.45),"e":(1.7,-2.5)}
EDGES=[("root","c"),("c","a"),("a","t"),("a","r"),("r","e")]
ENDS={"t","r","e"}
def trie_group(include,highlight=(),cx=0.0,scale=1.0,dy=0.0):
    g=VGroup()
    for u,v in EDGES:
        if u in include and v in include:
            col=ORANGE if (u in highlight and v in highlight) else PANEL_EDGE
            w=7 if col==ORANGE else 4
            g.add(Line([POS[u][0]+cx,POS[u][1],0],[POS[v][0]+cx,POS[v][1],0],color=col,stroke_width=w))
    for name in include:
        if name=="root":
            n=node_circle("•",MUTED,0.34)
            lab=txt("root",size=22,color=MUTED,font=MONO); lab.move_to([POS[name][0]+cx+0.85,POS[name][1],0])
            g.add(lab)
        else:
            col=ORANGE if name in highlight else BLUE
            n=node_circle(name,col,0.36,end=name in ENDS)
        n.move_to([POS[name][0]+cx,POS[name][1],0]); g.add(n)
    if scale!=1.0: g.scale(scale,about_point=[cx,0,0])
    if dy: g.shift(UP*dy)
    return g
ALL={"root","c","a","t","r","e"}

class TrieVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.query_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("208. Implement Trie — solved.",
            "Shared prefixes,\nend markers decide.",
            ["c","a","t"],[BLUE,BLUE,GREEN],
            "O(L)","per operation, L = word length",
            "O(total chars)","one node per stored character",
            "Linear in word length; space for the nodes.")
    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   TRIE","208.","Implement Trie (Prefix Tree)",
            "Insert words, search whole words, test prefixes.")
        trie=trie_group(ALL,cx=-3.4,scale=0.82,dy=-0.55)
        words=VGroup(*[word_chip(w,BLUE,2.0) for w in ("cat","car","care")]).arrange(DOWN,buff=0.3)
        words.move_to([3.2,-0.5,0])
        self.play(FadeIn(trie,shift=UP*0.2),FadeIn(words,shift=LEFT*0.2),run_time=0.9)
        self.say("A prefix tree for insert, search, and starts-with.")
        self.wait(3.6)
        self.mark("02")
        ops=VGroup(
            txt('search("cat")  →  true',size=27,color=GREEN,weight=BOLD,font=MONO),
            txt('search("ca")   →  false',size=27,color=RED,weight=BOLD,font=MONO),
            txt('startsWith("ca") → true',size=27,color=GREEN,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.35,aligned_edge=LEFT)
        ops.move_to([3.2,-0.5,0])
        self.play(FadeOut(words),FadeIn(ops,shift=LEFT*0.2),run_time=0.7)
        self.say("Insert cat, car, care. Then: is ca a word? A prefix?")
        self.wait(5.6)
        self.clear(badge,title_row,hook,trie,ops)
    def main_scene(self):
        head=header("THE IDEA","Words share their common beginnings")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        trie=trie_group(ALL,highlight=("c","a"),cx=-3.2)
        note=VGroup(
            txt('"cat", "car", "care"',size=30,weight=BOLD,font=MONO),
            txt("all share the path  c → a",size=28,color=ORANGE,weight=BOLD,font=MONO),
            txt("then branch: t, or r → e",size=28,color=MUTED,font=MONO),
            txt("green ring = end of a word",size=28,color=GREEN,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.4,aligned_edge=LEFT)
        note.move_to([3.1,-0.4,0])
        self.play(FadeIn(trie),FadeIn(note,shift=LEFT*0.2),run_time=0.9)
        self.say("Shared beginnings are stored once; branches split later.")
        self.wait(6.0)
        self.play(FadeOut(trie),FadeOut(note),run_time=0.5)
        # mark 04 insert cat stepwise
        self.mark("04")
        label=txt('insert("cat")',size=34,color=YELLOW,weight=BOLD,font=MONO); label.move_to([3.4,1.3,0])
        self.play(FadeIn(label),run_time=0.5)
        stages=[{"root"},{"root","c"},{"root","c","a"},{"root","c","a","t"}]
        cur=None
        for s in stages:
            new=trie_group(s,cx=-2.6)
            if cur is None: self.play(FadeIn(new),run_time=0.6)
            else: self.play(FadeOut(cur),FadeIn(new),run_time=0.6)
            cur=new; self.wait(0.9)
        note=txt("mark t as a word end",size=28,color=GREEN,weight=BOLD); note.move_to([3.4,0.2,0])
        self.play(FadeIn(note),run_time=0.5)
        self.say("Inserting cat grows c, a, t — and marks the end.")
        self.wait(3.4)
        self.play(FadeOut(label),FadeOut(note),run_time=0.4)
        # mark 05 insert car, care
        self.mark("05")
        label=txt('insert("car"), insert("care")',size=31,color=YELLOW,weight=BOLD,font=MONO)
        label.move_to([3.3,1.3,0]); self.play(FadeIn(label),run_time=0.5)
        for s in ({"root","c","a","t","r"},ALL):
            new=trie_group(s,cx=-2.6)
            self.play(FadeOut(cur),FadeIn(new),run_time=0.7); cur=new; self.wait(1.1)
        note=VGroup(
            txt("c → a is reused,",size=28,color=ORANGE,weight=BOLD),
            txt("only new letters grow nodes",size=28,color=MUTED),
            txt("r and e get end rings",size=28,color=GREEN,weight=BOLD),
        ).arrange(DOWN,buff=0.35); note.move_to([3.3,-0.3,0])
        self.play(FadeIn(note),run_time=0.6)
        self.say("Car reuses c-a, branches to r. Care extends to e.")
        self.wait(4.6)
        self.clear(head,cur,label,note)
    def query_scene(self):
        head=header("SEARCH vs PREFIX","The end marker makes the difference")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("06")
        trie=trie_group(ALL,highlight=("c","a","t"),cx=-3.2)
        res=VGroup(
            txt('search("cat")',size=32,color=YELLOW,weight=BOLD,font=MONO),
            txt("path found + end ring",size=27,color=MUTED),
            txt("→ true",size=38,color=GREEN,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.35); res.move_to([3.2,0.4,0])
        self.play(FadeIn(trie),FadeIn(res),run_time=0.8)
        self.say("Search cat: path plus end marker means true.")
        self.wait(3.6)
        trie2=trie_group(ALL,highlight=("c","a"),cx=-3.2)
        res2=VGroup(
            txt('search("ca")',size=32,color=YELLOW,weight=BOLD,font=MONO),
            txt("path found, NO end ring",size=27,color=RED,weight=BOLD),
            txt("→ false",size=38,color=RED,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.35); res2.move_to([3.2,0.4,0])
        self.play(FadeOut(trie),FadeIn(trie2),FadeOut(res),FadeIn(res2),run_time=0.7)
        self.say("Search ca reaches a node, but no marker: false.")
        self.wait(3.8)
        self.play(FadeOut(trie2),FadeOut(res2),run_time=0.5)
        self.mark("07")
        trie3=trie_group(ALL,highlight=("c","a"),cx=-3.2)
        ghost=node_circle("p",RED,0.36); ghost.move_to([-3.2+1.7,-1.45+0.0,0])
        # place ghost beside a-branch area instead: below a, offset right of t/r midpoint
        ghost.move_to([-3.2,-2.5,0])
        cross=txt("✕",size=44,color=RED,weight=BOLD); cross.move_to([-3.2,-2.5,0])
        res3=VGroup(
            txt('startsWith("ca") → true',size=29,color=GREEN,weight=BOLD,font=MONO),
            txt("only the path must exist",size=27,color=MUTED),
            txt('search("cap") → false',size=29,color=RED,weight=BOLD,font=MONO),
            txt("missing branch fails fast",size=27,color=MUTED),
            txt('insert("cat") again: no change',size=26,color=BLUE,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.32,aligned_edge=LEFT); res3.move_to([3.15,-0.3,0])
        self.play(FadeIn(trie3),FadeIn(ghost),FadeIn(cross),FadeIn(res3),run_time=0.8)
        self.say("Starts-with needs only the path. Missing branch: false.")
        self.wait(6.4)
        self.clear(head,trie3,ghost,cross,res3)
    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Children dictionary plus an end flag")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("class Trie:",YELLOW,0),
            ("def __init__(self): self.children = {}; self.end = False",INK,1),
            ("def insert(self, word):",BLUE,1),
            ("node = self",INK,2),
            ("for ch in word: node = node.children.setdefault(ch, Trie())",ORANGE,2),
            ("node.end = True",GREEN,2),
            ("def _walk(self, prefix):",BLUE,1),
            ("node = self",INK,2),
            ("for ch in prefix:",BLUE,2),
            ("if ch not in node.children: return None",RED,3),
            ("node = node.children[ch]",INK,3),
            ("return node",INK,2),
            ("def search(self, word):",BLUE,1),
            ("node = self._walk(word); return node is not None and node.end",GREEN,2),
            ("def startsWith(self, prefix): return self._walk(prefix) is not None",GREEN,1),
        ] ,height=4.9,size=19)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Insert walks down, creating child nodes as needed.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.12,run_time=2.4))
        self.wait(4.6)
        box=SurroundingRectangle(VGroup(lines[4],lines[5]),color=ORANGE,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(1.6)
        self.mark("09")
        box2=SurroundingRectangle(VGroup(lines[12],lines[13],lines[14]),color=GREEN,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("One shared walk: starts-with checks arrival, search checks the flag.")
        self.wait(6.4)
        self.clear(head,card,lines,box2)
