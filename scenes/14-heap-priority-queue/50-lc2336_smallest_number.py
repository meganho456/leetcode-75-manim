"""
2336. Smallest Number in Infinite Set -- LeetCode 75, Batch 5 (Heap), seq 50.

Render a draft (720p) from the folder containing this file:
    manim -qm 50-lc2336_smallest_number.py SmallestInfiniteSetVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 50-lc2336_smallest_number.py SmallestInfiniteSetVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc2336_narration_script.md onto this render. That voice is not Megan's
voice and not a clone of it.
"""
import os
from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, FadeIn, FadeOut,
    FadeTransform, LaggedStart, Line, RoundedRectangle, Scene,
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
def tnode(value,color=BLUE,radius=0.38):
    circ=Circle(radius=radius,stroke_color=color,stroke_width=3.5,fill_color=color,fill_opacity=0.16)
    lab=txt(str(value),size=30,weight=BOLD,font=MONO)
    if lab.width>radius*1.7: lab.scale_to_fit_width(radius*1.7)
    lab.move_to(circ.get_center()); return VGroup(circ,lab)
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
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(2.8)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(1.8)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.2,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([3.0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(2.8)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.0)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)

# ops: (kind, value, cur_after, heap_after, output_or_None, caption)
OPS=[
    ("pop",None,2,[],1,"Heap is empty, so pop takes the pointer: 1. Pointer → 2."),
    ("pop",None,3,[],2,"Again from the pointer: 2. Pointer advances to 3."),
    ("add",2,3,[2],None,"addBack(2): 2 is below the pointer, so it joins the heap."),
    ("pop",None,3,[],2,"Pop prefers the heap: 2 comes back out. Pointer stays 3."),
    ("add",1,3,[1],None,"addBack(1): 1 joins the heap and the set."),
    ("add",1,3,[1],None,"addBack(1) again: already in the set — ignored."),
    ("add",7,3,[1],None,"addBack(7): 7 was never removed — ignored too."),
    ("pop",None,3,[],1,"Pop takes the recycled 1 from the heap."),
    ("pop",None,4,[],3,"Heap empty again: pop takes fresh 3. Pointer → 4."),
]

class SmallestInfiniteSetVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("2336. Smallest Number in Infinite Set — solved.",
            "Heap for recycled,\npointer for fresh.",
            [1,2,3],[GREEN,GREEN,YELLOW],
            "O(log m)","per heap operation; fresh pops are O(1)",
            "O(m)","m distinct numbers waiting to return",
            "Log m per recycled number; fresh pops are constant.")

    def strip_group(self,cur,heap):
        parts=[]; xs={}
        for v in range(1,8):
            x=-4.8+1.35*(v-1); xs[v]=x
            if v in heap: color=ORANGE
            elif v==cur: color=YELLOW
            elif v<cur: color=MUTED
            else: color=BLUE
            c=chip(v,color,0.72); c.move_to([x,1.55,0])
            if v<cur and v not in heap: c.set_opacity(0.35)
            parts.append(c)
        dots=txt("…",size=36,color=MUTED,weight=BOLD); dots.move_to([4.15,1.55,0]); parts.append(dots)
        # current pointer under cur chip
        px=xs[cur]
        arr=txt("↑",size=40,color=YELLOW,weight=BOLD); arr.move_to([px,0.85,0]); parts.append(arr)
        lab=txt(f"cur = {cur}",size=26,color=YELLOW,weight=BOLD,font=MONO); lab.move_to([px,0.38,0]); parts.append(lab)
        return VGroup(*parts)

    def heap_group(self,heap):
        parts=[]
        lab=txt("min-heap + set",size=25,color=ORANGE,weight=BOLD,font=MONO); lab.move_to([-3.6,-0.65,0]); parts.append(lab)
        if heap:
            row=VGroup(*[chip(v,ORANGE,0.66) for v in heap]).arrange(RIGHT,buff=0.16); row.move_to([-3.6,-1.4,0]); parts.append(row)
            s=txt(f"set = {{{', '.join(str(v) for v in heap)}}}",size=25,color=MUTED,font=MONO); s.move_to([-3.6,-2.15,0]); parts.append(s)
        else:
            e=txt("heap = [ ]   set = { }",size=26,color=MUTED,font=MONO); e.move_to([-3.6,-1.55,0]); parts.append(e)
        return VGroup(*parts)

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   HEAP / PRIORITY QUEUE","2336.",
            "Smallest Number in Infinite Set",
            "Every positive integer starts present. Pop the smallest, add some back.")
        self.say("Pop the smallest present number; addBack returns one.")
        self.wait(2.9)
        self.mark("02")
        card=panel(11.9,3.0).move_to([0,-0.6,0])
        self.play(FadeIn(card),run_time=0.5)
        seq=[("popSmallest()", "1",BLUE),("popSmallest()","2",BLUE),("addBack(2)","—",ORANGE),("popSmallest()","2",GREEN)]
        groups=[]
        for j,(call,out,color) in enumerate(seq):
            x=-4.35+2.9*j
            c=txt(call,size=25,color=color,weight=BOLD,font=MONO); c.move_to([x,0.15,0])
            a=txt("↓",size=30,color=MUTED); a.move_to([x,-0.45,0])
            o=chip(out,color,0.66); o.move_to([x,-1.15,0])
            g=VGroup(c,a,o); groups.append(g)
        self.play(LaggedStart(*[FadeIn(g,shift=UP*0.15) for g in groups],lag_ratio=0.25,run_time=1.6))
        self.say("Pop gives 1, then 2. Add back 2, and pop returns 2 again.")
        self.wait(3.4)
        self.clear(badge,title_row,hook,card,*groups)

    def main_scene(self):
        head=header("THE IDEA","Pointer for fresh, heap for recycled")
        self.mark("03")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        idea=VGroup(
            txt("cur → smallest never-removed number",size=28,color=YELLOW,weight=BOLD,font=MONO),
            txt("heap + set → added-back numbers, deduplicated",size=28,color=ORANGE,weight=BOLD,font=MONO),
        ).arrange(DOWN,buff=0.3,aligned_edge=LEFT); idea.move_to([0,1.6,0])
        self.play(FadeIn(idea,shift=UP*0.12),run_time=0.8)
        self.say("Fresh numbers come from a pointer; recycled ones wait in a heap.")
        self.wait(3.2)
        self.play(FadeOut(idea),run_time=0.4)
        heap_card=panel(5.4,2.3).move_to([-3.6,-1.45,0])
        out_card=panel(5.6,2.3).move_to([3.3,-1.45,0])
        out_lab=txt("popped so far",size=25,color=GREEN,weight=BOLD,font=MONO); out_lab.move_to([3.3,-0.65,0])
        strip=self.strip_group(1,[]); heap_g=self.heap_group([])
        self.play(FadeIn(strip),FadeIn(heap_card),FadeIn(heap_g),FadeIn(out_card),FadeIn(out_lab),run_time=0.9)
        outputs=[]
        def do_op(i,wait=1.6):
            nonlocal strip,heap_g
            kind,val,cur,heap,out,caption=OPS[i]
            self.say(caption)
            new_strip=self.strip_group(cur,heap); new_heap=self.heap_group(heap)
            anims=[FadeTransform(strip,new_strip),FadeTransform(heap_g,new_heap)]
            fly=None
            if out is not None:
                fly=chip(out,GREEN,0.62)
                src_x=-4.8+1.35*(out-1) if out<cur or not heap else -3.6
                fly.move_to([src_x,1.55,0] if out>=1 and src_x>-5 else [-3.6,-1.55,0])
                # recycled pops fly from heap box; fresh pops from strip
                if OPS[i][5].startswith("Pop prefers") or "recycled" in caption:
                    fly.move_to([-3.6,-1.4,0])
                dest_x=1.35+0.82*len(outputs)
                anims.append(FadeIn(fly))
                self.play(*anims,run_time=0.7)
                self.play(fly.animate.move_to([dest_x,-1.6,0]),run_time=0.7)
                outputs.append(fly)
            else:
                # addBack chip flies in, or bounces off if ignored
                ignored = (i in (5,6))
                fly=chip(val,RED if ignored else ORANGE,0.62); fly.move_to([5.6,1.55,0])
                self.play(FadeIn(fly,shift=LEFT*0.3),run_time=0.45)
                if ignored:
                    xmark=txt("✕ ignored",size=27,color=RED,weight=BOLD); xmark.move_to([3.3,-2.3,0])
                    self.play(fly.animate.move_to([3.3,-1.6,0]),FadeIn(xmark),run_time=0.65)
                    self.play(FadeOut(fly),FadeOut(xmark),*anims,run_time=0.55)
                else:
                    self.play(fly.animate.move_to([-3.6,-1.4,0]),*anims,run_time=0.8)
                    self.play(FadeOut(fly),run_time=0.35)
            strip=new_strip; heap_g=new_heap
            self.wait(wait)
        self.mark("04")
        do_op(0); do_op(1,wait=2.0)
        self.mark("05")
        do_op(2); do_op(3); do_op(4,wait=2.0)
        self.mark("06")
        do_op(5); do_op(6); do_op(7); do_op(8,wait=2.2)
        ans=txt("pops: 1, 2, 2, 1, 3",size=30,color=GREEN,weight=BOLD,font=MONO); ans.move_to([0,-2.82,0])
        self.play(FadeIn(ans,shift=UP*0.12),run_time=0.6)
        self.say("Recycled numbers always jump ahead of fresh ones.")
        self.wait(3.0)
        self.clear(head,strip,heap_card,heap_g,out_card,out_lab,VGroup(*outputs),ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","When addBack must do nothing")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("already waiting","addBack(1)","1 ∈ set → ignore","no duplicates in heap",ORANGE),
            ("never removed","addBack(7)","7 ≥ cur → ignore","7 is still present",BLUE),
            ("heap empty","popSmallest()","return cur, cur += 1","fresh numbers flow on",GREEN),
        ]
        groups=[]
        for j,(title,call,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=28,color=color,weight=BOLD); t.move_to([x,1.05,0])
            c=txt(call,size=26,weight=BOLD,font=MONO)
            if c.width>3.5: c.scale_to_fit_width(3.5)
            c.move_to([x,0.25,0])
            r=txt(result,size=25,color=YELLOW,weight=BOLD,font=MONO)
            if r.width>3.5: r.scale_to_fit_width(3.5)
            r.move_to([x,-0.65,0])
            n=txt(note,size=24,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.45,0])
            g=VGroup(card,t,c,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75); self.wait(0.9)
        self.say("Already waiting, or never removed: addBack does nothing.")
        self.wait(3.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Heap first, pointer second, set as guard")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("class SmallestInfiniteSet:",YELLOW,0),
            ("def __init__(self):",INK,1),
            ("self.cur, self.heap, self.in_heap = 1, [], set()",MUTED,2),
            ("def popSmallest(self):",BLUE,1),
            ("if self.heap:",ORANGE,2),
            ("x = heapq.heappop(self.heap)",ORANGE,3),
            ("self.in_heap.discard(x); return x",ORANGE,3),
            ("x = self.cur; self.cur += 1; return x",GREEN,2),
            ("def addBack(self, num):",BLUE,1),
            ("if num < self.cur and num not in self.in_heap:",ORANGE,2),
            ("heapq.heappush(self.heap, num); self.in_heap.add(num)",GREEN,3),
        ],height=4.5,size=24)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Pop checks the heap first; a waiting number wins.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.16,run_time=2.4))
        self.wait(1.6)
        box=SurroundingRectangle(VGroup(lines[4],lines[5],lines[6],lines[7]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(2.6)
        self.mark("09")
        box2=SurroundingRectangle(VGroup(lines[9],lines[10]),color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Add back only below the pointer, and only if not already waiting.")
        self.wait(3.4)
        self.play(FadeOut(box2),run_time=0.4)
        self.say("The set is the guard that keeps duplicates out.")
        self.wait(2.6)
        self.clear(head,card,lines)
