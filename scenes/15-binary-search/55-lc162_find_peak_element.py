"""
162. Find Peak Element -- LeetCode 75, Batch 6 (Binary Search), seq 55.

Render a draft (720p) from the folder containing this file:
    manim -qm 55-lc162_find_peak_element.py FindPeakVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 55-lc162_find_peak_element.py FindPeakVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc162_narration_script.md onto this render. That voice is not Megan's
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
        self.play(FadeIn(tc,shift=UP*0.2),run_time=0.7); self.say(caption); self.wait(3.0)
        self.play(FadeIn(sc,shift=UP*0.2),run_time=0.7); self.wait(2.0)
        row=VGroup(*[chip(v,c,0.55) for v,c in zip(row_values,row_colors)]).arrange(RIGHT,buff=0.1)
        row.move_to([-3.2,-1.35,0])
        recap=txt(recap_text,size=27,color=GREEN,weight=BOLD); recap.move_to([3.0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(c,shift=UP*0.12) for c in row],lag_ratio=0.1,run_time=0.8),FadeIn(recap,shift=LEFT*0.15))
        self.wait(3.0)
        end=txt(end_text,size=30,color=MUTED); end.move_to([0,-2.4,0])
        self.play(FadeIn(end,shift=UP*0.15),run_time=0.6); self.wait(2.0)
        self.clear(head,tc,sc,row,recap,end,run_time=0.9); self.wait(0.4)

NUMS=[1,2,4,3,5,6,2]
XS=[-4.8+i*1.6 for i in range(7)]
BASE=-1.55
class FindPeakVideo(BaseVideo):
    def construct(self):
        self.camera.background_color=BG; self.caption=None
        self.title_scene(); self.idea_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("162. Find Peak Element — solved.",
            "Follow the uphill slope;\na peak must be that way.",
            [5,6,2],[BLUE,GREEN,BLUE],
            "O(log n)","each comparison discards half the range",
            "O(1)","just lo, hi and mid — no extra array",
            "Log n time, constant extra space.")
    def landscape(self,lo=None,hi=None,mid=None,peak=None):
        parts=[]
        pts=[[XS[i],BASE+NUMS[i]*0.42,0] for i in range(7)]
        for i,v in enumerate(NUMS):
            inside = lo is None or (lo<=i<=hi)
            color=GREEN if i==peak else (ORANGE if i==mid else (YELLOW if mid is not None and i==mid+1 else BLUE))
            bar=RoundedRectangle(corner_radius=0.08,width=1.05,height=v*0.42,
                stroke_color=color,stroke_width=3,fill_color=color,fill_opacity=0.35 if inside else 0.07)
            if not inside: bar.set_stroke(opacity=0.25)
            bar.move_to([XS[i],BASE+v*0.42/2,0]); parts.append(bar)
            lab=txt(str(v),size=32,weight=BOLD,font=MONO,color=INK if inside else MUTED)
            lab.move_to([XS[i],BASE+v*0.42+0.32,0]); parts.append(lab)
            idx=txt(str(i),size=22,color=MUTED,font=MONO); idx.move_to([XS[i],BASE-0.35,0]); parts.append(idx)
        for i in range(6):
            seg=Line(pts[i],pts[i+1],color=YELLOW if mid is not None and i==mid else MUTED,
                     stroke_width=6 if mid is not None and i==mid else 3)
            parts.append(seg)
        if peak is not None:
            ring=Circle(radius=0.55,stroke_color=GREEN,stroke_width=5)
            ring.move_to([XS[peak],BASE+NUMS[peak]*0.42+0.32,0]); parts.append(ring)
            pl=txt("peak!",size=30,color=GREEN,weight=BOLD); pl.move_to([XS[peak],BASE+NUMS[peak]*0.42+1.05,0]); parts.append(pl)
        if lo is not None:
            for pos,name,color in [(lo,"lo",BLUE),(mid,"mid",ORANGE),(hi,"hi",RED)]:
                if pos is None: continue
                # offset coincident labels
                dx=0.0
                if name=="lo" and lo==mid: dx=-0.6
                if name=="hi" and hi==mid: dx=0.6
                if name=="mid" and lo==mid and hi!=mid: dx=0.45
                if name=="mid" and hi==mid and lo!=mid: dx=-0.45
                t=txt(name,size=27,color=color,weight=BOLD,font=MONO)
                t.move_to([XS[pos]+dx,1.95,0]); parts.append(t)
                a=Arrow([XS[pos]+dx,1.68,0],[XS[pos],BASE+NUMS[pos]*0.42+0.62,0],color=color,stroke_width=4,buff=0.05)
                parts.append(a)
            win=txt(f"search window  [{lo} .. {hi}]",size=27,color=YELLOW,weight=BOLD,font=MONO)
            win.move_to([0,-2.45,0]); parts.append(win)
        return VGroup(*parts)
    def title_scene(self):
        self.mark("01")
        badge,title_row,hook=self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY SEARCH","162.",
            "Find Peak Element",
            "Find any summit — faster than scanning every value.")
        self.say("A peak beats both neighbours. Return any peak's index.")
        self.wait(3.0)
        self.mark("02")
        land=self.landscape(peak=5); land.scale(0.82); land.shift(DOWN*0.75)
        note=txt("nums = [1, 2, 4, 3, 5, 6, 2]      index 5 is a peak: 5 < 6 > 2",
                 size=28,color=YELLOW,weight=BOLD,font=MONO)
        if note.width>12.2: note.scale_to_fit_width(12.2)
        note.move_to([0,-2.78,0])
        self.play(FadeIn(land,shift=UP*0.2),run_time=1.0)
        self.say("Here, six at index five beats five and two. That is a peak.")
        self.play(FadeIn(note),run_time=0.6); self.wait(4.6)
        self.clear(badge,title_row,hook,land,note)
    def idea_scene(self):
        self.mark("03")
        head=header("THE IDEA","The slope at mid points toward a peak")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cards=[]
        specs=[("UPHILL","nums[mid] < nums[mid+1]","3  →  5","a peak lies to the RIGHT",GREEN),
               ("DOWNHILL","nums[mid] > nums[mid+1]","6  →  2","a peak lies at mid or LEFT",ORANGE)]
        for j,(t,cond,vals,note,color) in enumerate(specs):
            x=-3.15+6.3*j
            card=panel(5.7,3.3).move_to([x,-0.45,0])
            inner=VGroup(txt(t,size=32,color=color,weight=BOLD),
                         txt(cond,size=27,color=YELLOW,weight=BOLD,font=MONO),
                         txt(vals,size=44,weight=BOLD,font=MONO),
                         txt(note,size=26,color=MUTED)).arrange(DOWN,buff=0.32)
            inner.move_to(card.get_center()); g=VGroup(card,inner); cards.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.8); self.wait(1.0)
        self.say("Uphill? Go right. Downhill? The peak is at mid, or left.")
        self.wait(2.8)
        why=txt("Why safe? An uphill run must eventually turn down — or end at a peak.",
                size=27,color=GREEN,weight=BOLD)
        if why.width>12.2: why.scale_to_fit_width(12.2)
        why.move_to([0,-2.5,0])
        self.play(FadeIn(why,shift=UP*0.12),run_time=0.6); self.wait(2.6)
        self.clear(head,*cards,why)
    def main_scene(self):
        head=header("WATCH IT NARROW","Binary search on the slope")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        self.mark("04")
        land=self.landscape(lo=0,hi=6,mid=3)
        self.play(FadeIn(land,shift=UP*0.15),run_time=0.9)
        self.say("lo zero, hi six, mid three. Compare three with its right neighbour, five.")
        self.wait(3.2)
        verdict=txt("3 < 5   uphill  →  discard the left half, lo = mid + 1 = 4",
                    size=30,color=GREEN,weight=BOLD,font=MONO); verdict.move_to([0,2.55,0])
        self.play(FadeIn(verdict,shift=DOWN*0.12),run_time=0.6); self.wait(3.0)
        self.mark("05")
        land2=self.landscape(lo=4,hi=6,mid=5)
        self.play(FadeTransform(land,land2),FadeOut(verdict),run_time=0.9); land=land2
        self.say("Now mid is five: six versus two. Downhill, so hi moves to mid.")
        self.wait(3.4)
        verdict2=txt("6 > 2   downhill  →  hi = mid = 5",size=30,color=ORANGE,weight=BOLD,font=MONO)
        verdict2.move_to([0,2.55,0])
        self.play(FadeIn(verdict2,shift=DOWN*0.12),run_time=0.6); self.wait(2.8)
        self.mark("06")
        land3=self.landscape(lo=4,hi=5,mid=4)
        self.play(FadeTransform(land,land3),FadeOut(verdict2),run_time=0.9); land=land3
        self.say("One more probe: mid four, five versus six. Uphill, so lo jumps to five.")
        self.wait(3.4)
        land4=self.landscape(lo=5,hi=5,mid=5,peak=5)
        self.play(FadeTransform(land,land4),run_time=0.9); land=land4
        self.say("lo equals hi: index five. The window collapsed onto a peak.")
        self.wait(3.6)
        self.clear(head,land)
    def edge_scene(self):
        self.mark("07")
        head=header("EDGE CASES","Ends count as peaks too")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        cols=[("single","[9]","return 0","lo = hi at once",BLUE),
              ("all rising","[1, 2, 3]","return 2","always uphill, end wins",GREEN),
              ("all falling","[3, 2, 1]","return 0","always downhill, start wins",ORANGE)]
        groups=[]
        for j,(title,vals,result,note,color) in enumerate(cols):
            x=-4.15+4.15*j
            card=panel(3.85,3.9).move_to([x,-0.35,0])
            t=txt(title,size=29,color=color,weight=BOLD); t.move_to([x,1.05,0])
            v=txt(vals,size=34,weight=BOLD,font=MONO); v.move_to([x,0.25,0])
            r=txt(result,size=28,color=YELLOW,weight=BOLD,font=MONO); r.move_to([x,-0.65,0])
            n=txt(note,size=23,color=MUTED)
            if n.width>3.5: n.scale_to_fit_width(3.5)
            n.move_to([x,-1.45,0])
            g=VGroup(card,t,v,r,n); groups.append(g)
            self.play(FadeIn(g,shift=UP*0.18),run_time=0.75); self.wait(0.9)
        self.say("Imagine minus infinity beyond both ends, so an end can be the peak.")
        self.wait(3.8)
        self.clear(head,*groups)
    def code_scene(self):
        self.mark("08")
        head=header("THE SOLUTION","Compare mid with mid + 1")
        self.play(FadeIn(head,shift=DOWN*0.15),run_time=0.6)
        card,lines=code_card([
            ("def findPeakElement(nums):",YELLOW,0),
            ("lo, hi = 0, len(nums) - 1",INK,1),
            ("while lo < hi:",BLUE,1),
            ("mid = (lo + hi) // 2",INK,2),
            ("if nums[mid] < nums[mid + 1]:",GREEN,2),
            ("lo = mid + 1        # uphill: go right",GREEN,3),
            ("else:",ORANGE,2),
            ("hi = mid            # downhill: stay left",ORANGE,3),
            ("return lo",YELLOW,1),
        ],height=4.3,size=26)
        self.play(FadeIn(card),run_time=0.5)
        self.say("While lo is below hi, probe the middle and follow the slope.")
        self.play(LaggedStart(*[FadeIn(l,shift=RIGHT*0.15) for l in lines],lag_ratio=0.18,run_time=2.4))
        self.wait(2.2)
        box=SurroundingRectangle(VGroup(lines[4],lines[5],lines[7]),color=GREEN,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(Create(box),run_time=0.55); self.wait(2.8)
        self.mark("09")
        box2=SurroundingRectangle(lines[8],color=YELLOW,buff=0.1,stroke_width=3.5,corner_radius=0.1)
        self.play(FadeTransform(box,box2),run_time=0.55)
        self.say("When lo meets hi, that index is a peak. Return lo.")
        self.wait(3.6)
        self.play(FadeOut(box2),run_time=0.4)
        self.say("Note hi equals mid, not mid minus one: mid itself may be the peak.")
        self.wait(3.2)
        self.clear(head,card,lines)
