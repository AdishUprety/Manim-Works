from manim import *

config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)

class FirstScene(Scene):
    def construct(self):

        # ---------------------------------------
        # AXES
        # ---------------------------------------
        axes = Axes(
            x_range=[-2, 6, 1],
            y_range=[-2, 6, 1],
            x_length=6,
            y_length=6,
            axis_config={
                "include_ticks": False,
                "include_tip": False,
            }
        ).to_edge(LEFT)

        labels = axes.get_axis_labels(x_label="x", y_label="y")

        self.play(Create(axes), Write(labels))
        self.wait()

        # ---------------------------------------
        # VALUE TRACKER
        # ---------------------------------------
        c = ValueTracker(1)
        c_number = always_redraw(lambda: MathTex(
    f"c = {c.get_value():.1f}"
).to_corner(UR))

        # ---------------------------------------
        # LINE: y = -0.75x + c
        # ---------------------------------------
        line = always_redraw(lambda: axes.plot(
            lambda x: -0.75 * x + c.get_value(),
            x_range=[-2, 6],
            color=BLUE
        ))

        # ---------------------------------------
        # INTERCEPTS
        # ---------------------------------------
        dot_y = always_redraw(lambda: Dot(
            axes.c2p(0, c.get_value()),
            color=YELLOW,
            radius=0.05
        ))

        dot_x = always_redraw(lambda: Dot(
            axes.c2p(c.get_value() / 0.75, 0),
            color=YELLOW,
            radius=0.05
        ))

        

        # ---------------------------------------
        # FOOT OF PERPENDICULAR (IMPORTANT FIX)
        # ---------------------------------------
        def foot_point(c_value):
            m = -0.75
            x = (-m * c_value) / (m**2 + 1)
            y = m * x + c_value
            return axes.c2p(x, y)

        # ---------------------------------------
        # PERPENDICULAR LINE (origin → foot)
        # ---------------------------------------
        perp_line = always_redraw(lambda: Line(
            axes.c2p(0, 0),
            foot_point(c.get_value()),
            color=RED
        ))

        # ---------------------------------------
        # FOOT POINT DOT
        # ---------------------------------------
    

        dot_ref_label = MathTex(r"(0,0)").scale(0.6).move_to(axes.c2p(-0.5,-0.5))

        # ---------------------------------------
        # RIGHT ANGLE AT FOOT POINT
        # ---------------------------------------

        # ---------------------------------------
        # DISTANCE LABEL ON PERPENDICULAR
        # ---------------------------------------
        d_label = always_redraw(lambda: MathTex("d")
                                .scale(0.7)
                                .move_to(
            (axes.c2p(0.4, 0) + foot_point(c.get_value())) / 2
        ))

        # ---------------------------------------
        # DISPLAY STATIC ELEMENTS
        # ---------------------------------------
        self.play(Create(line))
        self.play(Write(c_number))
        self.play(Create(dot_x), Create(dot_y))
        self.play(Write(dot_ref_label))

        self.play(Create(perp_line))
        self.play(Write(d_label))
        text_prop = MathTex(r"d \propto c").to_corner(UR).shift(DOWN)
        box = SurroundingRectangle(text_prop, color=YELLOW)
        self.play(Write(text_prop), Create(box))
        self.wait()

        # ---------------------------------------
        # ANIMATE c INCREASING
        # ---------------------------------------
        self.play(c.animate.set_value(4), run_time=6)
        self.wait()


        self.wait()