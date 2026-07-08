from manim import *
import numpy as np
from shapely.geometry import Point, Polygon as SPolygon
# ---- Palette ----
BG_COLOR      = "#22394A"   # warm paper white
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



class poles(MovingCameraScene):
    def construct(self):
        argand_plane_input = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        )

        real_label = MathTex(r"x").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label = MathTex(r"y").next_to(
            argand_plane_input.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)




        text_1=MathTex(r"f(side) \approx f(opposite)").scale(0.7)
        self.play(Write(text_1))
        self.wait()

        self.play(text_1.animate.to_corner(UR))
        self.wait()

        self.play(Create(argand_plane_input))
        self.play(Write(real_label))
        self.play(Write(imag_label))
        self.wait()
        def f(x):
            if abs(x) < 1e-6:
                return 0
            return 1/x
        # ============================================================
        # PLOT y = 1/x
        # ============================================================

        graph_left = argand_plane_input.plot(
            lambda x: 1/x,
            x_range=[-4, -0.05],
            color=YELLOW
        )

        graph_right = argand_plane_input.plot(
            lambda x: 1/x,
            x_range=[0.05, 4],
            color=YELLOW
        )

        self.play(
            Create(graph_left),
            Create(graph_right),
            run_time=2
        )

        # ============================================================
        # INPUT TRACKER
        # ============================================================

        x_tracker = ValueTracker(2)

        # ============================================================
        # MOVING INPUT DOT
        # ============================================================

        input_dot = always_redraw(
            lambda: Dot(
                argand_plane_input.c2p(
                    x_tracker.get_value(),
                    0
                ),
                color=RED
            )
        )

        input_label = always_redraw(
            lambda: MathTex("x")
            .scale(0.7)
            .next_to(input_dot, DOWN, buff=0.15)
        )

        # ============================================================
        # OUTPUT DOT ON GRAPH
        # ============================================================

        output_dot = always_redraw(
            lambda: Dot(
                argand_plane_input.c2p(
                    x_tracker.get_value(),
                    f(x_tracker.get_value())
                ),
                color=BLUE
            )
        )

        # ============================================================
        # CONNECTING LINE
        # ============================================================

        connector = always_redraw(
            lambda: DashedLine(
                input_dot.get_center(),
                output_dot.get_center(),
                dash_length=0.08
            )
        )

        self.add(connector, output_dot)
        self.add(input_dot, input_label)

        # ============================================================
        # TABLE
        # ============================================================

        table_box = Rectangle(
            width=3,
            height=1.5
        ).to_corner(UL)

        vertical = Line(
            table_box.get_top(),
            table_box.get_bottom()
        ).move_to(table_box.get_center())

        horizontal = Line(
            table_box.get_left(),
            table_box.get_right()
        ).move_to(table_box.get_center())

        x_header = Tex("x").scale(0.5)
        y_header = Tex("y").scale(0.5)

        x_header.move_to(
            table_box.get_center()
            + LEFT * 0.75
            + UP * 0.4
        )

        y_header.move_to(
            table_box.get_center()
            + RIGHT * 0.75
            + UP * 0.4
        )

        x_value = always_redraw(
            lambda: DecimalNumber(
                x_tracker.get_value(),
                num_decimal_places=3
            )
            .scale(0.45)
            .move_to(
                table_box.get_center()
                + LEFT * 0.75
                + DOWN * 0.35
            )
        )

        y_value = always_redraw(
            lambda: DecimalNumber(
                f(x_tracker.get_value()),
                num_decimal_places=3
            )
            .scale(0.45)
            .move_to(
                table_box.get_center()
                + RIGHT * 0.75
                + DOWN * 0.35
            )
        )

        self.play(
            Create(table_box),
            Create(vertical),
            Create(horizontal),
            Write(x_header),
            Write(y_header)
        )

        self.add(x_value, y_value)

        self.wait()


        # ============================================================
        # APPROACH POLE FROM RIGHT
        # ============================================================

        self.play(
            x_tracker.animate.set_value(0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()

        # ============================================================
        # CROSS THROUGH ZERO
        # ============================================================

        self.play(
            x_tracker.animate.set_value(-0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()

        self.play(
            x_tracker.animate.set_value(-0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()


        # ============================================================
        # APPROACH POLE FROM RIGHT
        # ============================================================

        self.play(
            x_tracker.animate.set_value(0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()


        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(ORIGIN)
    .scale(0.2),
    run_time=3
)
        # ============================================================
        # CROSS THROUGH ZERO
        # ============================================================

        self.play(
            x_tracker.animate.set_value(-0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()

        self.play(
            x_tracker.animate.set_value(-0.1),
            run_time=4,
            rate_func=linear
        )

        self.wait()
        self.play(
    Restore(self.camera.frame),
    run_time=2
)
        
        self.play(
            FadeOut(Group(*[m for m in self.mobjects if m != text_1])),
            text_1.animate.move_to(ORIGIN)
        )
        
        self.wait()


class Cancelation(MovingCameraScene):
    def construct(self):

        argand_plane_input_1 = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        )

        
        real_label_1 = MathTex(r"x").next_to(
            argand_plane_input_1.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_1 = MathTex(r"y").next_to(
            argand_plane_input_1.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)




        text_1=MathTex(r"f(side) \approx f(opposite)").scale(0.7)
        self.play(Write(text_1))
        self.wait()

        text_2=Tex(r"f(x) might change drastically even for tiny increments near the poles as we saw.").scale(0.7).next_to(text_1,DOWN)
        self.play(Write(text_2))
        self.wait()


        text_3=Tex(r"And on top of that how would you even define f(z) at the pole?").scale(0.7).next_to(text_2,DOWN)
        self.play(Write(text_3))
        self.wait()

        text_4=MathTex(r"f(z)=?").scale(0.7).to_corner(UR)
        text_5=MathTex(r"f(z) \not\approx f(z+ \epsilon)").scale(0.7).next_to(text_4,DOWN)
        
        self.play(FadeOut(text_1), Transform(text_2, text_4),Transform(text_3,text_5))
        self.wait()

    

        self.play(Create(argand_plane_input_1), Write(imag_label_1), Write(real_label_1))
        self.wait()


                

        # ============================================================
        # FUNCTION
        # ============================================================

        graph_log = argand_plane_input_1.plot(
            lambda x: np.log(x),
            x_range=[0.02, 4],
            color=BLUE
        )

        label_log = MathTex(r"y=\ln(x)").scale(0.7)
        label_log.next_to(argand_plane_input_1, UP)

        self.play(
            Create(graph_log),
            Write(label_log)
        )

        self.wait()

        # ============================================================
        # DX TRACKER
        # ============================================================

        dx_tracker = ValueTracker(0.25)

        # ============================================================
        # RECTANGLES
        # ============================================================

        rects_log = always_redraw(
            lambda: argand_plane_input_1.get_riemann_rectangles(
                graph_log,
                x_range=[0.02, 1],
                dx=dx_tracker.get_value(),
                color=BLUE,
                fill_opacity=0.5,
                stroke_width=1,
                input_sample_type="right",
            )
        )

        self.play(FadeIn(rects_log))

        self.wait()

        # ============================================================
        # REFINEMENT
        # ============================================================

        for dx in [0.15, 0.08, 0.04, 0.02]:
            self.play(
                dx_tracker.animate.set_value(dx),
                run_time=2,
                rate_func=smooth
            )

        self.wait()

        # ============================================================
        # FILLED REGION
        # ============================================================

        area_log = argand_plane_input_1.get_area(
            graph_log,
            x_range=[0.02, 1],
            color=BLUE,
            opacity=0.6
        )

        self.play(FadeOut(rects_log))

        self.play(FadeIn(area_log))

        self.wait()

        # ============================================================
        # INTEGRAL ESTIMATE
        # ============================================================

        estimate_log = MathTex(
            r"\int_{0.02}^{1}\ln(x)\,dx \approx -0.90"
        ).scale(0.6)

        estimate_log.next_to(area_log, RIGHT)

        self.play(Write(estimate_log))

        self.wait()

        # ============================================================
        # SHRINK EPSILON
        # ============================================================

        vals_log = [
            "-0.90",
            "-0.986",
            "-0.998",
            "-0.9998"
        ]

        eps_vals = [
            "0.02",
            "0.002",
            "0.0002",
            "0.00002"
        ]

        for eps, v2 in zip(eps_vals[1:], vals_log[1:]):

            new_log = MathTex(
                rf"\int_{{{eps}}}^{1}\ln(x)\,dx \approx {v2}"
            ).scale(0.6)

            new_log.move_to(estimate_log)

            self.play(
                Transform(estimate_log, new_log),
                run_time=1.5
            )

        self.wait()

        # ============================================================
        # FINAL RESULT
        # ============================================================

        final_log = MathTex(
            r"lim_{a \rightarrow 0} \int_a^1\ln(x)\,dx=-1",
            color=GREEN
        ).scale(0.8)

        
        final_log.move_to(estimate_log)
        final_log_1=MathTex(r"ln(0) \rightarrow -\infty").scale(0.8).next_to(final_log,DOWN)
        self.play(
            Transform(estimate_log, final_log),
            run_time=2
        )

        self.wait()

        self.play(Write(final_log_1))
        self.wait()
        # ============================================================
        # EMPHASIS
        # ============================================================

        self.play(
            Indicate(estimate_log, scale_factor=1.3)
        )

        self.wait(2)


        self.play(text_2.animate.scale(1.3))
        self.wait()
        self.play(FadeOut(text_2))
        self.wait()


        self.play(
            FadeOut(Group(*[m for m in self.mobjects if m != text_3])),
            text_3.animate.move_to(ORIGIN)
        )
        
        self.wait()



class polling(MovingCameraScene):
    def construct(self):

        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": False,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        )

        
        real_label_1 = MathTex(r"x").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_1 = MathTex(r"y").next_to(
            argand_plane_input.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)


        text_1=MathTex(r"f(z) \not \approx f(z+ \epsilon)").scale(0.7)
        self.play(Write(text_1))
        self.wait()

        self.play(text_1.animate.to_corner(UR))

        self.wait()
        self.play(Create(argand_plane_input))
        self.play(Write(imag_label_1), Write(real_label_1))
        self.wait()

        # ============================================================
        # CLOSED CURVE (CIRCLE OF RADIUS 3)
        # ============================================================

        def gamma(t):
            return 3 * np.exp(2j * np.pi * t)

        N = 300

        z_points = [
            gamma(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points
        ]

        new_curve = VMobject()
        new_curve.set_points_smoothly(curve_points)
        new_curve.set_color(RED)

        self.play(Create(new_curve), run_time=3)
        self.wait()

        # ============================================================
        # BOUNDARY POINTS FOR INTERIOR TESTING
        # ============================================================

        boundary_pts = [
            argand_plane_input.n2p(gamma(t))
            for t in np.linspace(0, 1, 500)
        ]

        poly = SPolygon(
            [(p[0], p[1]) for p in boundary_pts]
        )

        # ============================================================
        # CREATE SQUARES INSIDE REGION
        # ============================================================

        square_size = 0.18

        inside_squares = VGroup()

        radius = 3.2

        x_values = np.arange(
            -radius,
            radius + square_size,
            square_size
        )

        y_values = np.arange(
            -radius,
            radius + square_size,
            square_size
        )

        for x in x_values:
            for y in y_values:

                if poly.contains(Point(x, y)):

                    sq = Square(
                        side_length=square_size,
                        stroke_width=1,
    
                    )

                    sq.move_to([x, y, 0])

                    inside_squares.add(sq)

        # ============================================================
        # SORT FROM CENTER OUTWARD
        # ============================================================

        inside_squares = VGroup(
            *sorted(
                inside_squares,
                key=lambda s: np.linalg.norm(
                    s.get_center() - argand_plane_input.n2p(0)
                )
            )
        )


        

        # ============================================================
        # ANIMATE FILLING
        # ============================================================

        math=MathTex(r"f(z)=\frac{1}{z}").scale(0.7).next_to(text_1,DOWN)
        math_1=MathTex(r"C=r_1e^{i\theta}").scale(0.7).next_to(math,DOWN)
        
        self.play(Write(math), Write(math_1))
        self.wait()

        dot_copy=Dot(argand_plane_input.n2p(0+0j),
    color=GREEN)
        self.play(Create(dot_copy))
        animations = []

        for sq in inside_squares:

            animations.append(
                    FadeIn(sq),
            )

        self.play(
            LaggedStart(
                *animations,
                lag_ratio=0.003
            ),
            run_time=4
        )

     

        # ============================================================
        # FIND ORIGIN SQUARE
        # ============================================================

        first_square=inside_squares[0]

        # ============================================================
        # HIGHLIGHT ORIGIN SQUARE
        # ============================================================

        highlight_square=first_square.copy()
        self.add(highlight_square)
        self.play(highlight_square.animate.set_fill(YELLOW))

        vertices = first_square.get_vertices()
       
        

        self.wait()
        dot_1=Circle(radius=0.01,
    color=GREEN).move_to(argand_plane_input.n2p(0+0j))
        self.bring_to_front(dot_1)
        self.play(Create(dot_1))
        self.wait()
        self.camera.frame.save_state()
        

        self.play(FadeOut(dot_copy))
        self.play(
    self.camera.frame.animate
    .move_to(first_square)
    .scale(0.2),
    run_time=3
)
        
        curve_main=VGroup(new_curve)
        mega_group=VGroup(inside_squares, curve_main, argand_plane_input, real_label_1, imag_label_1)

        self.play(FadeOut(mega_group))
        self.wait()


        top_arrow = Arrow(
    vertices[0],
    (vertices[0] + vertices[1]) / 2,
    buff=0,
    color=YELLOW,
    max_tip_length_to_length_ratio=0.5
)

        right_arrow = Arrow(
            vertices[1],
            (vertices[1] + vertices[2]) / 2,
            buff=0,
            color=BLUE,
            max_tip_length_to_length_ratio=0.5
        )

        bottom_arrow = Arrow(
            vertices[2],
            (vertices[2] + vertices[3]) / 2,
            buff=0,
            color=RED,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=PURPLE,
            max_tip_length_to_length_ratio=0.5
        )

        
        # self.play(bottom_line.animate.set_color(GREEN))
        self.play(Create(bottom_arrow))
        self.play(Create(top_arrow))

        self.play(bottom_arrow.animate.scale(1.3).rotate(PI/180*-35, about_point=vertices[2]), top_arrow.animate.scale(2).rotate(PI/180*-45, about_point=vertices[0]))
        self.wait() 

        text_main_1=MathTex(r"f(z_1)", font_size=8).next_to(bottom_arrow, DOWN, buff=0.03)
        text_main_2 =MathTex(r"f(z_2)", font_size=8).next_to(top_arrow,UP, buff=0.03)
        self.play(Write(text_main_1))
        self.play(Write(text_main_2))
        self.wait()

        self.play(Create(left_arrow))
        self.play(Create(right_arrow))

        self.play(left_arrow.animate.scale(1.3).rotate(PI/180*-45, about_point=vertices[3]), right_arrow.animate.scale(2).rotate(PI/180*-75, about_point=vertices[1]))
        self.wait() 


        fade=VGroup(top_arrow,bottom_arrow,left_arrow,right_arrow,text_main_1,text_main_2)
        self.play(highlight_square.animate.set_fill(YELLOW, opacity=1),
            FadeOut(fade), FadeIn(mega_group))
        self.wait()
        self.play(Restore(self.camera.frame))
        self.wait()

        Text_math=MathTex(r"\oint_C f(z)\,dz=\text{Net Integration of the squares}").scale(0.7).to_corner(UL)
        Text_math_1=MathTex(r"\oint_C f(z)\,dz=\int \text{Yellow Square}\neq 0").scale(0.7).next_to(Text_math,DOWN)
        self.play(Write(Text_math))
        self.wait()
        self.play(FadeOut(inside_squares))
        self.wait()
        self.play(Write(Text_math_1))
        self.wait()

        #cook here please

        def gamma_backup(t):
            theta = 2 * np.pi * t
            r = 3 + 0.2*np.sin(5*theta)
            return r * np.exp(1j*theta)

        N = 20

        z_points = [
            gamma_backup(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points
        ]

        new_curve_1 = VMobject()
        new_curve_1.set_points_smoothly(curve_points)
        new_curve_1.set_color(BLUE)

        self.play(Create(new_curve_1))
        self.wait(3)

        self.play(FadeOut(new_curve))

        #insert here broooo

        # ============================================================
        # BOUNDARY POINTS FOR INTERIOR TESTING
        # ============================================================

        boundary_pts = [
            argand_plane_input.n2p(gamma_backup(t))
            for t in np.linspace(0, 1, 500)
        ]

        poly = SPolygon(
            [(p[0], p[1]) for p in boundary_pts]
        )

        # ============================================================
        # CREATE SQUARES INSIDE REGION
        # ============================================================

        square_size = 0.18

        inside_squares = VGroup()

        radius = 3.2

        x_values = np.arange(
            -radius,
            radius + square_size,
            square_size
        )

        y_values = np.arange(
            -radius,
            radius + square_size,
            square_size
        )

        for x in x_values:
            for y in y_values:

                if poly.contains(Point(x, y)):

                    sq = Square(
                        side_length=square_size,
                        stroke_width=1,
    
                    )

                    sq.move_to([x, y, 0])

                    inside_squares.add(sq)

        # ============================================================
        # SORT FROM CENTER OUTWARD
        # ============================================================

        inside_squares = VGroup(
            *sorted(
                inside_squares,
                key=lambda s: np.linalg.norm(
                    s.get_center() - argand_plane_input.n2p(0)
                )
            )
        )


        

        
        animations = []

        for sq in inside_squares:

            animations.append(
                    FadeIn(sq),
            )

        self.play(
            LaggedStart(
                *animations,
                lag_ratio=0.003
            ),
            run_time=4
        )
        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(ORIGIN)
    .scale(0.2),
    run_time=3
)       
        self.play(FadeOut(inside_squares)
                  )
        self.wait()

        self.play(
    Restore(self.camera.frame),
    run_time=2
)       
        
        text_3=Tex("Any loop containing the pole will have same Integral").scale(0.8).to_edge(DOWN)
        self.play(Write(text_3))
        self.wait()
        



        self.play(
            FadeOut(Group(*[m for m in self.mobjects if m != text_1])),
            text_1.animate.move_to(ORIGIN)
        )

        text_math_2=MathTex(r"\oint_C f(z)\,dz\neq 0").scale(0.7).next_to(text_1,DOWN)
        text_1_copy=MathTex(r"f(z)  \approx f(z+ \epsilon)").scale(0.7).next_to(text_math_2,DOWN,buff=00.5).set_color(RED)
        text_1_follow=MathTex(r"\oint_C f(z)\,dz= 0").scale(0.7).next_to(text_1_copy,DOWN).set_color(RED)
        self.play(Write(text_math_2))
        self.wait()
        self.play(Write(text_1_copy))
        self.wait()
        self.play(Write(text_1_follow))
        self.wait()
        self.play(FadeOut(text_1_copy), FadeOut(text_1_follow))
        self.wait()
        

class integral(MovingCameraScene):
    def construct(self):
        text_1=MathTex(r"f(side) \approx f(opposite)").scale(0.7)
        text_math_2=MathTex(r"\oint_C f(z)\,dz\neq 0").scale(0.7).next_to(text_1,DOWN)
        self.play(Write(text_1),Write(text_math_2))
        self.wait()

        self.play(FadeOut(text_1), FadeOut(text_math_2))
        self.wait()

        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": False,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).to_edge(LEFT)

        dot_main=Dot(argand_plane_input.n2p(0))
        
        argand_plane_input_new = ComplexPlane(
            x_range=[-15, 2, 1],
            y_range=[-4, 15, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).to_edge(RIGHT)
        
        real_label_1 = MathTex(r"x").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_1 = MathTex(r"y").next_to(
            argand_plane_input.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)
        
        self.play(Create(argand_plane_input))
        self.play(Write(real_label_1),Write(imag_label_1), Create(dot_main))
        self.wait()
        text=MathTex(r"f(z)=\frac{1}{z}").scale(0.7).to_edge(UP)
        text_try=MathTex(r"C=e^{2 i \pi}").scale(0.7).next_to(text,DOWN)
        self.play(Write(text),Write(text_try))
        self.wait()
        def gamma(t):
            return np.exp(2j * np.pi * t)

        N = 20

        z_points = [
            gamma(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points
        ]

        new_curve = VMobject()
        new_curve.set_points_smoothly(curve_points)
        new_curve.set_color(RED)

        self.play(Create(new_curve))
        self.wait()

        # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk) * gamma_prime * dt

            start = argand_plane_input.n2p(zk)

            direction = np.array([
                fz_dz.real,
                fz_dz.imag,
                0
            ])

            arrow = Arrow(
                start=start,
                end=start + direction,
                buff=0,
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            fz_dz_arrows.add(arrow)

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows],
                lag_ratio=0.08
            ),
            run_time=4
        )

        self.wait()





        

                # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start = argand_plane_input_new.n2p(0)
        current = sum_start

        sum_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk) * gamma_prime * dt

            # convert complex vector into the coordinate system
            # of the NEW Argand plane
            direction = (
                argand_plane_input_new.n2p(fz_dz)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow = Arrow(
                start=current,
                end=current + direction,
                buff=0,
                color=BLUE,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.4,
            )

            current = current + direction

            sum_arrows.add(new_arrow)

        self.play(Create(argand_plane_input_new))
        self.wait()
        self.play(
            *[
                Transform(
                    fz_dz_arrows[i],
                    sum_arrows[i]
                )
                for i in range(len(sum_arrows))
            ],
            run_time=5
        )

        self.wait()

        dot_1=Dot(argand_plane_input_new.n2p(0+6.28j), radius=0.03)
        text_dot=MathTex(r"2 \pi i").scale(0.7).next_to(dot_1,RIGHT)
        self.play(Create(dot_1))
        self.wait()
        self.play(FadeOut(argand_plane_input_new))
        self.wait()
        self.play(Write(text_dot))
        self.wait()

        self.play(FadeOut(text_dot), FadeOut(dot_1), FadeOut(fz_dz_arrows))

        self.wait()
        text_2=MathTex(r"f(z)=\frac{1}{z^2}").scale(0.7).move_to(text)
        self.play(Transform(text,text_2))
        self.wait()


        ##1/z finishhhhhhhhhhhhhhhhhhhhhhhh
        self.play(Create(argand_plane_input_new))

        # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk**2) * gamma_prime * dt

            start = argand_plane_input.n2p(zk)

            direction = np.array([
                fz_dz.real,
                fz_dz.imag,
                0
            ])

            arrow = Arrow(
                start=start,
                end=start + direction,
                buff=0,
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            fz_dz_arrows.add(arrow)

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows],
                lag_ratio=0.08
            ),
            run_time=4
        )

        self.wait()





        

                # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start = argand_plane_input_new.n2p(0)
        current = sum_start

        sum_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk**2) * gamma_prime * dt

            # convert complex vector into the coordinate system
            # of the NEW Argand plane
            direction = (
                argand_plane_input_new.n2p(fz_dz)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow = Arrow(
                start=current,
                end=current + direction,
                buff=0,
                color=BLUE,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.4,
            )

            current = current + direction

            sum_arrows.add(new_arrow)

    
        self.play(
            *[
                Transform(
                    fz_dz_arrows[i],
                    sum_arrows[i]
                )
                for i in range(len(sum_arrows))
            ],
            run_time=5
        )



        self.wait()
        text_3=MathTex(r"f(z)=\frac{1}{z^3}").scale(0.7).move_to(text)
        self.play(Transform(text,text_3))
        self.wait()


                # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk**3) * gamma_prime * dt

            start = argand_plane_input.n2p(zk)

            direction = np.array([
                fz_dz.real,
                fz_dz.imag,
                0
            ])

            arrow = Arrow(
                start=start,
                end=start + direction,
                buff=0,
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            fz_dz_arrows.add(arrow)

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows],
                lag_ratio=0.08
            ),
            run_time=4
        )

        self.wait()





        

                # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start = argand_plane_input_new.n2p(0)
        current = sum_start

        sum_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dt = 1/(N-1)

            gamma_prime = 2*np.pi*1j*zk

            fz_dz = (1/zk**3) * gamma_prime * dt

            # convert complex vector into the coordinate system
            # of the NEW Argand plane
            direction = (
                argand_plane_input_new.n2p(fz_dz)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow = Arrow(
                start=current,
                end=current + direction,
                buff=0,
                color=BLUE,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.4,
            )

            current = current + direction

            sum_arrows.add(new_arrow)

    
        self.play(
            *[
                Transform(
                    fz_dz_arrows[i],
                    sum_arrows[i]
                )
                for i in range(len(sum_arrows))
            ],
            run_time=5
        )




        self.wait()
        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(argand_plane_input_new.n2p(0))
    .scale(0.2),
    run_time=3
)
        

        self.wait(2)
        self.play(
    Restore(self.camera.frame),
    run_time=2
)       
        self.play(FadeOut(argand_plane_input), FadeOut(dot_main), FadeOut(real_label_1), 
                  FadeOut(imag_label_1), FadeOut(new_curve))
        self.wait()
        text_ish=MathTex(r"\oint_C \frac{1}{z}\,dz=2 \pi i").scale(0.7).move_to(argand_plane_input.n2p(0))
        text_ish_1=MathTex(r"\oint_C \frac{1}{z^2}\,dz=0").scale(0.7).next_to(text_ish,DOWN)
        text_ish_2 =MathTex(r"\oint_C \frac{1}{z^3}\,dz=0").scale(0.7).next_to(text_ish_1,DOWN)
        self.play(Transform(text,text_ish), text_try.animate.to_edge(UP))
        self.wait()
        self.play(Write(text_ish_1))
        self.wait()
        self.play(Write(text_ish_2))
        self.wait()

        gg=VGroup(text,text_ish_1,text_ish_2)
        text_lmao=MathTex(
    r"\oint_C \frac{1}{z^n}\,dz=",
    r"\begin{cases}"
    r"2\pi i, & n=1,\\"
    r"0, & n\neq 1."
    r"\end{cases}"
).scale(0.7)
        self.play( 
            FadeOut(Group(*[m for m in self.mobjects if m != gg])),
            gg.animate.move_to(ORIGIN)
        )
        

                
        
        
class poleextension(MovingCameraScene):
    def construct(self):

        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": False,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        )
        text_ish=MathTex(r"\oint_C \frac{1}{z}\,dz=2 \pi i").scale(0.7)
        text_ish_1=MathTex(r"\oint_C \frac{1}{z^2}\,dz=0").scale(0.7).next_to(text_ish,DOWN)
        text_ish_2 =MathTex(r"\oint_C \frac{1}{z^3}\,dz=0").scale(0.7).next_to(text_ish_1,DOWN)
        self.play(Write(text_ish))
       
        self.play(Write(text_ish_1))
  
        self.play(Write(text_ish_2))

        gg=VGroup(text_ish,text_ish_1,text_ish_2)
        text_lmao=MathTex(
    r"\oint_C \frac{1}{z^n}\,dz=",
    r"\begin{cases}"
    r"2\pi i, & n=1,\\"
    r"0, & n\neq 1."
    r"\end{cases}"
).scale(0.7)
        self.wait()
        self.play(Transform(gg,text_lmao))
        self.wait()

        text_1=MathTex(r"n \in \mathbb{Z}^{+}").scale(0.7).next_to(gg, DOWN)
        self.play(Write(text_1))
        self.wait()
        text_lmao_copy=MathTex(
    r"\oint_C \frac{1}{(z-z_k)^n}\,dz=",
    r"\begin{cases}"
    r"2\pi i, & n=1,\\"
    r"0, & n\neq 1."
    r"\end{cases}"
).scale(0.7).move_to(text_lmao)
        self.play(Transform(gg,text_lmao_copy))
        self.wait()
        main_text=VGroup(gg, text_1)
        self.play(main_text.animate.to_corner(UR).scale(0.8))
        self.wait()

        Taylor_text=MathTex(r"f(x)=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\frac{f^{(3)}(a)}{3!}(x-a)^3+\cdots+\frac{f^{(n)}(a)}{n!}(x-a)^n").scale(0.8)
        text_proof=Tex(r"Taylor series").scale(0.8).to_edge(UP)
        self.play(Write(text_proof))

        self.play(Write(Taylor_text))
        self.wait()
        Taylor_text_1=MathTex(r"f(z)=f(a)+f'(a)(z-a)+\frac{f''(a)}{2!}(z-a)^2+\frac{f^{(3)}(a)}{3!}(z-a)^3+\cdots+\frac{f^{(n)}(a)}{n!}(z-a)^n").scale(0.8).move_to(Taylor_text)
        self.play(Transform(Taylor_text, Taylor_text_1))
        self.wait()
        Taylor_text_2=MathTex(r"f(z)=a_0+a_1(z-a)+a_2(z-a)^2+a_3(z-a)^3+\cdots+a_n(z-a)^n").scale(0.8).move_to(Taylor_text)
        self.play(Transform(Taylor_text, Taylor_text_2))
        self.wait()
        text_3=Tex(r"Now when a function has a pole at $z=z_k$").scale(0.8).next_to(Taylor_text,DOWN)
        text_4=MathTex(r"f(z)=\frac{a_0}{z-z_k}+a_1+a_2(z-z_k)+\cdots+a_n(z-z_k)^{n-1}").scale(0.8).next_to(text_3,DOWN)
        Taylor_text_2=MathTex(r"f(z)=a_0+a_1(z-z_k)+a_2(z-z_k)^2+a_3(z-z_k)^3+\cdots+a_n(z-z_k)^n").scale(0.8).move_to(Taylor_text)
        self.play(Write(text_3))
        self.wait()
        self.play(Write(text_4), Transform(Taylor_text,Taylor_text_2))
        self.wait()

        self.play(FadeOut(text_3), text_4.animate.move_to(text_3))
        self.wait()

        text_main=Tex(r"Apart from the first term, no other term has poles, hence their integral will all equal zero.").next_to(text_4,DOWN).scale(0.7)
        self.play(Write(text_main))
        text_main_copy=MathTex(r"\oint_C f(z)\,dz= \oint_C \frac{a_0}{z-z_k}\,dz+\oint_C a_1\,dz+\oint_C a_2(z-z_k)\,dz+\cdots+\oint_C a_n(z-z_k)^{n-1}\,dz").scale(0.8).next_to(text_main,DOWN)
        self.play(Write(text_main_copy))
        text_main_copy_1=MathTex(r"\oint_C f(z)\,dz= \oint_C \frac{a_0}{z-z_k}\,dz+0+0+\cdots+0").scale(0.8).move_to(text_main_copy)
        self.play(Transform(text_main_copy,text_main_copy_1))
        self.wait()
        text_main_2=Tex(r"As we stated earlier the term $\frac{1}{z-z_k}$ is really significant as it is the only integral whose value is non zero on a closed contour.").scale(0.7).move_to(text_main)
        self.play(Transform(text_main, text_main_2))
        self.wait()

        text_main_copy_1=MathTex(r"\oint_C f(z)\,dz= a_0 (2 \pi i)").scale(0.8).move_to(text_main_copy)
        self.play(Transform(text_main_copy,text_main_copy_1))
        self.wait()
        self.play(
            FadeOut(text_main), text_main_copy.animate.move_to(text_main)
            )
        self.wait()

        lmao=VGroup(text_main_copy,text_4,Taylor_text)

        self.play(lmao.aniamte.shift(2*UP))
        self.wait()



class final_theorem(MovingCameraScene):
    def construct(self):

        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1], 
            x_length=6, 
            y_length=6,
            axis_config={
        "include_ticks": False,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        )

        real_label_1 = MathTex(r"x").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_1 = MathTex(r"y").next_to(
            argand_plane_input.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)
        
        self.play(Create(argand_plane_input))
        self.play(Write(real_label_1),Write(imag_label_1))
        self.wait()
        radius_pole=0.05
        pole_2=Circle(radius=radius_pole, color=GREEN).move_to(argand_plane_input.n2p(2.7+1.2j))
        pole_3=Circle(radius=radius_pole, color=GREEN).move_to(argand_plane_input.n2p(-2+2j))

        self.play( Create(pole_2), Create(pole_3))
        self.wait()

        def gamma_backup(t):
            theta = 2 * np.pi * t
            r = 3 + 0.1*np.sin(5*theta)
            return r * np.exp(1j*theta)

        N = 20

        z_points = [
            gamma_backup(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points
        ]

        new_curve = VMobject()
        new_curve.set_points_smoothly(curve_points)
        new_curve.set_color(BLUE)

        self.play(Create(new_curve))
        Text_math=MathTex(r"\oint_C f(z)\,dz").scale(0.7).to_edge(UR)
        self.play(Write(Text_math))
        self.wait()

        



        # ============================================================
        # CUT OUT NEIGHBORHOODS OF POLES AND REPLACE BY ARCS
        # ============================================================

        from scipy.optimize import brentq

        # ============================================================
        # CUT OUT NEIGHBORHOODS OF POLES AND REPLACE BY ARCS
        # ============================================================

        from scipy.optimize import brentq

        # ============================================================
        # CUT OUT NEIGHBORHOODS OF POLES AND REPLACE BY ARCS
        # ============================================================

        poles = [
            2.7 + 1.2j,
            -2 + 2j,
        ]

        hole_radius = 0.45

        def dist_to_pole(t, pole):
            return abs(gamma_backup(t) - pole) - hole_radius

        coarse_ts = np.linspace(0, 1, 2000)
        pole_crossings = []

        for pole in poles:
            vals = [dist_to_pole(t, pole) for t in coarse_ts]
            crossing_ts = []
            for k in range(len(coarse_ts) - 1):
                if vals[k] == 0:
                    crossing_ts.append(coarse_ts[k])
                elif vals[k] * vals[k+1] < 0:
                    root = brentq(dist_to_pole, coarse_ts[k], coarse_ts[k+1], args=(pole,))
                    crossing_ts.append(root)
            if len(crossing_ts) >= 2:
                pole_crossings.append((crossing_ts[0], crossing_ts[-1], pole))

        pole_crossings.sort(key=lambda c: c[0])

        new_points = []
        t_cursor = 0.0
        N_PER_SEGMENT = 400
        eps = 1e-5

        for t_enter, t_exit, pole in pole_crossings:
            seg_ts = np.linspace(t_cursor, t_enter, N_PER_SEGMENT)
            new_points.extend(gamma_backup(t) for t in seg_ts)

            entry = gamma_backup(t_enter)
            exit = gamma_backup(t_exit)

            # --- determine rotational direction of travel at entry, relative to pole ---
            v_entry = (gamma_backup(t_enter + eps) - gamma_backup(t_enter - eps)) / (2 * eps)
            r_entry = entry - pole
            cross = r_entry.real * v_entry.imag - r_entry.imag * v_entry.real
            direction = -1 if cross > 0 else 1   # flipped sign here

            theta1 = np.angle(entry - pole)
            theta2 = np.angle(exit - pole)

            # walk theta2 forward/backward (matching direction) until consistent with theta1
            if direction == 1:
                while theta2 < theta1:
                    theta2 += 2 * np.pi
            else:
                while theta2 > theta1:
                    theta2 -= 2 * np.pi

            for theta in np.linspace(theta1, theta2, 60):
                new_points.append(pole + hole_radius * np.exp(1j * theta))

            t_cursor = t_exit

        seg_ts = np.linspace(t_cursor, 1.0, N_PER_SEGMENT)
        new_points.extend(gamma_backup(t) for t in seg_ts)

        # ============================================================
        # DRAW NEW CONTOUR
        # ============================================================

        curve_points_deformed = [argand_plane_input.n2p(z) for z in new_points]
        self.wait()
        deformed_curve = VMobject()
        deformed_curve.set_points_as_corners(curve_points_deformed)
        deformed_curve.set_color(BLUE)

        new_curve_copy=new_curve.copy()
        self.play(Transform(new_curve, deformed_curve), run_time=3)
        self.wait()

        Text_math=MathTex(r"\oint_{C(blue)} f(z)\,dz=0").scale(0.7).to_edge(DR).shift(2*UP)
        self.play(Write(Text_math))

        
        from manim import VGroup, BLACK

        # ============================================================
        # BUILD DEFORMED CURVE AS SEPARATE SEGMENTS (BLUE) + ARCS (BLACK)
        # ============================================================

        blue_segments = VGroup()
        black_arcs = VGroup()

        t_cursor = 0.0
        N_PER_SEGMENT = 400
        eps = 1e-5

        for t_enter, t_exit, pole in pole_crossings:
            # --- normal curve segment before this pole (blue) ---
            seg_ts = np.linspace(t_cursor, t_enter, N_PER_SEGMENT)
            seg_points = [argand_plane_input.n2p(gamma_backup(t)) for t in seg_ts]

            blue_piece = VMobject()
            blue_piece.set_points_as_corners(seg_points)
            blue_piece.set_color(BLUE)
            blue_segments.add(blue_piece)

            # --- arc replacing the pole neighborhood (black) ---
            entry = gamma_backup(t_enter)
            exit = gamma_backup(t_exit)

            v_entry = (gamma_backup(t_enter + eps) - gamma_backup(t_enter - eps)) / (2 * eps)
            r_entry = entry - pole
            cross = r_entry.real * v_entry.imag - r_entry.imag * v_entry.real
            direction = -1 if cross > 0 else 1

            theta1 = np.angle(entry - pole)
            theta2 = np.angle(exit - pole)

            if direction == 1:
                while theta2 < theta1:
                    theta2 += 2 * np.pi
            else:
                while theta2 > theta1:
                    theta2 -= 2 * np.pi

            arc_points = [
                argand_plane_input.n2p(pole + hole_radius * np.exp(1j * theta))
                for theta in np.linspace(theta1, theta2, 60)
            ]

            black_arc = VMobject()
            black_arc.set_points_as_corners(arc_points)
            black_arc.set_color(BLACK)
            black_arc.set_stroke(width=6)
            black_arcs.add(black_arc)

            t_cursor = t_exit

        # --- final normal segment after the last pole (blue) ---
        seg_ts = np.linspace(t_cursor, 1.0, N_PER_SEGMENT)
        seg_points = [argand_plane_input.n2p(gamma_backup(t)) for t in seg_ts]
        final_piece = VMobject()
        final_piece.set_points_as_corners(seg_points)
        final_piece.set_color(BLUE)
        blue_segments.add(final_piece)

        # ============================================================
        # DRAW
        # ============================================================
        # ============================================================
# DRAW THE ORIGINAL (CUT-OUT) SEGMENTS IN BLACK
# ============================================================

        cut_out_curves = VGroup()

        for t_enter, t_exit, pole in pole_crossings:
            seg_ts = np.linspace(t_enter, t_exit, 200)
            seg_points = [gamma_backup(t) for t in seg_ts]
            seg_points_scene = [argand_plane_input.n2p(z) for z in seg_points]

            cut_curve = VMobject()
            cut_curve.set_points_as_corners(seg_points_scene)
            cut_curve.set_color(BLACK)
            cut_curve.set_stroke(width=4)

            cut_out_curves.add(cut_curve)
        self.bring_to_front(black_arc)
        self.play(
            Create(black_arcs), Create(cut_out_curves),
            run_time=3,
        )
        self.wait()
        Text_math_1=MathTex(r"\oint_{C(black1)} f(z)\,dz=Res(f,z_1)").scale(0.7).next_to(Text_math,DOWN).shift(0.5*LEFT)
        self.play(Write(Text_math_1))

        Text_math_2=MathTex(r"\oint_{C(black2)} f(z)\,dz=Res(f,z_2)").scale(0.7).next_to(Text_math_1,DOWN).shift(0.5*LEFT)
        self.play(Write(Text_math_2))


        self.play(FadeOut(new_curve),FadeOut(blue_segments), run_time=1.5)
        self.wait()
        self.bring_to_front(black_arc)
        self.bring_to_back(new_curve)
        self.play(FadeIn(new_curve))
        self.wait()