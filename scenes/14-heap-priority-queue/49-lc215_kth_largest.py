"""
215. Kth Largest Element in an Array -- LeetCode 75, Batch 5 (Heap), seq 49.

Render a draft (720p) from the folder containing this file:
    manim -qm 49-lc215_kth_largest.py KthLargestVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 49-lc215_kth_largest.py KthLargestVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc215_narration_script.md onto this render. That voice is not Megan's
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

NUMS=[7,2,9,4,9,5]
# heap states (heapq order) after each element, k=3; evicted value or None
STATES=[([7],None),([2,7],None),([2,7,9],None),([4,7,9],2),([7,9,9],4),([7,9,9],5)]
POS=[(-2.9,-0.05),(-4.15,-1.35),(-1.65,-1.35)]  # root, left, right

class KthLargestVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("215. Kth Largest Element in an Array — solved.",
            "Keep the k largest;\nthe root is the answer.",
            [7,9,9],[YELLOW,GREEN,GREEN],
            "O(n log k)","each value is pushed, and maybe popped, once",
            "O(k)","the heap never holds more than k values",
            "n log k time, and only k extra space.")

    def heap_group(self,heap):
        parts=[]
        if len(heap)>1: parts.append(Line([POS[0][0],POS[0][1],0],[POS[1][0],POS[1][1],0],color=MUTED,stroke_width=3.5))
        if len(heap)>2: parts.append(Line([POS[0][0],POS[0][1],0],[POS[2][0],POS[2][1],0],color=MUTED,stroke_width=3.5))
        for i,v in enumerate(heap):
            nd=tnode(v,YELLOW if i==0 else BLUE,0.42); nd.move_to([POS[i][0],POS[i][1],0]); parts.append(nd)
        if heap:
            ring=Circle(radius=0.54,stroke_color=YELLOW,stroke_width=4); ring.move_to([POS[0][0],POS[0][1],0]); parts.append(ring)
            lab=txt("root = kth largest",size=24,color=YELLOW,weight=BOLD); lab.move_to([-2.9,-2.25,0]); parts.append(lab)
        return VGroup(*parts)

    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   HEAP / PRIORITY QUEUE","215.",
            "Kth Largest Element in an Array",
            "Which value sits k-th from the top — duplicates included?")
        self.say("Find the k-th largest value; duplicates each count.")
        self.wait(2.9)
        self.mark("02")
        card=panel(11.9,3.0).move_to([0,-0.6,0])
        chips=VGroup(*[chip(v,BLUE,0.68) for v in NUMS]).arrange(RIGHT,buff=0.18)
        chips.move_to([-3.1,0.05,0])
        klabel=txt("k = 3",size=34,color=YELLOW,weight=BOLD,font=MONO); klabel.move_to([-3.1,-1.15,0])
        self.play(FadeIn(card),run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.15) for c in chips],lag_ratio=0.12,run_time=1.0),FadeIn(klabel))
        self.say("Our example: 7, 2, 9, 4, 9, 5 — with k equal to 3.")
        self.wait(2.4)
        sorted_row=VGroup(*[chip(v,GREEN if i==2 else MUTED,0.58) for i,v in enumerate([9,9,7,5,4,2])]).arrange(RIGHT,buff=0.12)
        sorted_row.move_to([3.7,0.05,0])
        slabel=txt("sorted ↓   3rd = 7",size=28,color=GREEN,weight=BOLD,font=MONO); slabel.move_to([3.7,-1.15,0])
        arrow=Arrow([-0.35,0.05,0],[1.4,0.05,0],color=YELLOW,stroke_width=5)
        self.play(Create(arrow),LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in sorted_row],lag_ratio=0.1,run_time=0.9),FadeIn(slabel))
        self.say("Sorted downward it is 9, 9, 7 — so the answer is 7.")
        self.wait(3.2)
        self.clear(badge,title_row,hook,card,chips,klabel,sorted_row,slabel,arrow)

    def main_scene(self):
        head=header("THE IDEA","A min-heap that keeps only the k largest")
        self.mark("03")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        idea=txt("heap size ≤ k      root = smallest kept = kth largest",size=29,color=YELLOW,weight=BOLD,font=MONO)
        idea.move_to([0,1.95,0])
        preview=self.heap_group([7,9,9])
        self.play(FadeIn(idea,shift=UP*0.12),FadeIn(preview,shift=UP*0.15),run_time=0.8)
        self.say("Keep the k largest so far; the heap root is the kth largest.")
        self.wait(3.0)
        self.play(FadeOut(idea),FadeOut(preview),run_time=0.4)
        # array row + heap panel + status panel
        chips=VGroup(*[chip(v,BLUE,0.72) for v in NUMS]).arrange(RIGHT,buff=0.2)
        chips.move_to([-2.6,1.75,0])
        arr_lab=txt("nums, k = 3",size=25,color=MUTED,weight=BOLD,font=MONO); arr_lab.move_to([2.6,1.75,0])
        heap_card=panel(5.6,3.5).move_to([-2.9,-0.85,0])
        heap_lab=txt("min-heap (size ≤ 3)",size=25,color=BLUE,weight=BOLD,font=MONO); heap_lab.move_to([-2.9,0.62,0])
        status_card=panel(5.2,3.5).move_to([3.35,-0.85,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in chips],lag_ratio=0.08,run_time=0.8),
                  FadeIn(arr_lab),FadeIn(heap_card),FadeIn(heap_lab),FadeIn(status_card))
        heap_g=VGroup(); status=None
        def step(i,caption,wait=1.7):
            nonlocal heap_g,status
            heap,evicted=STATES[i]; x=NUMS[i]
            self.say(caption)
            ring=SurroundingRectangle(chips[i],color=ORANGE,buff=0.07,stroke_width=4,corner_radius=0.1)
            fly=chip(x,ORANGE,0.66); fly.move_to(chips[i].get_center())
            self.play(Create(ring),FadeIn(fly),run_time=0.45)
            new_heap=self.heap_group(heap)
            anims=[fly.animate.move_to([-2.9,-0.05,0]),FadeOut(ring)]
            if len(heap_g)>0: anims.append(FadeTransform(heap_g,new_heap))
            else: anims.append(FadeIn(new_heap))
            self.play(*anims,run_time=0.85)
            heap_g=new_heap
            lines=[txt(f"push {x}",size=30,color=ORANGE,weight=BOLD,font=MONO)]
            if evicted is not None:
                lines.append(txt(f"size 4 > k → pop {evicted}",size=28,color=RED,weight=BOLD,font=MONO))
            lines.append(txt(f"heap = {heap}",size=28,font=MONO))
            lines.append(txt(f"root = {heap[0]}",size=30,color=YELLOW,weight=BOLD,font=MONO))
            new_status=VGroup(*lines).arrange(DOWN,buff=0.3); new_status.move_to([3.35,-0.85,0])
            if status is None: self.play(FadeIn(new_status),FadeOut(fly),run_time=0.55)
            else: self.play(FadeTransform(status,new_status),FadeOut(fly),run_time=0.55)
            status=new_status
            # dim consumed chip
            self.play(chips[i].animate.set_opacity(0.35),run_time=0.3)
            self.wait(wait)
        self.mark("04")
        step(0,"Push 7. The heap holds just 7.")
        step(1,"Push 2. It sinks below 7 — the root is now 2.")
        step(2,"Push 9. Heap is full: 2, 7, 9. Root 2 is 3rd largest so far.",wait=2.2)
        self.mark("05")
        step(3,"Push 4: size 4 exceeds k, so pop the smallest, 2.")
        step(4,"Push the second 9: pop 4. Now the heap is 7, 9, 9.",wait=2.2)
        self.mark("06")
        step(5,"Push 5: it is the smallest, so it pops itself right back out.",wait=2.4)
        ans=txt("answer = heap[0] = 7",size=34,color=GREEN,weight=BOLD,font=MONO)
        ans.move_to([3.35,-2.78,0])
        self.play(FadeIn(ans,shift=UP*0.15),run_time=0.6)
        self.say("The root never moved: 7 is the 3rd largest. Done.")
        self.wait(3.2)
        self.clear(head,chips,arr_lab,heap_card,heap_lab,status_card,heap_g,status,ans)

    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","k = 1, k = n, and duplicates")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[
            ("k = 1",[7,2,9],"heap = [9]","just the maximum",BLUE),
            ("k = n = 3",[7,2,9],"heap = [2, 7, 9]","root 2 = the minimum",ORANGE),
            ("duplicates",[9,9,7],"k = 2 → heap = [9, 9]","root 9, both 9s count",GREEN),
        ]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=29,color=color,weight=BOLD,font=MONO); t.move_to([x,1.05,0])
            row=VGroup(*[chip(v,color,0.6) for v in vals]).arrange(RIGHT,buff=0.14); row.move_to([x,0.25,0])
            r=txt(result,size=25,color=YELLOW,weight=BOLD,font=MONO)
            if r.width>3.5: r.scale_to_fit_width(3.5)
            r.move_to([x,-0.65,0])
            n=txt(note,size=24,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.45,0])
            g=VGroup(card,t,row,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75)
            self.wait(0.9)
        self.say("k of 1 keeps the max; k of n keeps all; duplicates count twice.")
        self.wait(3.4)
        self.clear(head,*groups)

    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Push everything, pop the overflow")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("import heapq",MUTED,0),
            ("def findKthLargest(nums, k):",YELLOW,0),
            ("heap = []",INK,1),
            ("for x in nums:",BLUE,1),
            ("heapq.heappush(heap, x)",ORANGE,2),
            ("if len(heap) > k:",ORANGE,2),
            ("heapq.heappop(heap)",RED,3),
            ("return heap[0]",GREEN,1),
        ],height=4.2,size=27)
        self.play(FadeIn(card),run_time=0.5)
        self.say("Push each value; if the heap outgrows k, pop the smallest.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.2,run_time=2.2))
        self.wait(1.8)
        box=SurroundingRectangle(VGroup(lines[4],lines[5],lines[6]),color=ORANGE,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(2.6)
        self.mark("09")
        box2=SurroundingRectangle(lines[7],color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("Heap index zero is the root — the kth largest. Return it.")
        self.wait(3.4)
        self.play(FadeOut(box2),run_time=0.4)
        self.say("No sorting needed: the heap guards the top k.")
        self.wait(2.6)
        self.clear(head,card,lines)
