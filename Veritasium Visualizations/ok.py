from manim import *

config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)

class ChoicesTable(Scene):
    def construct(self):
        # --- Title ---
        title = Tex(r"\textbf{Choices}")
        title.to_edge(UP)

        # --- Table Data ---
        headers = [Tex("Tejaswi"), Tex("Akankshya"), Tex("Smarika")]
        data = [
            [MathTex("0.9"), MathTex("0.05"), MathTex("0.1")],
            [MathTex("0.4"), MathTex("0.7"), MathTex("0.2")],
        ]

        # --- Compute column sums ---
        sums = [
            MathTex(str(round(0.9 + 0.4, 2))),
            MathTex(str(round(0.05 + 0.7, 2))),
            MathTex(str(round(0.1 + 0.2, 2))),
        ]

        # Combine all rows: headers + data + sum row
        full_table_data = [headers] + data + [sums]

        # --- Create Table ---
        table = MobjectTable(
            full_table_data,
            include_outer_lines=True,
            line_config={"stroke_color": WHITE},
            element_to_mobject=lambda x: x  # already Tex/MathTex
        )

        # Highlight sum row
        for cell in table.get_rows()[-1]:
            cell.set_color(YELLOW)

        # --- Instruction Text ---
        instruction = Tex(
            "If the sum is more than one, you stop. Else you pick a new number"
        )
        instruction.next_to(table, DOWN, buff=0.5)

        # --- Animations ---
        self.play(Write(title))
        self.wait(0.5)
        self.play(Create(table))
        self.wait(0.5)
        self.play(Write(instruction))
        self.wait(2)



config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)

class ChoicesTable1(Scene):
    def construct(self):
        # --- Title ---
        title = Tex(r"\textbf{Choices}")
        title.to_edge(UP)

        # --- Table Data ---
        headers = [Tex("Tejaswi"), Tex("Akankshya"), Tex("Smarika")]
        data = [
            [MathTex("0.9"), MathTex("0.05"), MathTex("0.1")],
            [MathTex("0.4"), MathTex("0.7"), MathTex("0.2")],
            [MathTex("-"), MathTex("0.8"), MathTex("0.5")],  # new row
        ]

        # --- Compute column sums ---
        sums = [
            MathTex(str(round(0.9 + 0.4, 2))),                 # Tejaswi
            MathTex(str(round(0.05 + 0.7 + 0.8, 2))),          # Akankshya
            MathTex(str(round(0.1 + 0.2 + 0.5, 2))),           # Smarika
        ]

        # Combine all rows: headers + data + sum row
        full_table_data = [headers] + data + [sums]

        # --- Create Table ---
        table = MobjectTable(
            full_table_data,
            include_outer_lines=True,
            line_config={"stroke_color": WHITE},
            element_to_mobject=lambda x: x  # already Tex/MathTex
        )

        # Highlight sum row
        for cell in table.get_rows()[-1]:
            cell.set_color(YELLOW)

        # --- Instruction Text ---
        instruction = Tex(
            "If the sum is more than one, you stop. Else you pick a new number"
        )
        instruction.next_to(table, DOWN, buff=0.5)

        # --- Animations ---
        self.play(Write(title))
        self.wait(0.5)
        self.play(Create(table))
        self.wait(0.5)
        self.play(Write(instruction))
        self.wait(2)

