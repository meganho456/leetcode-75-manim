"""
443. String Compression -- LeetCode 75 Manim series, Batch 1.

Render a draft (720p) from the folder containing this file:
    manim -qm 09-lc443_string_compression.py StringCompressionVideo

Render the final at 1080p, 30 fps:
    manim -qh --frame_rate 30 09-lc443_string_compression.py StringCompressionVideo

No LaTeX and no voiceover/TTS dependency: English narration is shown as
on-screen captions, so this renders anywhere Manim 0.19.1 + FFmpeg are
installed (Windows included). A placeholder-voice version is muxed
separately; see lc443_narration_script.md for the segment manifest.
"""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    PI,
    RIGHT,
    UP,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    FadeTransform,
    LaggedStart,
    Line,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)

BG = "#0B1020"
PANEL = "#151D33"
PANEL_EDGE = "#2A3656"
INK = "#F4F7FF"
MUTED = "#9AA7C7"
BLUE = "#4DA3FF"    # read pointer / input
ORANGE = "#FF9F43"  # write pointer
GREEN = "#3DDC84"   # written result
YELLOW = "#FFD166"  # accent / highlight

SANS = "Noto Sans"
MONO = "DejaVu Sans Mono"
CHIP = 0.68
STEP = 0.82


def txt(s, size=30, color=INK, weight=None, font=SANS):
    return Text(s, font=font, font_size=size, color=color,
                weight=weight if weight else "NORMAL")


def chip(char, color, size=CHIP):
    box = RoundedRectangle(
        corner_radius=0.12, width=size, height=size,
        stroke_color=color, stroke_width=3,
        fill_color=color, fill_opacity=0.16,
    )
    letter = txt(char, size=int(38 * size / 0.78), weight=BOLD)
    letter.move_to(box.get_center())
    return VGroup(box, letter)


def panel(width, height):
    return RoundedRectangle(
        corner_radius=0.18, width=width, height=height,
        stroke_color=PANEL_EDGE, stroke_width=2,
        fill_color=PANEL, fill_opacity=0.92,
    )


def caption_bar(text):
    bar = RoundedRectangle(
        corner_radius=0.16, width=12.4, height=0.66,
        stroke_color=PANEL_EDGE, stroke_width=1.5,
        fill_color="#0E1528", fill_opacity=0.95,
    )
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


def pointer(label, color, flip=False):
    tri = Triangle(color=color, fill_color=color, fill_opacity=1,
                   stroke_width=0).scale(0.11)
    if flip:
        tri.rotate(PI)
    lab = txt(label, size=26, color=color, weight=BOLD, font=MONO)
    lab.next_to(tri, RIGHT, buff=0.1)
    return VGroup(tri, lab)


class StringCompressionVideo(Scene):
    # -- timing bookkeeping: every play/wait passes an explicit duration,
    #    so caption timestamps print accurately for narration syncing.
    def play(self, *args, **kwargs):
        self._clock = getattr(self, "_clock", 0.0) + kwargs.get("run_time", 1.0)
        super().play(*args, **kwargs)

    def wait(self, duration=1.0, **kwargs):
        self._clock = getattr(self, "_clock", 0.0) + duration
        super().wait(duration, **kwargs)

    def construct(self):
        self.camera.background_color = BG
        self.caption = None
        self._clock = 0.0

        self.title_scene()
        self.intuition_and_main()
        self.edge_scene()
        self.code_scene()
        self.complexity_scene()
        print(f"TOTAL t={self._clock:.2f}")

    # -- helpers ---------------------------------------------------------
    def say(self, text, run_time=0.45):
        print(f"CAPTION t={self._clock:.2f} rt={getattr(self.renderer, 'time', -1):.2f} {text}")
        new = caption_bar(text)
        if self.caption is None:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self.caption, new), run_time=run_time)
        self.caption = new

    def clear(self, *groups, run_time=0.6):
        anims = [FadeOut(g, shift=UP * 0.2) for g in groups if g is not None]
        if self.caption is not None:
            anims.append(FadeOut(self.caption))
            self.caption = None
        if anims:
            self.play(*anims, run_time=run_time)

    def array_row(self, values, y, color=BLUE, size=CHIP, step=STEP):
        chips = VGroup()
        x0 = -(len(values) - 1) * step / 2
        for k, v in enumerate(values):
            c = chip(str(v), color, size)
            c.move_to([x0 + k * step, y, 0])
            chips.add(c)
        return chips

    # -- (1) title / hook / problem --------------------------------------
    def title_scene(self):
        badge = txt("LEETCODE 75   •   MEDIUM   •   ARRAY / STRING",
                    size=23, color=YELLOW, weight=BOLD)
        badge.move_to([0, 2.95, 0])
        num = txt("443.", size=40, color=YELLOW, weight=BOLD, font=MONO)
        title = txt("String Compression", size=58, weight=BOLD)
        title_row = VGroup(num, title).arrange(RIGHT, buff=0.35)
        title_row.move_to([0, 2.15, 0])
        hook = txt("Squeeze repeated letters into letter + count — in place.",
                   size=31, color=MUTED)
        hook.move_to([0, 1.38, 0])

        card = panel(11.6, 2.15).move_to([0, -0.05, 0])
        chars = VGroup(*[chip(c, BLUE, 0.58) for c in "aabcccccaaa"]).arrange(
            RIGHT, buff=0.09)
        res = VGroup(*[chip(c, GREEN, 0.58) for c in "a2bc5a3"]).arrange(
            RIGHT, buff=0.09)
        arrow = Arrow(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, buff=0,
                      stroke_width=6)
        example = VGroup(chars, arrow, res).arrange(RIGHT, buff=0.35)
        example.move_to(card.get_center() + UP * 0.28)
        labels = VGroup(
            txt('chars = ["a","a","b","c",…]', size=23, color=BLUE, font=MONO),
            txt("prefix a2bc5a3, return 7", size=23, color=GREEN, font=MONO),
        ).arrange(RIGHT, buff=1.3)
        labels.move_to(card.get_center() + DOWN * 0.62)

        self.play(FadeIn(badge, shift=DOWN * 0.2), run_time=0.6)
        self.play(Write(title_row), run_time=1.1)
        self.play(FadeIn(hook, shift=UP * 0.15), run_time=0.6)
        self.say("Compress runs of the same letter — inside the same array.")
        self.wait(2.2)
        self.play(FadeIn(card), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chars],
                        lag_ratio=0.08, run_time=0.9),
            FadeIn(arrow), run_time=0.9,
        )
        self.play(
            LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in res],
                        lag_ratio=0.12, run_time=0.8),
            FadeIn(labels, shift=UP * 0.1), run_time=0.8,
        )
        self.say("a a b c c c c c a a a  →  a2bc5a3, return 7.")
        self.wait(3.4)

        problem = VGroup(
            txt("The rule", size=30, color=YELLOW, weight=BOLD),
            txt("Each run becomes its letter, plus its length if above 1.",
                size=29),
            txt("Rewrite the same array; return the new length.",
                size=29),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        problem.move_to([-0.4, -2.08, 0])
        self.play(FadeIn(problem, shift=UP * 0.2), run_time=0.8)
        self.say("A lone letter gets no count. No second array allowed.")
        self.wait(3.6)
        self.clear(badge, title_row, hook, card, example, labels, problem)

    # -- (2) intuition + (3) main animation ------------------------------
    def intuition_and_main(self):
        head = header("THE IDEA", "Read runs, write back into the same array")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        values = list("aabcccccaaa")
        y = 1.25
        chips = self.array_row(values, y)
        lab = txt("chars", size=28, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.35)
        self.play(FadeIn(lab, shift=RIGHT * 0.2),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.07, run_time=0.9),
                  run_time=0.9)
        self.say("read finds each run; write rewrites the same array.")
        self.wait(1.6)

        read_ptr = pointer("read", BLUE, flip=True)
        read_ptr.next_to(chips[0], UP, buff=0.14)
        read_ptr.shift(LEFT * 0.55)
        write_ptr = pointer("write", ORANGE)
        write_ptr.next_to(chips[0], DOWN, buff=0.14)
        write_ptr.shift(LEFT * 0.55)
        self.play(FadeIn(read_ptr, shift=DOWN * 0.15),
                  FadeIn(write_ptr, shift=UP * 0.15), run_time=0.6)
        self.say("write never passes read, so unread letters stay safe.")
        self.wait(2.8)

        status = txt("scan the first run…", size=28, color=MUTED,
                      weight=BOLD, font=MONO)
        status.move_to([0, -0.75, 0])
        self.play(FadeIn(status), run_time=0.5)

        state = {"write": 0}

        def set_status(text, color=INK):
            nonlocal status
            new = txt(text, size=28, color=color, weight=BOLD, font=MONO)
            new.move_to([0, -0.75, 0])
            self.play(FadeTransform(status, new), run_time=0.4)
            status = new

        def move_ptr(ptr, idx, above):
            target = chips[idx].get_center() + (
                UP * 0.72 if above else DOWN * 0.72) + LEFT * 0.0
            # keep label from colliding with neighbours: anchor triangle
            # under/over the chip centre, label extends right
            shift = target - ptr[0].get_center()
            self.play(ptr.animate.shift(shift), run_time=0.5)

        def write_at(char, source_center):
            """Fly a green copy into the write slot, morphing the old chip."""
            pos = state["write"]
            flying = chip(char, GREEN, 0.58)
            flying.move_to(source_center)
            self.add(flying)
            new_chip = chip(char, GREEN)
            new_chip.move_to(chips[pos].get_center())
            self.play(flying.animate.move_to(chips[pos].get_center()),
                      run_time=0.65, path_arc=0.45)
            self.play(FadeOut(flying, scale=0.7),
                      FadeTransform(chips[pos], new_chip), run_time=0.4)
            chips[pos] = new_chip
            chips.submobjects[pos] = new_chip
            state["write"] = pos + 1
            move_ptr(write_ptr, min(state["write"], len(chips) - 1),
                     above=False)

        def do_run(start, end, caption, status_text):
            """Ring chips[start:end], then write char (+count) at write."""
            run = VGroup(*[chips[i] for i in range(start, end)])
            ring = SurroundingRectangle(
                run, color=YELLOW, buff=0.09, stroke_width=4,
                corner_radius=0.16)
            self.say(caption)
            self.play(Create(ring), run_time=0.45)
            set_status(status_text)
            self.wait(0.9)
            char = values[start]
            count = end - start
            src = run.get_center() + UP * 0.55
            write_at(char, src)
            if count > 1:
                for d in str(count):
                    write_at(d, src)
            self.play(FadeOut(ring), run_time=0.35)
            # advance read past the run
            if end < len(chips):
                move_ptr(read_ptr, end, above=True)
            self.wait(0.7)

        do_run(0, 2, "Run of a, length 2: write a, then 2.",
               "run: a ×2  →  write a, 2")
        do_run(2, 3, "A single b: write just b, no count.",
               "run: b ×1  →  write b")
        do_run(3, 8, "Five c's: write c, then 5. write trails read.",
               "run: c ×5  →  write c, 5")
        do_run(8, 11, "Last run, three a's: write a, then 3.",
               "run: a ×3  →  write a, 3")

        # final prefix + greyed tail
        self.play(FadeOut(read_ptr), run_time=0.4)
        prefix = VGroup(*[chips[i] for i in range(7)])
        tail = VGroup(*[chips[i] for i in range(7, 11)])
        ring = SurroundingRectangle(
            prefix, color=GREEN, buff=0.1, stroke_width=4,
            corner_radius=0.16)
        self.play(Create(ring),
                  tail.animate.set_opacity(0.28), run_time=0.7)
        set_status("chars[:7] = a2bc5a3    return 7", color=GREEN)
        self.say("First 7 slots are the answer; the tail is ignored.")
        self.wait(3.6)
        self.clear(head, lab, chips, write_ptr, status, ring)

    # -- (4) edge case: count >= 10 ---------------------------------------
    def edge_scene(self):
        head = header("EDGE CASE", "Counts can reach double digits")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        values = ["a"] * 12
        y = 1.25
        chips = self.array_row(values, y, size=0.62, step=0.76)
        lab = txt("chars", size=28, color=BLUE, weight=BOLD, font=MONO)
        lab.next_to(chips, LEFT, buff=0.35)
        self.play(FadeIn(lab, shift=RIGHT * 0.2),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips],
                              lag_ratio=0.06, run_time=0.9),
                  run_time=0.9)
        self.say("Twelve a's in a row. One run, length 12.")
        self.wait(1.6)

        read_ptr = pointer("read", BLUE, flip=True)
        read_ptr.next_to(chips[0], UP, buff=0.14)
        write_ptr = pointer("write", ORANGE)
        write_ptr.next_to(chips[0], DOWN, buff=0.14)
        self.play(FadeIn(read_ptr, shift=DOWN * 0.15),
                  FadeIn(write_ptr, shift=UP * 0.15), run_time=0.5)

        ring = SurroundingRectangle(
            chips, color=YELLOW, buff=0.1, stroke_width=4,
            corner_radius=0.16)
        self.play(Create(ring), run_time=0.5)
        # read sweeps across the whole run
        shift = (chips[11].get_center() + UP * 0.72) - read_ptr[0].get_center()
        self.play(read_ptr.animate.shift(shift), run_time=1.6)
        status = txt("run: a ×12  →  write a, 1, 2", size=28, weight=BOLD,
                     font=MONO)
        status.move_to([0, -0.75, 0])
        self.play(FadeIn(status, shift=UP * 0.15), run_time=0.5)
        self.say("Write a, then the count digit by digit: 1, then 2.")
        self.wait(1.2)

        for pos, char in enumerate("a12"):
            flying = chip(char, GREEN, 0.55)
            flying.move_to(chips.get_center() + UP * 0.85)
            self.add(flying)
            new_chip = chip(char, GREEN, 0.62)
            new_chip.move_to(chips[pos].get_center())
            self.play(flying.animate.move_to(chips[pos].get_center()),
                      run_time=0.65, path_arc=0.45)
            self.play(FadeOut(flying, scale=0.7),
                      FadeTransform(chips[pos], new_chip), run_time=0.4)
            chips[pos] = new_chip
            chips.submobjects[pos] = new_chip
            if pos < 2:
                shift = (chips[pos + 1].get_center() + DOWN * 0.72
                         ) - write_ptr[0].get_center()
                self.play(write_ptr.animate.shift(shift), run_time=0.45)
            self.wait(0.35)

        self.play(FadeOut(ring), FadeOut(read_ptr), run_time=0.4)
        prefix = VGroup(*[chips[i] for i in range(3)])
        tail = VGroup(*[chips[i] for i in range(3, 12)])
        green_ring = SurroundingRectangle(
            prefix, color=GREEN, buff=0.1, stroke_width=4,
            corner_radius=0.16)
        verdict = txt("chars[:3] = a12    return 3", size=28, color=GREEN,
                      weight=BOLD, font=MONO)
        verdict.move_to([0, -0.75, 0])
        self.play(Create(green_ring), tail.animate.set_opacity(0.28),
                  FadeTransform(status, verdict), run_time=0.7)
        self.say("Each digit gets its own slot. Return 3.")
        self.wait(3.2)
        self.clear(head, lab, chips, write_ptr, verdict, green_ring)

    # -- (5) code ----------------------------------------------------------
    def code_scene(self):
        head = header("THE SOLUTION", "Read/write pointers in Python")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        card = panel(12.3, 4.4).move_to([0, -0.1, 0])
        lines_spec = [
            ("def compress(chars):", YELLOW, 0),
            ("read = write = 0", INK, 1),
            ("while read < len(chars):", INK, 1),
            ("ch = chars[read]", BLUE, 2),
            ("count = 0", BLUE, 2),
            ("while read < len(chars) and chars[read] == ch:", BLUE, 2),
            ("read += 1; count += 1", BLUE, 3),
            ("chars[write] = ch; write += 1", ORANGE, 2),
            ("if count > 1:", GREEN, 2),
            ("for d in str(count):", GREEN, 3),
            ("chars[write] = d; write += 1", GREEN, 4),
            ("return write", INK, 1),
        ]
        lines = VGroup()
        top_y = card.get_center()[1] + 1.95
        for k, (s, color, indent) in enumerate(lines_spec):
            line = txt(s, size=24, color=color, font=MONO)
            line.move_to([0, top_y - k * 0.34, 0])
            line.shift(RIGHT * (-5.15 + indent * 0.5 + line.width / 2))
            lines.add(line)
        self.play(FadeIn(card), run_time=0.5)
        self.say("An inner loop measures each run; write stores it back.")
        self.play(
            LaggedStart(*[FadeIn(l, shift=RIGHT * 0.15) for l in lines],
                        lag_ratio=0.16, run_time=2.0),
            run_time=2.0,
        )
        self.wait(1.6)

        run_ring = SurroundingRectangle(
            VGroup(lines[5], lines[6]), color=BLUE, buff=0.12,
            stroke_width=3.5, corner_radius=0.1)
        self.play(Create(run_ring), run_time=0.55)
        self.say("The inner while walks read across one whole run.")
        self.wait(3.0)

        digit_ring = SurroundingRectangle(
            VGroup(lines[8], lines[10]), color=GREEN, buff=0.12,
            stroke_width=3.5, corner_radius=0.1)
        self.play(FadeTransform(run_ring, digit_ring), run_time=0.55)
        self.say("str(count) splits 12 into '1', '2' — one slot each.")
        self.wait(3.2)
        self.play(FadeOut(digit_ring), run_time=0.4)
        self.say("Return write: that is the compressed length.")
        self.wait(3.0)
        self.clear(head, card, lines)

    # -- (6) complexity + recap ------------------------------------------
    def complexity_scene(self):
        head = header("WRAP-UP", "Cost and the pattern to remember")
        self.play(FadeIn(head, shift=DOWN * 0.15), run_time=0.6)

        def cost_card(title, big, note, color):
            card = panel(5.55, 2.25)
            t = txt(title, size=27, color=color, weight=BOLD)
            b = txt(big, size=46, weight=BOLD)
            n = txt(note, size=23, color=MUTED)
            inner = VGroup(t, b, n).arrange(DOWN, buff=0.2)
            inner.move_to(card.get_center())
            return VGroup(card, inner)

        time_card = cost_card("TIME", "O(n)",
                              "each character read once", BLUE)
        time_card.move_to([-2.95, 0.85, 0])
        space_card = cost_card("EXTRA SPACE", "O(1)",
                               "rewritten in place, no new array", ORANGE)
        space_card.move_to([2.95, 0.85, 0])
        self.play(FadeIn(time_card, shift=UP * 0.2), run_time=0.7)
        self.say("One pass, in place: O(n) time, O(1) extra space.")
        self.wait(1.8)
        self.play(FadeIn(space_card, shift=UP * 0.2), run_time=0.7)
        self.wait(1.8)

        pattern = VGroup(
            *[chip(c, GREEN, 0.62) for c in "a2bc5a3"]
        ).arrange(RIGHT, buff=0.11)
        recap = txt("Read runs, write char plus count, return the write "
                    "position.",
                    size=27, color=GREEN, weight=BOLD)
        if recap.width > 7.6:
            recap.scale_to_fit_width(7.6)
        recap.next_to(pattern, RIGHT, buff=0.5)
        VGroup(pattern, recap).move_to([0, -1.35, 0])
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in pattern],
                        lag_ratio=0.1, run_time=0.8),
            FadeIn(recap, shift=LEFT * 0.15), run_time=0.8,
        )
        self.say("Read runs, write char plus count, return the write "
                 "position.")
        self.wait(3.6)

        end = txt("443. String Compression — solved.",
                  size=30, color=MUTED)
        end.move_to([0, -2.35, 0])
        self.play(FadeIn(end, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)
        self.clear(head, time_card, space_card, pattern, recap, end,
                   run_time=0.9)
        self.wait(0.4)
