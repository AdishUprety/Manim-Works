from manim import *
import numpy as np
config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)


        
        
class TwoLineGraph(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-8, 8, 1],   # small negative region
            y_range=[-7, 7, 1],   # small negative region
            x_length=6,
            y_length=6,
            axis_config={
                "include_ticks": False,
                "include_tip":False,
            }
        )

        labels = axes.get_axis_labels(x_label="x", y_label="y")

        intersection_region=Polygon(
            axes.c2p(0,0), axes.c2p(0,5), axes.c2p(2,3.4), axes.c2p(4.61,0), 
            color=WHITE, 
            fill_color=GREEN,     # fill color
    fill_opacity=0.7
        )
        self.play(Create(axes), Write(labels))
        self.wait()
        # self.play(Create(intersection_region))


        # Example lines
        line1 = axes.plot(
            lambda x: -0.67*x -3.33,
            x_range=[-7, 5],
            color=BLUE
        )

        line2=axes.plot(
            lambda x: -0.67*x +2,
            x_range=[-3, 5],
            color=BLUE
        )

        self.play(Create(line1))
        self.wait()
        
        line_1_segment=Line(

            axes.c2p(-3.8,-0.8), axes.c2p(-1,-2.67), color=ORANGE
        )

        self.play(Create(line_1_segment))
        self.wait()

        dpt_1=Dot(

            axes.c2p(-2.78,-1.48), color=YELLOW
        )

        self.play(Create(dpt_1))
        self.wait()
        label_dpt_2=MathTex(r"(x_0,y_0)").scale(0.6).next_to(dpt_1, LEFT, buff=0.2)
        label_dpt_1=MathTex(r"(x_0,y_0)").scale(0.6).next_to(dpt_1, LEFT, buff=0.2)
        self.play(Write(label_dpt_1), Write(label_dpt_2))
        
        text_1=MathTex(r"ax_0+by_0=c").to_corner(UR)

        self.wait()
        self.play(Transform(label_dpt_1, text_1))
        self.wait()

        self.play(FadeOut(line_1_segment), FadeOut(dpt_1), FadeOut(label_dpt_2), FadeOut(line1), FadeOut(label_dpt_1))
        self.wait()

        self.play(Create(intersection_region))
        self.wait()

        self.play(Create(line2))
        self.wait()


        line_2=Line(

            axes.c2p(0,2), axes.c2p(3,0), color=ORANGE
        )

        self.play(Create(line_2))
        self.wait(2)

        self.play(line_2.animate.to_corner(UR))
        text_1.next_to(line_2,DOWN,buff=0.2).shift(0.5*LEFT).scale(0.8)

        self.play(Write(text_1))
        self.wait()

        text_2=MathTex(r"ax_0+by_0=6").scale(0.8).move_to(text_1)
        self.play(Transform(text_1,text_2))

        self.wait()

        text_3=MathTex(r"c \uparrow").scale(0.8).next_to(text_2,DOWN)

        self.play(Create(text_3))
        self.wait()
        p1 = line2.get_start()
        p2 = line2.get_end()

        # direction vector of the line
        dir_vec = p2 - p1

        # perpendicular vector (rotate 90 degrees)
        perp_vec = np.array([-dir_vec[1], dir_vec[0], 0])
        perp_vec = perp_vec / np.linalg.norm(perp_vec)  # normalize

        base_point = axes.c2p(1.5, 1)  # center point on your diagram

        scale = 0.5
        

        # positive direction
        vec_pos = Arrow(
    base_point,
    base_point + scale * perp_vec,
    buff=0,
    max_tip_length_to_length_ratio=0.2,
    max_stroke_width_to_length_ratio=7,
    color=YELLOW,
)
        
        self.play(Create(vec_pos))
        self.wait()


        # Remove the static line first
        

        c_tracker = ValueTracker(6)
        dynamic_text = always_redraw(
    lambda: MathTex(
        rf"ax_0+by_0={c_tracker.get_value():.1f}"
    ).scale(0.8).move_to(text_1)
)

        moving_line = always_redraw(
            lambda: axes.plot(
                lambda x: (-2/3)*x + c_tracker.get_value()/3,
                x_range=[-3, 7],
                color=BLUE,
            )
        )
        self.play(FadeOut(line2))
        self.add(moving_line)
        self.play(FadeOut(vec_pos))
        self.remove(text_1)
        self.add(dynamic_text)

        

        self.play(
            c_tracker.animate.set_value(10),
            run_time=4,
            rate_func=linear
        )


        self.wait()

        line_3=Line(
            axes.c2p(0,3.333), axes.c2p(4.21,0.52), color=ORANGE
        )

        self.play(Create(line_3))
        self.wait()

        self.play(line_3.animate.move_to(line_2), FadeOut(line_2))
        self.wait()



        c_tracker = ValueTracker(10)
        dynamic_text_1 = always_redraw(
    lambda: MathTex(
        rf"ax_0+by_0={c_tracker.get_value():.1f}"
    ).scale(0.8).move_to(text_1)
)

        moving_line_1 = always_redraw(
            lambda: axes.plot(
                lambda x: (-2/3)*x + c_tracker.get_value()/3,
                x_range=[-3, 9],
                color=BLUE,
            )
        )
        
        self.add(moving_line_1)
        self.play(FadeOut(moving_line))
        self.remove(dynamic_text)
        self.add(dynamic_text_1)

        

        self.play(
            c_tracker.animate.set_value(18),
            run_time=5,
            rate_func=linear
        )


        self.wait()



        c_tracker = ValueTracker(18)
        dynamic_text_2 = always_redraw(
    lambda: MathTex(
        rf"ax_0+by_0={c_tracker.get_value():.1f}"
    ).scale(0.8).move_to(text_1)
)

        moving_line_2 = always_redraw(
            lambda: axes.plot(
                lambda x: (-2/3)*x + c_tracker.get_value()/3,
                x_range=[-3, 9],
                color=BLUE,
            )
        )
        
        self.add(moving_line_2)
        self.play(FadeOut(moving_line_1))
        self.remove(dynamic_text_1)
        self.add(dynamic_text_2)

        

        self.play(
            c_tracker.animate.set_value(15),
            run_time=4,
            rate_func=linear
        )


        self.wait()



        c_tracker = ValueTracker(15)
        dynamic_text_3 = always_redraw(
    lambda: MathTex(
        rf"ax_0+by_0={c_tracker.get_value():.1f}"
    ).scale(0.8).move_to(text_1)
)

        moving_line_3 = always_redraw(
            lambda: axes.plot(
                lambda x: (-2/3)*x + c_tracker.get_value()/3,
                x_range=[-3, 9],
                color=BLUE,
            )
        )
        
        self.add(moving_line_3)
        self.play(FadeOut(moving_line_2))
        self.remove(dynamic_text_2)
        self.add(dynamic_text_3)

        

        self.play(
            c_tracker.animate.set_value(10),
            run_time=4,
            rate_func=linear
        )


        self.wait()



        


