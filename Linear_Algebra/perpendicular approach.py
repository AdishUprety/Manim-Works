from manim import *
import numpy as np
config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)

class translation(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-2, 12, 1],   # small negative region
            y_range=[-2, 12, 1],   # small negative region
            x_length=6,
            y_length=6,
            axis_config={
                "include_ticks": False,
                "include_tip": False,
            }
        ).to_edge(LEFT)

        labels = axes.get_axis_labels(x_label="x", y_label="y")


        self.wait()
        text_1=MathTex(r"ax+by=c")
        self.play(Write(text_1))
        self.wait()
        
        text_2=MathTex(r"\frac{x}{\frac{c}{a}}+\frac{y}{\frac{c}{b}}=1").move_to(text_1)
        self.play(Transform(text_1,text_2))
        self.wait()

        self.play(text_1.animate.to_corner(UR))
        self.wait()



        line1 = axes.plot(
            lambda x: -0.75*x + 3,
            x_range=[-2, 5],
            color=BLUE
        )

        self.play(Create(axes), Write(labels))
        self.play(Create(line1))
        self.wait(1)

        dot_y=Dot(
            axes.c2p(0,3), color=ORANGE
        )

        dot_x=Dot(
            axes.c2p(4,0), color=YELLOW
        )

        dot_x_label=MathTex(r"\frac{c}{a}").scale(0.6).next_to(dot_x, DOWN, buff=0.1)
        dot_y_label=MathTex(r"\frac{c}{b}").scale(0.6).next_to(dot_y, LEFT+0.1*DOWN, buff=0.1)

        self.play(Create(dot_x), Write(dot_x_label))
        self.wait()
        self.play(Create(dot_y),Write(dot_y_label))
        self.wait()

        


class FirstScene(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-2, 6, 1],   # small negative region
            y_range=[-2, 6, 1],   # small negative region
            x_length=6,
            y_length=6,
            axis_config={
                "include_ticks": False,
                "include_tip": False,
            }
        ).to_edge(LEFT)

        labels = axes.get_axis_labels(x_label="x", y_label="y")


        self.wait()
        text_1=MathTex(r"ax+by=c")
        self.play(Write(text_1))
        self.wait()

        text_1_1=MathTex(r"\text{What Happens When } c \uparrow ?").shift(1*DOWN)
        self.play(Write(text_1_1))
        self.wait()
        self.play(FadeOut(text_1_1),text_1.animate.to_corner(UR))
        self.wait()



        line1 = Line(
    axes.c2p(-2, 4.5),
    axes.c2p(5, -0.75),
    color=BLUE
)

        line2 = Line(
    axes.c2p(1.7, 1.7),
    axes.c2p(4, 4),
    color=RED
)


        self.play(Create(axes), Write(labels))
        self.play(Create(line1))
        self.wait(1)


        dot_y=Dot(
            axes.c2p(0,3), color=YELLOW, radius=0.05
        )

        dot_x=Dot(
            axes.c2p(4,0), color=YELLOW, radius=0.05
        )

        dot_x_label=MathTex(r"\frac{c}{a}").scale(0.5).next_to(dot_x, DOWN, buff=0.1)
        dot_y_label=MathTex(r"\frac{c}{b}").scale(0.5).next_to(dot_y, LEFT+0.1*DOWN, buff=0.1)
        dot_origin=Dot(axes.c2p(0,0))
        self.play(Create(dot_x), Write(dot_x_label))
        self.wait()
        self.play(Create(dot_y),Write(dot_y_label))
        self.wait()
        

        
        dot_ref=Dot(axes.c2p(4,4))
        self.play(Create(dot_ref))
        dot_ref_label=MathTex(r"(x_1,y_1)").scale(0.8).next_to(dot_ref,RIGHT)
        self.play(Write(dot_ref_label))
        self.wait()

        perpendicular_label=MathTex("d").scale(0.6).next_to(axes.c2p(3,3))
        
        self.play(Create(line2))
        right_angle = RightAngle(
    line1,
    line2,
    length=0.25,
    color=WHITE
)
        self.play(Create(right_angle))
        self.play(Write(perpendicular_label))
        self.wait()
        



        
        text_3=MathTex(r"ax+by-c=0").move_to(text_1)
        self.play(Transform(text_1,text_3))
        self.wait()
        text_2=MathTex(r"d = \frac{|ax_1 + by_1 - c|}{\sqrt{a^2 + b^2}}").to_corner(UR).shift(1*DOWN)
        self.play(Write(text_2))
        self.wait()

        self.play(FadeOut(right_angle))

        line3=Line(
    axes.c2p(0, 0),
    axes.c2p(1.7,1.7 ),
    color=RED
)
        
        right_angle_1=RightAngle(
            line1,
            line3,
            length=0.25,
            color=WHITE,
            quadrant=(1,-1)
)
        perpendicular_label_1=MathTex("d").scale(0.6).next_to(axes.c2p(0.7,0.7))
        origin_label=MathTex(r"(0,0)").scale(0.6).move_to(axes.c2p(-0.5,-0.5))
        self.play(Transform(dot_ref,dot_origin), Transform(dot_ref_label,origin_label),Transform(line2,line3), Create(right_angle_1),Transform(perpendicular_label,perpendicular_label_1), run_time=2)
        self.wait()

        text_4=MathTex(r"d = \frac{|a(0)+b(0)-c|}{\sqrt{a^2 + b^2}}").move_to(text_2)
        self.play(Transform(text_2,text_4))

        self.wait()

        text_5=MathTex(r"d = \frac{c}{\sqrt{a^2 + b^2}}").move_to(text_2)
        self.play(Transform(text_2,text_5))

        self.wait()
        text_6=MathTex(r"d \propto c").next_to(text_2,DOWN).shift(0.5*DOWN)
        self.play(Write(text_6))
        rect=SurroundingRectangle(text_6, color=YELLOW)
        self.play(Create(rect))
        self.wait(3)

        self.play(FadeOut(right_angle_1), FadeOut(line2), FadeOut(perpendicular_label))
       

        p1 = line1.get_start()
        p2 = line1.get_end()

        # direction vector of the line
        dir_vec = p2 - p1

        # perpendicular vector (rotate 90 degrees)
        perp_vec = np.array([-dir_vec[1], dir_vec[0], 0])
        perp_vec = perp_vec / np.linalg.norm(perp_vec)  # normalize

        base_point = axes.c2p(2, 2)  # center point on your diagram

        scale = 0.8

        # positive direction
        vec_pos = Arrow(
    base_point,
    base_point + scale * perp_vec,
    buff=0,
    max_tip_length_to_length_ratio=0.2,
    max_stroke_width_to_length_ratio=10,
    color=YELLOW
)

        vec_neg = Arrow(
            base_point,
            base_point - scale * perp_vec,
            buff=0,
            max_tip_length_to_length_ratio=0.2,
            max_stroke_width_to_length_ratio=10,
            color=YELLOW
        )

        self.play(Create(vec_pos), Create(vec_neg))
        self.wait()
        text_main=Tex(r"Hence, as $c$ increases the line shifts perpendicularly").to_edge(DOWN)
        self.play(Write(text_main))
        
 
        