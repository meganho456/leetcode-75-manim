"""
700. Search in a Binary Search Tree -- LeetCode 75, Batch 4 (BST), seq 41.

Render a draft (720p) from the folder containing this file:
    manim -qm 41-lc700_search_in_bst.py SearchBSTVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 41-lc700_search_in_bst.py SearchBSTVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc700_narration_script.md onto this render. That voice is
not Megan's voice and not a clone of it. Solution tests: run_tests().
"""
import os, random
from manim import (BOLD, DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create,
                   DashedVMobject, FadeIn, FadeOut, FadeTransform, LaggedStart,
                   Line, RoundedRectangle, Scene, SurroundingRectangle, Text,
                   Triangle, VGroup, Write)

BG = "#0B1020"; PANEL = "#151D33"; PANEL_EDGE = "#2A3656"; INK = "#F4F7FF"
MUTED = "#9AA7C7"; BLUE = "#4DA3FF"; ORANGE = "#FF9F43"; GREEN = "#3DDC84"
YELLOW = "#FFD166"; RED = "#FF6B6B"; SANS = "Noto Sans"; MONO = "DejaVu Sans Mono"

def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")

def panel(w, h):
    return RoundedRectangle(corner_radius=0.18, width=w, height=h,
                            stroke_color=PANEL_EDGE, stroke_width=2,
                            fill_color=PANEL, fill_opacity=0.92)

def caption_bar(text):
    bar = RoundedRectangle(corner_radius=0.16, width=12.4, height=0.66,
                           stroke_color=PANEL_EDGE, stroke_width=1.5,
                           fill_color="#0E1528", fill_opacity=0.95)
    bar.move_to([0, -3.42, 0])
    t = txt(text, size=27)
    if t.width > 11.9:
        t.scale_to_fit_width(11.9)
    t.move_to(bar.get_center())
    return VGroup(bar, t)

def header(kicker, title):
    k = txt(kicker, size=22, color=YELLOW, weight=BOLD)
    k.to_edge(LEFT, buff=0.65).shift(UP * 3.32)
    t = txt(title, size=40, weight=BOLD)
    t.next_to(k, DOWN, buff=0.12, aligned_edge=LEFT)
    rule = Line(LEFT * 6.45, RIGHT * 6.45, color=PANEL_EDGE, stroke_width=2)
    rule.next_to(t, DOWN, buff=0.22)
    return VGroup(k, t, rule)

def code_card(lines_spec, width=11.6, height=3.9, size=24):
    card = panel(width, height).move_to([0, -0.2, 0])
    lines = VGroup()
    top_y = card.get_center()[1] + height / 2 - 0.45
    step = (height - 0.8) / max(len(lines_spec) - 1, 1)
    for k, (s, color, indent) in enumerate(lines_spec):
        line = txt(s, size=size, color=color, font=MONO)
        if line.width > width - 1.0:
            line.scale_to_fit_width(width - 1.0)
        line.move_to([0, top_y - k * step, 0])
        line.shift(RIGHT * (-(width / 2 - 0.45) + indent * 0.45 + line.width / 2))
        lines.add(line)
    return card, lines

def cost_card(title, big, note, color):
    card = panel(5.55, 2.25)
    note_t = txt(note, size=23, color=MUTED)
    if note_t.width > 5.0:
        note_t.scale_to_fit_width(5.0)
    inner = VGroup(txt(title, size=27, color=color, weight=BOLD),
                   txt(big, size=46, weight=BOLD), note_t).arrange(DOWN, buff=0.2)
    inner.move_to(card.get_center())
    return VGroup(card, inner)

def tnode(val, x, y, color=BLUE, r=0.38):
    circ = Circle(radius=r, stroke_color=color, stroke_width=3.5,
                  fill_color=color, fill_opacity=0.16)
    lab = txt(str(val), size=32 if r >= 0.36 else 27, weight=BOLD, font=MONO)
    g = VGroup(circ, lab)
    g.move_to([x, y, 0])
    lab.move_to(g.get_center())
    return g

def make_tree(pos, edges, colors=None, r=0.38):
    colors = colors or {}
    nodes = {v: tnode(v, x, y, colors.get(v, BLUE), r) for v, (x, y) in pos.items()}
    lines = {}
    for a, b in edges:
        lines[(a, b)] = Line([pos[a][0], pos[a][1], 0], [pos[b][0], pos[b][1], 0],
                             color=MUTED, stroke_width=3.5)
    return nodes, lines

def pointer(label, color):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11).rotate(3.14159)
    lab = txt(label, size=25, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)

def ring_at(x, y, color=GREEN, r=0.52):
    c = Circle(radius=r, stroke_color=color, stroke_width=5, fill_opacity=0)
    c.move_to([x, y, 0])
    return c

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def inorder(root):
    return [] if not root else inorder(root.left) + [root.val] + inorder(root.right)

def is_bst(root, lo=float("-inf"), hi=float("inf")):
    return (not root) or (lo < root.val < hi and is_bst(root.left, lo, root.val)
                          and is_bst(root.right, root.val, hi))

def bst_insert(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    elif val > root.val:
        root.right = bst_insert(root.right, val)
    return root

class BaseVideo(Scene):
    def mark(self, label):
        if os.environ.get("LC_MARK"):
            print(f"MARK {label} {self.time:.2f}", flush=True)

    def say(self, text, run_time=0.45):
        new = caption_bar(text)
        if self.caption is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self.caption, new), run_time=run_time)
        self.caption = new

    def clear(self, *groups, run_time=0.6):
        anims = [FadeOut(g, shift=UP * 0.2) for g in groups if g is not None]
        if self.caption is not None:
            anims.append(FadeOut(self.caption)); self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def title_card(self, badge_text, num_text, title_text, hook_text):
        badge = txt(badge_text, size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt(num_text, size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt(title_text, size=50, weight=BOLD)
        if title.width > 10.5:
            title.scale_to_fit_width(10.5)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt(hook_text, size=31, color=MUTED)
        if hook.width > 12.2:
            hook.scale_to_fit_width(12.2)
        hook.move_to([0, 1.38, 0])
        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        return badge, title_row, hook

    def show_tree(self, nodes, lines, run_time=1.0):
        self.play(LaggedStart(*[Create(l) for l in lines.values()],
                              lag_ratio=0.06, run_time=run_time),
                  LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in nodes.values()],
                              lag_ratio=0.06, run_time=run_time))

    def dim(self, objs, opacity=0.15):
        self.play(*[o.animate.set_opacity(opacity) for o in objs], run_time=0.6)

    def wrap_up(self, end_text, recap_text, time_note, space_big, space_note):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        tc = cost_card("TIME", "O(h)", time_note, BLUE).move_to([-2.95, 0.85, 0])
        sc = cost_card("EXTRA SPACE", space_big, space_note, ORANGE).move_to([2.95, 0.85, 0])
        self.play(FadeIn(tc, shift=UP * 0.2), run_time=0.7)
        self.say("Cost follows the height h — one root-to-leaf path.")
        self.wait(2.8)
        self.play(FadeIn(sc, shift=UP * 0.2), run_time=0.7)
        self.wait(1.6)
        warn = txt("Balanced: h ≈ log n.   Skewed (a chain): h = n — the BST advantage vanishes.",
                   size=27, color=YELLOW, weight=BOLD)
        if warn.width > 12.2:
            warn.scale_to_fit_width(12.2)
        warn.move_to([0, -0.75, 0])
        recap = txt(recap_text, size=29, color=GREEN, weight=BOLD)
        recap.move_to([0, -1.55, 0])
        self.play(FadeIn(warn, shift=UP * 0.12), run_time=0.6)
        self.say("A skewed tree is just a list: h equals n.")
        self.wait(2.6)
        self.play(FadeIn(recap, shift=UP * 0.12), run_time=0.6)
        self.wait(2.2)
        end = txt(end_text, size=30, color=MUTED).move_to([0, -2.45, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(1.8)
        self.clear(head, tc, sc, warn, recap, end, run_time=0.9)
        self.wait(0.4)

# ---------------- solution + tests ----------------
def search_bst(root, val):
    curr = root
    while curr:
        if val == curr.val:
            return curr
        curr = curr.left if val < curr.val else curr.right
    return None

def run_tests():
    def build(vals):
        r = None
        for v in vals:
            r = bst_insert(r, v)
        return r
    t = build([20, 10, 30, 5, 15, 25, 35, 13, 17])
    assert search_bst(t, 15).val == 15
    assert inorder(search_bst(t, 15)) == [13, 15, 17]      # whole subtree
    assert search_bst(t, 20) is t                          # root match
    assert search_bst(t, 16) is None                       # absent -> None
    assert search_bst(None, 1) is None                     # empty tree
    assert search_bst(build([7]), 7).val == 7              # single node hit
    assert search_bst(build([7]), 8) is None               # single node miss
    assert search_bst(build([1, 2, 3, 4, 5]), 5).val == 5  # skewed chain
    rng = random.Random(700)
    for _ in range(300):
        vals = rng.sample(range(200), rng.randint(0, 40))
        tree, model = build(vals), set(vals)
        assert inorder(tree) == sorted(model) and is_bst(tree)
        for q in [rng.randrange(200) for _ in range(20)]:
            got = search_bst(tree, q)
            assert (got is None) == (q not in model)
            if got is not None:
                assert got.val == q and is_bst(got)
    print("lc700 tests: 8 cases + 300 random BSTs vs set model OK")

POS = {20: (0, 1.45), 10: (-3, 0.45), 30: (3, 0.45), 5: (-4.5, -0.55),
       15: (-1.5, -0.55), 25: (1.5, -0.55), 35: (4.5, -0.55),
       13: (-2.3, -1.55), 17: (-0.7, -1.55)}
EDGES = [(20, 10), (20, 30), (10, 5), (10, 15), (30, 25), (30, 35),
         (15, 13), (15, 17)]

class SearchBSTVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene(); self.main_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("700. Search in a Binary Search Tree — solved.",
                     "Compare, discard half, step down. Found? Return the subtree.",
                     "one comparison per level on the search path",
                     "O(1)", "iterative: a single curr pointer, no stack")

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   EASY   •   BINARY SEARCH TREE", "700.",
            "Search in a Binary Search Tree",
            "One comparison throws away half the tree.")
        self.say("Find a value in a binary search tree — and return its whole subtree.")
        self.wait(3.0)
        self.mark("02")
        card = panel(11.9, 3.1).move_to([0, -0.55, 0])
        pos = {20: (-3.4, 0.55), 10: (-4.7, -0.35), 30: (-2.1, -0.35),
               5: (-5.4, -1.25), 15: (-4.0, -1.25), 25: (-2.8, -1.25), 35: (-1.4, -1.25)}
        nodes, lines = make_tree(pos, [(20,10),(20,30),(10,5),(10,15),(30,25),(30,35)], r=0.33)
        self.play(FadeIn(card), run_time=0.5)
        self.show_tree(nodes, lines, 0.9)
        ring = ring_at(-4.0, -1.25, GREEN, 0.45)
        ask = VGroup(txt("search for  15", size=32, color=YELLOW, weight=BOLD, font=MONO),
                     txt("→  return the node 15", size=29, color=GREEN, weight=BOLD),
                     txt("(with everything under it)", size=25, color=MUTED),
                     txt("not present?  →  return null", size=27, color=ORANGE, weight=BOLD),
                     ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        ask.move_to([2.9, -0.55, 0])
        self.play(Create(ring), FadeIn(ask, shift=LEFT * 0.15), run_time=0.8)
        self.say("Our example: find fifteen. Return that node and its subtree.")
        self.wait(3.4)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*lines.values()), ring, ask)

    def main_scene(self):
        self.mark("03")
        head = header("THE BST PROPERTY", "Left is smaller, right is bigger")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, lines = make_tree(POS, EDGES)
        left_shade = RoundedRectangle(corner_radius=0.15, width=5.6, height=3.3,
                                      stroke_width=0, fill_color=BLUE, fill_opacity=0.10)
        left_shade.move_to([-3.1, -0.55, 0])
        right_shade = RoundedRectangle(corner_radius=0.15, width=5.6, height=3.3,
                                       stroke_width=0, fill_color=ORANGE, fill_opacity=0.10)
        right_shade.move_to([3.1, -0.55, 0])
        lab_l = txt("everything here  <  20", size=26, color=BLUE, weight=BOLD).move_to([-3.1, -2.45, 0])
        lab_r = txt("everything here  >  20", size=26, color=ORANGE, weight=BOLD).move_to([3.1, -2.45, 0])
        self.play(FadeIn(left_shade), FadeIn(right_shade), run_time=0.6)
        self.show_tree(nodes, lines, 1.0)
        self.play(FadeIn(lab_l), FadeIn(lab_r), run_time=0.5)
        self.say("At every node: left subtree smaller, right subtree bigger.")
        self.wait(3.6)
        self.say("So one comparison tells us which half can hold the target.")
        self.wait(3.2)
        self.play(FadeOut(left_shade), FadeOut(right_shade),
                  FadeOut(lab_l), FadeOut(lab_r), run_time=0.5)

        target = txt("target = 15", size=30, color=YELLOW, weight=BOLD, font=MONO)
        target.move_to([4.9, 1.9, 0])
        curr = pointer("curr", YELLOW)
        curr.next_to(nodes[20], UP, buff=0.18)
        ring = ring_at(*POS[20], YELLOW)
        self.mark("04")
        self.play(FadeIn(target), FadeIn(curr, shift=DOWN * 0.12), Create(ring), run_time=0.7)
        self.say("curr starts at the root. Fifteen is less than twenty: go left.")
        self.wait(3.0)
        discard = txt("discarded", size=25, color=RED, weight=BOLD).move_to([3.0, -1.55, 0])
        self.dim([nodes[v] for v in (30, 25, 35)] +
                 [lines[e] for e in [(20,30),(30,25),(30,35)]])
        self.play(FadeIn(discard), curr.animate.next_to(nodes[10], UP, buff=0.18),
                  ring.animate.move_to([*POS[10], 0]), run_time=0.8)
        self.say("The whole right half is gone — no need to ever look there.")
        self.wait(3.2)

        self.mark("05")
        self.say("At ten: fifteen is greater, so this time go right.")
        self.wait(2.8)
        discard2 = txt("discarded", size=25, color=RED, weight=BOLD).move_to([-4.5, -1.55, 0])
        self.dim([nodes[5], lines[(10,5)]])
        self.play(FadeIn(discard2), curr.animate.next_to(nodes[15], UP, buff=0.18),
                  ring.animate.move_to([*POS[15], 0]), run_time=0.8)
        self.say("Node five and its side are discarded too. Half gone, every step.")
        self.wait(3.4)

        self.mark("06")
        self.say("Fifteen equals fifteen — found. Return this node as-is.")
        self.wait(2.8)
        sub = SurroundingRectangle(VGroup(nodes[13], nodes[15], nodes[17]),
                                   color=GREEN, buff=0.18, stroke_width=4, corner_radius=0.2)
        ret = txt("return subtree:  15 with 13 and 17", size=28, color=GREEN, weight=BOLD)
        ret.move_to([2.2, -2.5, 0])
        self.play(FadeOut(ring), Create(sub),
                  nodes[15][0].animate.set_stroke(GREEN, width=5), run_time=0.7)
        self.play(FadeIn(ret, shift=UP * 0.12), run_time=0.5)
        self.say("Thirteen and seventeen come along for free — no copying.")
        self.wait(3.4)
        self.clear(head, VGroup(*nodes.values()), VGroup(*lines.values()),
                   target, curr, discard, discard2, sub, ret)

    def edge_scene(self):
        self.mark("07")
        head = header("EDGE CASES", "Absent value, and a root match")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        pos = {20: (-3.6, 1.3), 10: (-4.9, 0.3), 30: (-2.3, 0.3),
               15: (-4.2, -0.7), 17: (-3.5, -1.7)}
        nodes, lines = make_tree(pos, [(20,10),(20,30),(10,15),(15,17)], r=0.35)
        self.show_tree(nodes, lines, 0.9)
        ask = txt("search for 16", size=29, color=YELLOW, weight=BOLD, font=MONO)
        ask.move_to([-3.6, 2.15, 0])
        self.play(FadeIn(ask), run_time=0.5)
        self.say("Searching for sixteen: left at twenty, right at ten, right at fifteen.")
        self.wait(3.4)
        curr = pointer("curr", YELLOW).next_to(nodes[17], UP, buff=0.15)
        self.play(FadeIn(curr, shift=DOWN * 0.12), run_time=0.5)
        self.say("At seventeen, sixteen goes left — but there is no left child.")
        self.wait(3.0)
        empty = DashedVMobject(Circle(radius=0.35, stroke_color=RED, stroke_width=3))
        empty.move_to([-4.2, -2.55, 0])
        null_lab = txt("null → return null", size=28, color=RED, weight=BOLD)
        null_lab.next_to(empty, RIGHT, buff=0.35)
        dash = DashedVMobject(Line([-3.5, -1.7, 0], [-4.2, -2.55, 0], color=RED, stroke_width=3))
        self.play(Create(dash), FadeIn(empty), FadeIn(null_lab), run_time=0.7)
        self.say("curr falls off the tree to null. That is the answer: not present.")
        self.wait(3.2)
        root_note = VGroup(
            txt("Root match", size=30, color=GREEN, weight=BOLD),
            txt("search for 20 → equal at once,", size=27),
            txt("return the whole tree.", size=27),
            txt("Empty tree → curr is null,", size=27, color=MUTED),
            txt("return null immediately.", size=27, color=MUTED),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        root_note.move_to([3.2, 0.2, 0])
        self.play(FadeIn(root_note, shift=LEFT * 0.15), run_time=0.7)
        self.say("And if the root matches, we return everything in one step.")
        self.wait(3.4)
        self.clear(head, VGroup(*nodes.values()), VGroup(*lines.values()),
                   ask, curr, empty, null_lab, dash, root_note)

    def code_scene(self):
        self.mark("08")
        head = header("THE SOLUTION", "A loop, one pointer, no stack")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def searchBST(root, val):", YELLOW, 0),
            ("curr = root", INK, 1),
            ("while curr:", INK, 1),
            ("if val == curr.val:", GREEN, 2),
            ("return curr          # whole subtree", GREEN, 3),
            ("curr = curr.left if val < curr.val else curr.right", ORANGE, 2),
            ("return None              # fell off the tree", RED, 1),
        ], height=3.7, size=25)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Start curr at the root and loop while curr exists.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.2, run_time=2.4))
        self.wait(2.0)
        box = SurroundingRectangle(VGroup(lines[3], lines[4]), color=GREEN,
                                   buff=0.1, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Equal? Return curr — its children ride along untouched.")
        self.wait(3.4)
        self.mark("09")
        box2 = SurroundingRectangle(lines[5], color=ORANGE, buff=0.1,
                                    stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Otherwise step left if smaller, right if bigger. One line does both.")
        self.wait(3.6)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Loop ends only at null — the value was never in the tree.")
        self.wait(3.2)
        self.clear(head, card, lines)
