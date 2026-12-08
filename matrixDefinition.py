from manim import *


class IntroToMatrices(Scene):
    def heading(self, text):
        return Text(text, font_size=36, color=BLUE).to_edge(UP, buff=0.5)

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects])

    def matrix(self, rows):
        return Matrix(rows, h_buff=1.6, v_buff=1.0, element_alignment_corner=ORIGIN)

    def general(self):
        return self.matrix([[f"a_{{{i}{j}}}" for j in range(1, 4)] for i in range(1, 4)])

    def construct(self):
        # 1. Title
        title = Text("1. Introduction to Matrices", font_size=52, color=BLUE)
        sub = Text("1.1 Definition", font_size=34).next_to(title, DOWN, buff=0.5)
        self.play(Write(title))
        self.play(FadeIn(sub, shift=UP))
        self.wait(1.5)
        self.clear_all()

        # 2. Definition
        head = self.heading("1.1 Definition")
        text = VGroup(
            Text("A matrix is a rectangular arrangement of numbers", font_size=30),
            Text("or mathematical expressions in rows and columns.", font_size=30),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.5)
        mat = self.matrix([["2", "5", "x"], ["7", "x+1", "4"], ["0", "3", "y^2"]]).shift(DOWN * 0.9)
        self.play(FadeIn(head))
        self.play(Write(text), run_time=3)
        self.play(Create(mat.get_brackets()))
        self.play(LaggedStart(*[FadeIn(e, scale=0.5) for e in mat.get_entries()], lag_ratio=0.15), run_time=2)
        self.wait(1)
        for groups, name, color in [(mat.get_rows(), "Rows", YELLOW), (mat.get_columns(), "Columns", GREEN)]:
            label = Text(name, font_size=32, color=color).next_to(mat, RIGHT, buff=0.8)
            boxes = VGroup(*[SurroundingRectangle(g, color=color, buff=0.15) for g in groups])
            self.play(FadeIn(label))
            self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.5), run_time=2)
            self.wait(1)
            self.play(FadeOut(boxes), FadeOut(label))
        self.clear_all()

        # 3. Order m x n
        head = self.heading("Order of a Matrix")
        line = Tex(r"A matrix having $m$ rows and $n$ columns is called an $m \times n$ matrix.",
                   font_size=40).next_to(head, DOWN, buff=0.5)
        mat = self.matrix([["1", "4", "7", "2"], ["3", "8", "5", "6"], ["9", "0", "2", "1"]]).shift(DOWN * 0.5)
        self.play(FadeIn(head), Write(line), run_time=2.5)
        self.play(FadeIn(mat))
        left = Brace(mat, LEFT)
        left_t = MathTex("m = 3", color=YELLOW).next_to(left, LEFT)
        bottom = Brace(mat, DOWN)
        bottom_t = MathTex("n = 4", color=GREEN).next_to(bottom, DOWN)
        self.play(GrowFromCenter(left), Write(left_t))
        self.wait(0.5)
        self.play(GrowFromCenter(bottom), Write(bottom_t))
        order = MathTex(r"\text{Order} = 3 \times 4", font_size=44).to_edge(DOWN, buff=0.4)
        self.play(Write(order))
        self.wait(2)
        self.clear_all()

        # 4. General representation
        head = self.heading("General Representation")
        mat = self.general()
        a = MathTex("A =")
        VGroup(a, mat).arrange(RIGHT, buff=0.3)
        self.play(FadeIn(head), Write(a), Create(mat.get_brackets()))
        for row in mat.get_rows():
            self.play(LaggedStart(*[Write(e) for e in row], lag_ratio=0.3), run_time=1.2)
        self.wait(1)
        self.play(VGroup(a, mat).animate.shift(LEFT * 3))

        # 5. Notation
        notes = VGroup(
            MathTex(r"m", r"\text{ = number of rows}", font_size=40),
            MathTex(r"n", r"\text{ = number of columns}", font_size=40),
            MathTex(r"a_{ij}", r"\text{ = element in the } i^{\text{th}} \text{ row}", font_size=40),
            MathTex(r"\text{and } j^{\text{th}} \text{ column}", font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(RIGHT * 3.2)
        notes[3].shift(RIGHT * 0.9)
        notes[0][0].set_color(YELLOW)
        notes[1][0].set_color(GREEN)
        notes[2][0].set_color(RED)
        for note, group, color in [(notes[0], mat.get_rows(), YELLOW), (notes[1], mat.get_columns(), GREEN)]:
            boxes = VGroup(*[SurroundingRectangle(g, color=color, buff=0.12) for g in group])
            self.play(Write(note), Create(boxes))
            self.wait(1.2)
            self.play(FadeOut(boxes))
        self.play(Write(notes[2]), Write(notes[3]))
        self.wait(1)

        # 6. Locate elements
        entries = mat.get_entries()
        caption = None
        for i, j in [(1, 2), (2, 3), (3, 1)]:
            row = SurroundingRectangle(mat.get_rows()[i - 1], color=YELLOW, buff=0.12)
            col = SurroundingRectangle(mat.get_columns()[j - 1], color=GREEN, buff=0.12)
            entry = entries[(i - 1) * 3 + (j - 1)]
            new = MathTex(rf"a_{{{i}{j}}}", rf"\rightarrow \text{{ row {i}, column {j}}}",
                          font_size=44).to_edge(DOWN, buff=0.6)
            new[0].set_color(RED)
            anims = [Create(row), Create(col)]
            if caption:
                anims.append(FadeOut(caption))
            self.play(*anims)
            self.play(entry.animate.set_color(RED).scale(1.4), FadeIn(new, shift=UP))
            self.wait(1.5)
            self.play(entry.animate.set_color(WHITE).scale(1 / 1.4), FadeOut(row), FadeOut(col))
            caption = new
        self.clear_all()

        # 7. Summary
        head = self.heading("Summary")
        summary = VGroup(
            Tex(r"Matrix: numbers or expressions arranged in rows and columns"),
            Tex(r"Order: $m \times n$ ($m$ rows, $n$ columns)"),
            Tex(r"$a_{ij}$: element in row $i$, column $j$"),
        ).arrange(DOWN, buff=0.7)
        self.play(FadeIn(head))
        for s in summary:
            self.play(FadeIn(s, shift=UP))
            self.wait(0.8)
        self.wait(2)