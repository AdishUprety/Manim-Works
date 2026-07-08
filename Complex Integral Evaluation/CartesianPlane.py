from manim import *
import numpy as np
# ---- Palette ----
BG_COLOR      = "#184c56"   # warm paper white
TEXT_COLOR    = "#E8ECEE"   # near-black text
INPUT_COLOR   = "#2B6CB0"   # muted blue
OUTPUT_COLOR  = "#2F855A"   # muted green
ACCENT_COLOR  = "#C05621"   # muted burnt orange

config.background_color = BG_COLOR

# Make text/tex default to dark, not manim's default white
Text.set_default(color=TEXT_COLOR)
Tex.set_default(color=TEXT_COLOR)
MathTex.set_default(color=TEXT_COLOR)
MathTex.set_default(font_size=32)

class InputOutputNumberLines(Scene):
    def construct(self):
        def f(x):
            return x / 2
        
        # Input line
        input_line = NumberLine(
            x_range=[-4.3, 4.3, 1],
            length=8,
            include_numbers=False,
            color=BLUE,
        )

        input_line.add_tip(tip_length=0.15, tip_width=0.1)              
        input_line.add_tip(tip_length=0.15, tip_width=0.1, at_start=True)

        self.play(Create(input_line))

        self.wait()
        Dot_1=Dot(input_line.n2p(3.1415),radius=0.05, color=YELLOW )
        self.play(Create(Dot_1))
        Dot_1_label=MathTex(r"\pi", font_size=20, color=YELLOW).next_to(Dot_1,UP, buff=0.1)
        self.play(Write(Dot_1_label))
        self.wait()

        Dot_2=Dot(input_line.n2p(np.sqrt(2)),radius=0.05, color=GREEN )
        self.play(Create(Dot_2))
    
        Dot_2_label=MathTex(r"\sqrt{2}", font_size=20, color=GREEN).next_to(Dot_2,UP, buff=0.1)
        self.play(Write(Dot_2_label))
        self.wait()

        
        text=MathTex(r"x").next_to(input_line,DOWN)
        self.play(Write(text))
        self.wait()

        input_line_group=VGroup(input_line,text)
        labels_input=VGroup(Dot_1,Dot_2,Dot_2_label,Dot_1_label)
        self.play(input_line_group.animate.shift(2*UP), FadeOut(labels_input) )
        self.wait()

        output_line=input_line.copy()
        self.add(output_line)

        self.play(output_line.animate.shift(4*DOWN))
    
        
        text_1=MathTex(r"y").next_to(output_line,DOWN)
        self.play(Write(text_1))

        self.play(output_line.animate.set_color(GREEN))

        
        text_center = MathTex(
    r"y=\frac{x}{2}",
    tex_to_color_map={"y": GREEN, "x": BLUE}
)
        self.play(Write(text_center))

        # Tracker
        x_tracker = ValueTracker(-4)

        # Moving dots
        input_dot = always_redraw(
            lambda: Dot(
                input_line.n2p(x_tracker.get_value()),
                color=YELLOW
            )
        )

        output_dot = always_redraw(
            lambda: Dot(
                output_line.n2p(f(x_tracker.get_value())),
                color=RED
            )
        )
        
        vertical_line = always_redraw(
            lambda: DashedLine(
                start=input_dot.get_center(),
                end=np.array([
                    input_dot.get_center()[0],
                    output_dot.get_center()[1],
                    0
                ]),
                color=GRAY,
                dash_length=0.08,
            )
        )

        horizontal_line = always_redraw(
            lambda: DashedLine(
                start=output_dot.get_center(),
                end=np.array([
                    input_dot.get_center()[0],
                    output_dot.get_center()[1],
                    0
                ]),
                color=GRAY,
                dash_length=0.08,
            )
        )

        
        self.add(input_dot, output_dot)
        
        self.play(
            x_tracker.animate.set_value(4),
            run_time=6,
            rate_func=smooth,
        )

        self.wait()

        self.play(text_center.animate.to_edge(UR))
        self.play(FadeOut(text), FadeOut(text_1), FadeOut(input_dot), FadeOut(output_dot))
        self.wait()
        self.play(input_line.animate.move_to(ORIGIN), output_line.animate.move_to(ORIGIN))
        self.play(output_line.animate.rotate(PI/2, about_point=ORIGIN))
        self.wait()

        text_x=MathTex(r"x").next_to(input_line.get_end(), DOWN)
        self.play(Write(text_x))
        self.wait()
        text_y=MathTex(r"y").next_to(output_line.get_end()+0.3*DOWN, RIGHT)
        self.play(Write(text_y))
        self.wait()

        line_graph=Line(
            start=[-4,-2,0],
            end=[4,2,0]
        )
        self.play(Create(line_graph))
        self.wait()

        self.add(input_dot, output_dot)
        self.add(vertical_line,horizontal_line)
        x_tracker = ValueTracker(-4)
        self.play(
            x_tracker.animate.set_value(4),
            run_time=4,
            rate_func=smooth,
        )
        self.wait()
        
        