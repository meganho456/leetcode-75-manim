"""
450. Delete Node in a BST -- LeetCode 75, Batch 4 (BST), seq 42.

Render a draft (720p) from the folder containing this file:
    manim -qm 42-lc450_delete_node_in_bst.py DeleteNodeBSTVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 42-lc450_delete_node_in_bst.py DeleteNodeBSTVideo

On Windows, run those exact commands in a normal PowerShell window from the
folder that contains this file, with Manim 0.19.1 and FFmpeg installed.

No LaTeX and no voiceover/TTS in the scene itself: English narration is shown
as on-screen captions, so this renders anywhere Manim + FFmpeg are installed.
The voiced final muxes the generic synthetic (Kokoro af_heart) narration
segments listed in lc450_narration_script.md onto this render. That voice is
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
def delete_node(root, key):
    if not root:
        return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        succ = root.right
        while succ.left:
            succ = succ.left
        root.val = succ.val
        root.right = delete_node(root.right, succ.val)
    return root

def run_tests():
    def build(vals):
        r = None
        for v in vals:
            r = bst_insert(r, v)
        return r
    base = [20, 10, 30, 5, 15, 25, 35]
    assert inorder(delete_node(build(base), 5)) == [10, 15, 20, 25, 30, 35]   # leaf
    assert inorder(delete_node(build([20,10,30,35]), 30)) == [10, 20, 35]    # one child
    assert inorder(delete_node(build([20,10,30,15]), 10)) == [15, 20, 30]    # one child L
    t = delete_node(build(base), 20)                                          # two children, root
    assert inorder(t) == [5, 10, 15, 25, 30, 35] and t.val == 25 and is_bst(t)
    t = delete_node(build([20, 10, 30]), 20)                                  # successor = direct right child
    assert inorder(t) == [10, 30] and t.val == 30 and is_bst(t)
    assert inorder(delete_node(build(base), 99)) == sorted(base)              # absent unchanged
    assert delete_node(None, 1) is None                                       # empty
    assert delete_node(build([7]), 7) is None                                 # single node
    assert inorder(delete_node(build([1,2,3,4]), 1)) == [2, 3, 4]             # skewed root
    rng = random.Random(450)
    for _ in range(400):
        vals = rng.sample(range(200), rng.randint(0, 40))
        tree, model = build(vals), set(vals)
        for _ in range(25):
            q = rng.randrange(200)
            if rng.random() < 0.5:
                tree = delete_node(tree, q); model.discard(q)
            else:
                tree = bst_insert(tree, q); model.add(q)
            assert inorder(tree) == sorted(model) and is_bst(tree)
    print("lc450 tests: 9 cases + 400 random insert/delete vs set model OK")

POS = {20: (0, 1.45), 10: (-3, 0.45), 30: (3, 0.45), 5: (-4.5, -0.55),
       15: (-1.5, -0.55), 25: (1.5, -0.55), 35: (4.5, -0.55)}
EDGES = [(20,10),(20,30),(10,5),(10,15),(30,25),(30,35)]

class DeleteNodeBSTVideo(BaseVideo):
    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self.title_scene(); self.search_scene(); self.case2_scene()
        self.case3_scene(); self.edge_scene(); self.code_scene()
        self.mark("10")
        self.wrap_up("450. Delete Node in a BST — solved.",
                     "Leaf: snip. One child: splice. Two: successor copy, then delete it.",
                     "search path plus successor walk, both O(h)",
                     "O(h)", "recursion stack follows the search path")

    def title_scene(self):
        self.mark("01")
        badge, title_row, hook = self.title_card(
            "LEETCODE 75   •   MEDIUM   •   BINARY SEARCH TREE", "450.",
            "Delete Node in a BST",
            "Removing a node is easy. Keeping the order is the puzzle.")
        self.say("Delete a key from a binary search tree, and keep it a valid BST.")
        self.wait(3.2)
        self.mark("02")
        card = panel(11.9, 3.1).move_to([0, -0.55, 0])
        pos = {20: (-3.4, 0.55), 10: (-4.7, -0.35), 30: (-2.1, -0.35),
               5: (-5.4, -1.25), 15: (-4.0, -1.25), 25: (-2.8, -1.25), 35: (-1.4, -1.25)}
        nodes, lines = make_tree(pos, EDGES, r=0.33)
        self.play(FadeIn(card), run_time=0.5)
        self.show_tree(nodes, lines, 0.9)
        ring = ring_at(-3.4, 0.55, RED, 0.45)
        ask = VGroup(txt("delete  20  (the root!)", size=31, color=YELLOW, weight=BOLD, font=MONO),
                     txt("→  return the new root", size=29, color=GREEN, weight=BOLD),
                     txt("inorder must stay sorted:", size=25, color=MUTED),
                     txt("5 10 15 25 30 35", size=28, color=GREEN, weight=BOLD, font=MONO),
                     ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        ask.move_to([2.9, -0.55, 0])
        self.play(Create(ring), FadeIn(ask, shift=LEFT * 0.15), run_time=0.8)
        self.say("Our example deletes the root itself. Three cases will cover everything.")
        self.wait(3.8)
        self.clear(badge, title_row, hook, card, VGroup(*nodes.values()),
                   VGroup(*lines.values()), ring, ask)

    def search_scene(self):
        # BST property + search, ending in Case 1 (leaf).
        self.mark("03")
        head = header("STEP 1 — FIND IT", "Left smaller, right bigger: search first")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, lines = make_tree(POS, EDGES)
        left_shade = RoundedRectangle(corner_radius=0.15, width=5.6, height=2.5,
                                      stroke_width=0, fill_color=BLUE, fill_opacity=0.10)
        left_shade.move_to([-3.1, -0.05, 0])
        right_shade = RoundedRectangle(corner_radius=0.15, width=5.6, height=2.5,
                                       stroke_width=0, fill_color=ORANGE, fill_opacity=0.10)
        right_shade.move_to([3.1, -0.05, 0])
        lab_l = txt("< 20", size=26, color=BLUE, weight=BOLD).move_to([-3.1, -1.65, 0])
        lab_r = txt("> 20", size=26, color=ORANGE, weight=BOLD).move_to([3.1, -1.65, 0])
        self.play(FadeIn(left_shade), FadeIn(right_shade), run_time=0.5)
        self.show_tree(nodes, lines, 1.0)
        self.play(FadeIn(lab_l), FadeIn(lab_r), run_time=0.5)
        self.say("Same BST rule: left of twenty is smaller, right is bigger.")
        self.wait(3.4)
        target = txt("delete 5", size=30, color=YELLOW, weight=BOLD, font=MONO).move_to([4.9, 1.9, 0])
        curr = pointer("curr", YELLOW).next_to(nodes[20], UP, buff=0.18)
        ring = ring_at(*POS[20], YELLOW)
        self.play(FadeOut(left_shade), FadeOut(right_shade), FadeOut(lab_l), FadeOut(lab_r),
                  FadeIn(target), FadeIn(curr, shift=DOWN * 0.12), Create(ring), run_time=0.7)
        self.say("To delete five, search: five is less than twenty, go left.")
        self.wait(3.2)
        self.play(curr.animate.next_to(nodes[10], UP, buff=0.18),
                  ring.animate.move_to([*POS[10], 0]), run_time=0.7)
        self.say("Five is less than ten, go left again. Found it — a leaf.")
        self.wait(3.0)
        self.play(curr.animate.next_to(nodes[5], UP, buff=0.18),
                  ring.animate.move_to([*POS[5], 0]), run_time=0.7)
        self.wait(1.2)

        self.mark("04")
        case = txt("CASE 1 · LEAF — just snip it off", size=30, color=GREEN, weight=BOLD)
        case.move_to([0, -1.75, 0])
        self.play(FadeIn(case, shift=UP * 0.12), run_time=0.5)
        self.say("Case one: a leaf has no children. Snip it; nothing else moves.")
        self.wait(3.0)
        self.play(FadeOut(nodes[5], shift=DOWN * 0.3), FadeOut(lines[(10,5)]),
                  FadeOut(ring), FadeOut(curr), run_time=0.8)
        done = txt("inorder: 10 15 20 25 30 35  ✓ still sorted", size=28,
                   color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.45, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.5)
        self.say("Parent ten now points to null there. Order untouched.")
        self.wait(3.4)
        rest = [v for v in nodes if v != 5]
        self.clear(head, VGroup(*[nodes[v] for v in rest]),
                   VGroup(*[lines[e] for e in lines if e != (10,5)]),
                   target, case, done)

    def case2_scene(self):
        self.mark("05")
        head = header("CASE 2 — ONE CHILD", "Splice: the child takes its place")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        pos = {20: (-1.2, 1.45), 10: (-3.6, 0.45), 30: (1.2, 0.45), 35: (2.6, -0.55)}
        nodes, lines = make_tree(pos, [(20,10),(20,30),(30,35)])
        self.show_tree(nodes, lines, 1.0)
        target = txt("delete 30", size=30, color=YELLOW, weight=BOLD, font=MONO).move_to([4.6, 1.9, 0])
        ring = ring_at(*pos[30], RED)
        note = txt("30 has only a right child: 35", size=28, color=MUTED).move_to([0, -1.7, 0])
        self.play(FadeIn(target), Create(ring), FadeIn(note), run_time=0.7)
        self.say("Case two: delete thirty, which has just one child, thirty-five.")
        self.wait(3.6)
        self.say("Splice it out: twenty adopts thirty-five directly.")
        self.wait(2.6)
        new_edge = Line([pos[20][0], pos[20][1], 0], [pos[30][0], pos[30][1], 0],
                        color=GREEN, stroke_width=4)
        self.play(FadeOut(nodes[30], shift=UP * 0.3), FadeOut(lines[(20,30)]),
                  FadeOut(lines[(30,35)]), FadeOut(ring), run_time=0.8)
        self.play(nodes[35].animate.move_to([*pos[30], 0]), Create(new_edge), run_time=0.9)
        done = txt("inorder: 10 20 35  ✓    (35 > 20, so it belongs on the right)",
                   size=27, color=GREEN, weight=BOLD).move_to([0, -2.45, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.5)
        self.say("Thirty-five slides up into the gap. Still bigger than twenty: valid.")
        self.wait(3.8)
        self.clear(head, VGroup(nodes[20], nodes[10], nodes[35]),
                   VGroup(lines[(20,10)], new_edge), target, note, done)

    def case3_scene(self):
        self.mark("06")
        head = header("CASE 3 — TWO CHILDREN", "Borrow the successor's value")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        nodes, lines = make_tree(POS, EDGES)
        self.show_tree(nodes, lines, 1.0)
        target = txt("delete 20", size=30, color=YELLOW, weight=BOLD, font=MONO).move_to([4.9, 1.9, 0])
        ring = ring_at(*POS[20], RED)
        self.play(FadeIn(target), Create(ring), run_time=0.6)
        self.say("Case three, the hard one: twenty has two children. Neither can just slide up.")
        self.wait(4.0)
        succ_note = txt("successor = smallest value in the right subtree",
                        size=28, color=YELLOW, weight=BOLD).move_to([0, -1.75, 0])
        self.play(FadeIn(succ_note, shift=UP * 0.12), run_time=0.5)
        self.say("Use the successor: the smallest value in the right subtree.")
        self.wait(3.2)
        walk = pointer("succ", ORANGE).next_to(nodes[30], UP, buff=0.18)
        sring = ring_at(*POS[30], ORANGE)
        self.play(FadeIn(walk, shift=DOWN * 0.12), Create(sring), run_time=0.6)
        self.say("Start at the right child, thirty, then keep going left.")
        self.wait(3.2)
        self.play(walk.animate.next_to(nodes[25], UP, buff=0.18),
                  sring.animate.move_to([*POS[25], 0]), run_time=0.8)
        self.say("Twenty-five has no left child. That is the successor.")
        self.wait(3.4)

        self.mark("07")
        self.say("Copy twenty-five into the root. The shape does not change yet.")
        self.wait(2.8)
        flying = txt("25", size=34, color=ORANGE, weight=BOLD, font=MONO)
        flying.move_to([*POS[25], 0])
        self.play(FadeIn(flying), run_time=0.3)
        self.play(flying.animate.move_to([*POS[20], 0]), run_time=1.0)
        new_lab = txt("25", size=32, weight=BOLD, font=MONO).move_to([*POS[20], 0])
        self.play(FadeOut(nodes[20][1]), FadeOut(flying), FadeIn(new_lab),
                  nodes[20][0].animate.set_stroke(GREEN, width=5), FadeOut(ring),
                  run_time=0.6)
        nodes[20] = VGroup(nodes[20][0], new_lab)
        self.say("Now delete the original twenty-five — it is a leaf, case one again.")
        self.wait(3.4)
        self.play(FadeOut(nodes[25], shift=DOWN * 0.3), FadeOut(lines[(30,25)]),
                  FadeOut(sring), FadeOut(walk), run_time=0.8)
        done = txt("inorder: 5 10 15 25 30 35  ✓   new root = 25", size=28,
                   color=GREEN, weight=BOLD, font=MONO).move_to([0, -2.45, 0])
        self.play(FadeIn(done, shift=UP * 0.12), run_time=0.5)
        self.say("Two children became a copy plus an easy deletion. Order preserved.")
        self.wait(4.0)
        rest = [v for v in nodes if v != 25]
        self.clear(head, VGroup(*[nodes[v] for v in rest]),
                   VGroup(*[lines[e] for e in lines if e != (30,25)]),
                   target, succ_note, done)

    def edge_scene(self):
        self.mark("08")
        head = header("EDGE CASES", "Absent key, root, direct successor")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        rows = VGroup(
            txt("Delete 99 (absent):  search falls off the tree,", size=28),
            txt("every node returns itself — tree unchanged.", size=28, color=MUTED),
            txt("Delete the root:  fine — return the new root", size=28),
            txt("(that was case 3; the caller must use the return value).", size=28, color=MUTED),
            txt("Successor is the direct right child:", size=28),
            txt("right child has no left child, so the walk stops at once.", size=28, color=MUTED),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        rows.move_to([-1.7, 0.1, 0])
        pos = {20: (4.3, 1.2), 10: (3.3, 0.25), 30: (5.3, 0.25)}
        nodes, lines = make_tree(pos, [(20,10),(20,30)], r=0.34)
        mini_lab = txt("delete 20 → succ = 30", size=24, color=ORANGE, weight=BOLD, font=MONO)
        mini_lab.move_to([4.3, -0.85, 0])
        sring = ring_at(5.3, 0.25, ORANGE, 0.46)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.12) for r in rows],
                              lag_ratio=0.25, run_time=2.2))
        self.say("Deleting an absent key changes nothing; the search just falls off.")
        self.wait(3.4)
        self.show_tree(nodes, lines, 0.7)
        self.play(FadeIn(mini_lab), Create(sring), run_time=0.5)
        self.say("If the right child has no left child, it is the successor immediately.")
        self.wait(3.8)
        self.clear(head, rows, VGroup(*nodes.values()), VGroup(*lines.values()),
                   mini_lab, sring)

    def code_scene(self):
        self.mark("09")
        head = header("THE SOLUTION", "Recursion returns the new subtree root")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)
        card, lines = code_card([
            ("def deleteNode(root, key):", YELLOW, 0),
            ("if not root: return None", MUTED, 1),
            ("if key < root.val:", BLUE, 1),
            ("root.left = deleteNode(root.left, key)", BLUE, 2),
            ("elif key > root.val:", ORANGE, 1),
            ("root.right = deleteNode(root.right, key)", ORANGE, 2),
            ("else:  # found it", RED, 1),
            ("if not root.left: return root.right   # splice", GREEN, 2),
            ("if not root.right: return root.left   # splice", GREEN, 2),
            ("succ = root.right", YELLOW, 2),
            ("while succ.left: succ = succ.left", YELLOW, 2),
            ("root.val = succ.val                  # copy", YELLOW, 2),
            ("root.right = deleteNode(root.right, succ.val)", GREEN, 2),
            ("return root", INK, 1),
        ], height=4.55, size=22)
        self.play(FadeIn(card), run_time=0.5)
        self.say("Recurse toward the key, reattaching each child on the way back.")
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                              lag_ratio=0.14, run_time=2.6))
        self.wait(2.2)
        box = SurroundingRectangle(VGroup(lines[7], lines[8]), color=GREEN,
                                   buff=0.08, stroke_width=3.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.55)
        self.say("Missing a child? Return the other one — leaf and splice in two lines.")
        self.wait(4.0)
        box2 = SurroundingRectangle(VGroup(lines[9], lines[10], lines[11], lines[12]),
                                    color=YELLOW, buff=0.08, stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(box, box2), run_time=0.55)
        self.say("Two children: walk left to the successor, copy it, delete the original.")
        self.wait(4.2)
        self.play(FadeOut(box2), run_time=0.4)
        self.say("Always return root — the parent, or the caller, reattaches it.")
        self.wait(3.6)
        self.clear(head, card, lines)
