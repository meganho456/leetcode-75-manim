"""
1268. Search Suggestions System -- LeetCode 75, Batch 7, seq 71.

Render a draft (720p) from the folder containing this file:
    manim -qm 71-lc1268_search_suggestions_system.py SuggestionsVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 71-lc1268_search_suggestions_system.py SuggestionsVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc1268_narration_script.md onto this render. That voice is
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

PRODUCTS=["banana","beacon","berry","best","beta"]
PATH=[("root",1.75),("b",0.7),("e",-0.35),("s",-1.4)]
def path_group(depth,cx=-4.3):
    g=VGroup()
    for i in range(len(PATH)-1):
        col=ORANGE if i<depth else PANEL_EDGE
        g.add(Line([cx,PATH[i][1],0],[cx,PATH[i+1][1],0],color=col,stroke_width=7 if i<depth else 4))
    for i,(label,y) in enumerate(PATH):
        if label=="root":
            n=node_circle("•",MUTED,0.32)
            lab=txt("root",size=21,color=MUTED,font=MONO); lab.move_to([cx+0.8,y,0]); g.add(lab)
        else:
            n=node_circle(label,ORANGE if i<=depth else BLUE,0.37)
        n.move_to([cx,y,0]); g.add(n)
    # faint side branch: b -> a (banana)
    g.add(Line([cx,0.7,0],[cx+1.5,-0.35,0],color=PANEL_EDGE,stroke_width=4))
    side=node_circle("a",MUTED,0.32); side.move_to([cx+1.5,-0.35,0]); g.add(side)
    return g
def list_panel(title,words,x=2.6,y=-0.2,color=GREEN,w=5.6):
    card=panel(w,3.3).move_to([x,y,0])
    t=txt(title,size=27,color=YELLOW,weight=BOLD,font=MONO); t.move_to([x,y+1.25,0])
    g=VGroup(card,t)
    if words:
        chips=VGroup(*[word_chip(wd,color,3.4) for wd in words]).arrange(DOWN,buff=0.28)
        chips.move_to([x,y-0.35,0]); g.add(chips)
    else:
        e=txt("[ ]  no suggestions",size=29,color=RED,weight=BOLD,font=MONO); e.move_to([x,y-0.2,0]); g.add(e)
    return g
def typed_bar(text,x=0.0,y=1.85):
    lab=txt("typed:",size=27,color=MUTED,font=MONO); lab.move_to([x-1.7,y,0])
    chips=VGroup(*[chip(ch,ORANGE,0.62) for ch in text]).arrange(RIGHT,buff=0.12)
    chips.move_to([x+0.4,y,0])
    return VGroup(lab,chips)

class SuggestionsVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.build_scene(); self.type_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("1268. Search Suggestions — solved.",
            "Sort first; cap\nevery node at three.",
            ["b","e","s"],[ORANGE,ORANGE,ORANGE],
            "O(total chars)","build once, then one step per keystroke",
            "O(trie nodes)","plus at most three words per node",
            "Build the trie once; each keystroke is one step.")
    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   TRIE","1268.","Search Suggestions System",
            "After each keystroke, suggest up to three products.")
        prods=VGroup(*[word_chip(w,BLUE,2.6) for w in PRODUCTS]).arrange(DOWN,buff=0.22)
        prods.move_to([-3.6,-0.95,0])
        typed=typed_bar("bes",x=2.4,y=0.9)
        sugg=list_panel("suggestions",["best"],x=2.6,y=-1.3)
        self.play(FadeIn(prods,shift=UP*0.15),FadeIn(typed),FadeIn(sugg),run_time=0.9)
        self.say("As the user types, suggest up to three matching products.")
        self.wait(3.8)
        self.mark("02")
        rows=VGroup(
            txt('type "b"   → banana, beacon, berry',size=27,color=GREEN,weight=BOLD,font=MONO),
            txt('type "be"  → beacon, berry, best',size=27,color=GREEN,weight=BOLD,font=MONO),
            txt('type "bes" → best',size=27,color=GREEN,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.4,aligned_edge=LEFT)
        rows.move_to([2.7,-0.7,0])
        self.play(FadeOut(typed),FadeOut(sugg),FadeIn(rows,shift=LEFT*0.2),run_time=0.7)
        self.say("Typing b, e, s narrows the list at every step.")
        self.wait(5.8)
        self.clear(badge,title_row,hook,prods,rows)
    def build_scene(self):
        head=header("THE IDEA","Sort first, then let nodes remember")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("03")
        sorted_list=VGroup(txt("sorted products",size=26,color=YELLOW,weight=BOLD,font=MONO),
            *[word_chip(w,BLUE,2.6) for w in PRODUCTS]).arrange(DOWN,buff=0.2)
        sorted_list.move_to([-4.0,-0.35,0])
        path=path_group(0,cx=-0.6)
        note=VGroup(
            txt("each trie node stores",size=28,color=MUTED),
            txt("the first 3 words",size=30,color=GREEN,weight=BOLD),
            txt("passing through it",size=28,color=MUTED),
            txt("sorted order = lexicographic",size=26,color=ORANGE,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.32); note.move_to([3.6,-0.3,0])
        self.play(FadeIn(sorted_list),FadeIn(path),FadeIn(note),run_time=0.9)
        self.say("Sort first; each node remembers its first three words.")
        self.wait(6.2)
        self.play(FadeOut(sorted_list),FadeOut(path),FadeOut(note),run_time=0.5)
        self.mark("04")
        path=path_group(2,cx=-4.3)
        panel_b=list_panel('node "be" remembers',["beacon","berry","best"],x=1.55,y=-0.25)
        beta=word_chip("beta",RED,1.9); beta.move_to([5.35,1.35,0])
        cross=txt("✕ list full",size=25,color=RED,weight=BOLD,font=MONO); cross.move_to([5.35,0.75,0])
        order=txt("insert: banana → beacon → berry → best → beta",size=27,color=MUTED,font=MONO)
        if order.width>8.6: order.scale_to_fit_width(8.6)
        order.move_to([1.7,2.0,0])
        self.play(FadeIn(order),FadeIn(path),FadeIn(panel_b),run_time=0.9)
        self.say("Insert in sorted order, capping every list at three.")
        self.wait(3.2)
        self.play(FadeIn(beta,shift=DOWN*0.15),FadeIn(cross),run_time=0.6)
        self.say("Beta arrives fourth at be — the list is already full.")
        self.wait(3.6)
        self.clear(head,path,panel_b,beta,cross,order)
    def type_scene(self):
        head=header("TYPING","One step down per keystroke")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        steps=[
            ("05","b",1,["banana","beacon","berry"],'node "b" list',"Type b: banana, beacon, berry — the smallest three."),
            ("06","be",2,["beacon","berry","best"],'node "be" list',"Type e: beacon, berry, best. Beta misses out."),
            ("07","bes",3,["best"],'node "bes" list',"Type s: only best remains. Fewer than three is fine."),
        ]
        cur=None
        for mark,typed_text,depth,words,title,caption in steps:
            self.mark(mark)
            path=path_group(depth,cx=-4.3)
            bar=typed_bar(typed_text,x=1.6,y=1.9)
            panel_g=list_panel(title,words,x=1.9,y=-0.45)
            group=VGroup(path,bar,panel_g)
            if cur is None: self.play(FadeIn(group),run_time=0.8)
            else: self.play(FadeOut(cur),FadeIn(group),run_time=0.7)
            cur=group
            self.say(caption)
            self.wait(6.6 if mark!="07" else 4.2)
        # missing branch, still beat 07
        bar=typed_bar("bez",x=1.6,y=1.9)
        panel_g=list_panel('node "bez" — no such branch',[],x=1.9,y=-0.45)
        ghost=node_circle("z",RED,0.37); ghost.move_to([-4.3,-2.45,0])
        cross=txt("✕",size=42,color=RED,weight=BOLD); cross.move_to([-4.3,-2.45,0])
        group=VGroup(path_group(3,cx=-4.3),bar,panel_g,ghost,cross)
        self.play(FadeOut(cur),FadeIn(group),run_time=0.7)
        self.say("A missing branch means empty lists from then on.")
        self.wait(3.8)
        self.clear(head,group)
    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Store top-three at every node")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def suggestedProducts(products, searchWord):",YELLOW,0),
            ("products.sort(); root = {}",INK,1),
            ("for w in products:",BLUE,1),
            ("node = root",INK,2),
            ("for ch in w:",BLUE,2),
            ('node = node.setdefault(ch, {"words": []})',ORANGE,3),
            ('if len(node["words"]) < 3:',YELLOW,3),
            ('node["words"].append(w)',GREEN,4),
            ("out = []; node = root",INK,1),
            ("for ch in searchWord:",BLUE,1),
            ("if node is not None and ch in node:",YELLOW,2),
            ("node = node[ch]; out.append(node[\"words\"])",GREEN,3),
            ("else:",YELLOW,2),
            ("node = None; out.append([])",RED,3),
            ("return out",GREEN,1),
        ] ,height=4.9,size=19)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Sort, then insert each product, storing it while lists have room.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.15,run_time=2.3))
        self.wait(5.0)
        box=SurroundingRectangle(VGroup(lines[5],lines[6],lines[7]),color=ORANGE,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(1.8)
        self.mark("09")
        box2=SurroundingRectangle(VGroup(lines[10],lines[11],lines[13]),color=GREEN,buff=0.08,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Walk the typed prefix, collecting each node's list.")
        self.wait(6.6)
        self.clear(head,card,lines,box2)
