from manim import *
import numpy as np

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


class ComplexNumbers(Scene):
    def construct(self):
        argand_plane = ComplexPlane(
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
        argand_plane.x_axis.set_color(BLUE)
        argand_plane.y_axis.set_color(RED)
        argand_plane.add_coordinates()

        real_label = MathTex(r"Re").next_to(
            argand_plane.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label = MathTex(r"Im").next_to(
            argand_plane.y_axis.get_end(), UP
        ).scale(0.6)
        

        text_1 = Tex("But what about Complex Numbers?")
        text_2 = MathTex("a", "+", "bi").next_to(text_1, DOWN)

        text_3 = MathTex(r"i=\sqrt{-1}").to_corner(UR).scale(0.8)

        self.play(Write(text_1))
        self.wait()

        self.play(Write(text_2))
        self.play(Write(text_3))
        self.wait()

        self.play(
            FadeOut(text_1),
            text_2.animate.move_to(ORIGIN)
        )
        self.wait()

    
        self.play(text_2[0].animate.set_color(BLUE), text_2[2].animate.set_color(RED))

        # Braces
        real_brace = Brace(text_2[0], DOWN)
        real_text = real_brace.get_text("Real Part")

        imag_brace = Brace(text_2[2], UP)
        imag_text = imag_brace.get_text("Imaginary Part")

        self.play(
            GrowFromCenter(real_brace),
            Write(real_text)
        )

        self.play(
            GrowFromCenter(imag_brace),
            Write(imag_text)
        )

        self.wait()

        self.play(
            FadeOut(real_brace),
            FadeOut(real_text),
            FadeOut(imag_brace),
            FadeOut(imag_text)
        )

        self.wait()
        self.play(text_2.animate.next_to(text_3, DOWN))
        self.wait()
        self.play(Create(argand_plane))
        self.play(Write(real_label), Write(imag_label))
        self.wait()
        graph=VGroup(argand_plane, real_label, imag_label)
        self.play(graph.animate.to_edge(LEFT))
        self.wait()



        text_4=MathTex(r"2+3i", tex_to_color_map={"2": BLUE, "3i": RED}).next_to(text_2, DOWN)
        dot_4=Dot(argand_plane.n2p(2+3j), radius=0.05)

        self.play(Write(text_4))
        self.wait()
        arrow_1=Arrow(start=argand_plane.n2p(0), end=argand_plane.n2p(2), buff=0, color=BLUE, max_tip_length_to_length_ratio=0.2)
        arrow_2=Arrow(start=argand_plane.n2p(0), end=argand_plane.n2p(3j), buff=0, color=RED, max_tip_length_to_length_ratio=0.2)
        arrow_3=Arrow(start=argand_plane.n2p(0), end=argand_plane.n2p(2+3j), buff=0, color=YELLOW, max_tip_length_to_length_ratio=0.2)
        self.play(Create(arrow_1))
        self.wait()
        self.play(Create(arrow_2))
        self.wait()
        self.play(arrow_2.animate.shift(1.5*RIGHT))
        self.wait()
        self.play(Create(dot_4))
        self.wait()
        self.play(Create(arrow_3))
        self.wait()
        self.play(FadeOut(arrow_1), FadeOut(arrow_2))
        self.wait()
        
        self.play(text_4.animate.next_to(arrow_3.get_end(), RIGHT))
        self.wait()


class InputOutputSpace(Scene):
    def construct(self):
        argand_plane_input = ComplexPlane(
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
        ).scale(0.8)
        argand_plane_input.x_axis.set_color(BLUE)
        argand_plane_input.y_axis.set_color(BLUE)
        real_label = MathTex(r"Re").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label = MathTex(r"Im").next_to(
            argand_plane_input.y_axis.get_end(), UP
        ).scale(0.6)


        argand_plane_output= ComplexPlane(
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
        ).scale(0.8).to_edge(RIGHT).shift(LEFT*0.4)
        argand_plane_output.x_axis.set_color(RED)
        argand_plane_output.y_axis.set_color(RED)

        real_label_1 = MathTex(r"Re").next_to(
            argand_plane_output.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_1 = MathTex(r"Im").next_to(
            argand_plane_output.y_axis.get_end(), UP
        ).scale(0.6)


        heading_input=Tex("Input Space z").next_to(imag_label, UP).scale(0.8)
        heading_output=Tex("Output Space f(z)").next_to(imag_label_1, UP).scale(0.8)

        self.play(Create(argand_plane_input), Write(real_label), Write(imag_label))
        self.wait()    
        self.play(Write(heading_input))
        self.wait()
        input_plane_group=VGroup(argand_plane_input,real_label,imag_label,heading_input)
        self.play(input_plane_group.animate.to_edge(LEFT))
        self.wait()
        self.play(Create(argand_plane_output), Write(real_label_1), Write(imag_label_1))
        self.wait()   
        self.play(Write(heading_output))
        self.wait()

        zs = [
    1 + 1j,
    -1 + 2j,
    -3 - 2j,
    2 + 3j,
]

        points_input = [
            argand_plane_input.n2p(z)
            for z in zs
        ]

        points_output = [
            argand_plane_output.n2p(z/2)
            for z in zs
        ]
        text_main=MathTex(r"f(z)=\frac{z}{2}", tex_to_color_map={"f(z)": RED, "z": BLUE}).to_edge(DOWN)
        self.play(Write(text_main))
        path_input = VMobject().set_points_smoothly(points_input)
        path_output = VMobject().set_points_smoothly(points_output)

        input_dot = Dot(points_input[0], color=BLUE)
        output_dot = Dot(points_output[0], color=RED)

        self.add(input_dot, output_dot)
        text_1 = always_redraw(
            lambda: Tex("Input").scale(0.8).next_to(input_dot, UP)
        )

        text_2 = always_redraw(
            lambda: Tex("Output").scale(0.8).next_to(output_dot, UP)
        )

        self.add(text_1, text_2)
        self.play(
                MoveAlongPath(input_dot, path_input),
                MoveAlongPath(output_dot, path_output),
                run_time=5,
                rate_func=linear,
        )
        
        
        self.wait()
    
        self.play(FadeOut(text_1), FadeOut(input_dot), FadeOut(output_dot), FadeOut(text_2), FadeOut(text_main))

        points_curve = [
    argand_plane_input.n2p(-3 + 0j),
    argand_plane_input.n2p(-2 + 0.4j),
    argand_plane_input.n2p(-1 + 0.5j),
    argand_plane_input.n2p(-0.5 + 0.8j),
    argand_plane_input.n2p(0 + 1j),
    argand_plane_input.n2p(1 + 1.2j),
    argand_plane_input.n2p(2 + 0.7j),
    argand_plane_input.n2p(3 +0.5j),
    argand_plane_input.n2p(4 + 0j),
]
        curve = VMobject()
        curve.set_points_smoothly(points_curve)

        self.wait()


        dot_main = Dot(
    curve.get_start(),
    color=RED
)
        trail = TracedPath(
    dot_main.get_center,
    stroke_width=4
)

        


        def z(t):
            return (
                t
                + 0.7j*np.sin(2*t)
                + 0.3j*np.sin(7*t)
                + 0.4*np.cos(3*t)
            )

        # Complex function
        def f(z):
            return z**2

        ts = np.linspace(-2.2, 2.2, 150)

        points_curve = [
            argand_plane_input.n2p(z(t))
            for t in ts
        ]

        points_curve_output = [
            argand_plane_output.n2p(f(z(t)))
            for t in ts
        ]

        curve = VMobject(color=RED)
        curve.set_points_smoothly(points_curve)

        curve_1 = VMobject(color=BLUE)
        curve_1.set_points_smoothly(points_curve_output)




  
        text_main_1=MathTex(r"f(z)=z^2", tex_to_color_map={"f(z)": RED, "z": BLUE}).to_edge(DOWN)
        self.play(Write(text_main_1))
        self.wait()

        # ============================================================
        # DRAW INPUT CURVE
        # ============================================================

        self.play(Create(curve), run_time=2)
        self.wait()

        # ============================================================
        # TRACKER
        # ============================================================

        alpha = ValueTracker(0)

        # Moving dot on input curve
        dot_main = always_redraw(
            lambda: Dot(
                curve.point_from_proportion(alpha.get_value()),
                color=RED
            )
        )

        # Moving dot on output curve
        dot_main_1 = always_redraw(
            lambda: Dot(
                curve_1.point_from_proportion(alpha.get_value()),
                color=BLUE
            )
        )

        # Output curve revealed progressively
        curve_1_partial = always_redraw(
            lambda: curve_1.copy().pointwise_become_partial(
                curve_1,
                0,
                alpha.get_value()
            )
        )

        # Trails
        trail = TracedPath(
            dot_main.get_center,
            stroke_width=4,
        )

        trail_1 = TracedPath(
            dot_main_1.get_center,
            stroke_width=4,
        )
        self.add(trail, trail_1)
        self.add(dot_main, dot_main_1)

        # ============================================================
        # ANIMATE
        # ============================================================

        self.play(
            alpha.animate.set_value(1),
            run_time=6,
            rate_func=linear,
        )

        self.wait()
        
        Group=VGroup(trail, trail_1,dot_main,dot_main_1)

        self.play(FadeOut(Group))
        self.wait()

        ############################################NEWWWWW
        def z(t):
            return 0.5*np.exp(1j*t)



        # Complex function
        def f(z):
            return z**2

        ts = np.linspace(0, np.pi, 150)

        points_curve = [
            argand_plane_input.n2p(z(t))
            for t in ts
        ]

        points_curve_output = [
            argand_plane_output.n2p(f(z(t)))
            for t in ts
        ]

        curve_new = VMobject(color=GREEN)
        curve_new.set_points_smoothly(points_curve)

        curve_1 = VMobject(color=BLUE)
        curve_1.set_points_smoothly(points_curve_output)

        # ============================================================
        # DRAW INPUT CURVE
        # ============================================================

        self.play(Create(curve_new), run_time=2)
        self.wait()

        # ============================================================
        # TRACKER
        # ============================================================

        alpha = ValueTracker(0)

        # Moving dot on input curve
        dot_main = always_redraw(
            lambda: Dot(
                curve_new.point_from_proportion(alpha.get_value()),
                color=RED
            )
        )

        # Moving dot on output curve
        dot_main_1 = always_redraw(
            lambda: Dot(
                curve_1.point_from_proportion(alpha.get_value()),
                color=BLUE
            )
        )

        # Output curve revealed progressively
        curve_1_partial = always_redraw(
            lambda: curve_1.copy().pointwise_become_partial(
                curve_1,
                0,
                alpha.get_value()
            )
        )

        # Trails
        trail = TracedPath(
            dot_main.get_center,
            stroke_width=4,
            color=BLUE,
        )

        trail_1 = TracedPath(
            dot_main_1.get_center,
            stroke_width=4,
            color=RED,
        )
        self.add(trail, trail_1)
        self.add(dot_main, dot_main_1)

        # ============================================================
        # ANIMATE
        # ============================================================

        self.play(
            alpha.animate.set_value(1),
            run_time=6,
            rate_func=linear,
        )

        self.wait()


        Group=VGroup(trail, trail_1,dot_main,dot_main_1)

        self.play(FadeOut(Group))

        output_group=VGroup(argand_plane_output, real_label_1, imag_label_1, heading_output)
        self.play( FadeOut(output_group), FadeOut(input_plane_group))
        self.wait()
        self.play(curve.animate.move_to(ORIGIN+2*LEFT), curve_new.animate.move_to(ORIGIN+1*RIGHT))
        self.play(text_main_1.animate.move_to(ORIGIN+1*DOWN))
        text_mainmain=Tex(r"Contour (C)").next_to(text_main_1,DOWN)
        self.play(Write(text_mainmain))
        self.wait() 

        
class IntegralDefintion(MovingCameraScene):
    def construct(self):
        argand_plane_input = ComplexPlane(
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
        ).scale(0.8).to_edge(LEFT)
        
        argand_plane_input.x_axis.set_color(BLUE)
        argand_plane_input.y_axis.set_color(RED)

        real_label = MathTex(r"Re").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label = MathTex(r"Im").next_to(
            argand_plane_input.y_axis.get_end(), UP
        ).scale(0.6)
        heading_input=Tex("Input Space(z)").next_to(imag_label, UP).scale(0.6)
        
        input_Group=VGroup(argand_plane_input, real_label, imag_label, heading_input)
        input_Group.move_to(ORIGIN).scale(1.25)

        text_67=MathTex(r"\int_{-3}^{2i} f(z) dz")
        text_int_1=Tex(r"So What does this Integral even mean?").scale(0.8)
        text_int_backup=Tex(r"Can it be related to area between input and output like we know it to be?").scale(0.8).next_to(text_int_1,DOWN)
        text_int_2=Tex(r"But Input and Output are in different planes, then How can Area be defined?").scale(0.8).next_to(text_int_backup, DOWN)

        self.play(Write(text_67))
        self.wait()
        self.play(text_67.animate.to_edge(UP))
        self.wait()
        self.play(Write(text_int_1))
        self.wait()
        self.play(Write(text_int_backup))
        self.wait()
        self.play(Write(text_int_2))
        self.wait()
        self.play(FadeOut(text_int_1), FadeOut(text_int_2), FadeOut(text_int_backup))
        self.wait()
        self.play(text_67.animate.to_corner(UL).scale(0.6))
        self.wait()
        self.play(Create(input_Group))
        self.wait()


        text_1=MathTex(r"-3 \rightarrow 2i", tex_to_color_map={"-3": BLUE, "2i": RED}).to_corner(UR).scale(0.8)
        self.play(Write(text_1))
        self.wait()
        
        # ============================================================
        # PARAMETRIC COMPLEX CURVE
        # ============================================================

        def f(t):

            return (
                -3*(1-t)
                + 2j*t
                - 0.5*np.sin(2*np.pi*t)*np.exp(-0.5j)
                + 0.25*np.sin(np.pi*t)*1j
    )       
            

        ts = np.linspace(0, 1, 150)

        # ============================================================
        # SAMPLE POINTS
        # ============================================================

        points_curve = [
            argand_plane_input.n2p(f(t))
            for t in ts
        ]

        # ============================================================
        # CREATE CURVE
        # ============================================================

        curve = VMobject(color=YELLOW)
        curve.set_points_smoothly(points_curve)

       
        # ============================================================
        # DISPLAY
        # ============================================================

        self.play(Create(curve))
        self.wait()
        Dot_1=Dot(
            argand_plane_input.n2p(f(1/2)), radius=0.03
        )

        self.play(Create(Dot_1))
        self.wait()

        Dot_2=Dot(
            argand_plane_input.n2p(f(1/2+0.05)), radius=0.03
        )

        self.play(FadeOut(text_1))

        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(Dot_1)
    .scale(0.2),
    run_time=3
)
        self.wait()
        text_2=MathTex(r"z", font_size=12).next_to(Dot_1,DOWN, buff=0.03)
        self.play(Write(text_2))
        self.wait()

        # ============================================================
        # SECANT VECTOR -> TANGENT DIRECTION
        # ============================================================

        t0 = 0.5

        h_tracker = ValueTracker(0.4)

        # Moving point
        Dot_2 = always_redraw(
            lambda: Dot(
                argand_plane_input.n2p(
                    f(t0 + h_tracker.get_value())
                ),
                radius=0.03,
                color=RED
            )
        )

        # Actual secant line
        secant = always_redraw(
            lambda: Line(
                Dot_1.get_center(),
                Dot_2.get_center(),
                color=GREEN,
                stroke_width=6
            )
        )

        # Fixed-length normalized secant vector
        secant_vector = always_redraw(
            lambda: Arrow(
                start=Dot_1.get_center(),
                end=(
                    Dot_1.get_center()
                    +
                    0.25
                    * (
                        Dot_2.get_center()
                        - Dot_1.get_center()
                    )
                    / np.linalg.norm(
                        Dot_2.get_center()
                        - Dot_1.get_center()
                    )
                ),
                buff=0,
                color=BLUE,
                stroke_width=6,
                max_tip_length_to_length_ratio=0.35
            )
        )

        self.play(
            Create(Dot_2),
            Create(secant),
            Create(secant_vector),
            run_time=1.5
        )

        self.wait()

        # ============================================================
        # MOVE SECOND POINT TOWARD FIRST POINT
        # ============================================================

        self.play(
            h_tracker.animate.set_value(1e-5),
            run_time=6,
            rate_func=linear
        )

        self.wait()

        # ============================================================
        # REMOVE SECANT LINE
        # ============================================================

        self.play(
            FadeOut(Dot_2),
            FadeOut(secant),
            run_time=1
        )

        self.wait()
        text_main=MathTex(r"dz", font_size=12).next_to(secant_vector.get_end(), UP, buff=0.03)
        self.play(Write(text_main))
        self.wait()

        
        self.play(Restore(self.camera.frame), FadeOut(text_main))
        self.wait()
        text_3=MathTex(r"dz=\text{Tangent Vector at }z").move_to(text_1).shift(1*LEFT).scale(0.8)
        self.play(Write(text_3))
        self.wait()
        heading_output=Tex("Output Space f(z)").scale(0.8).move_to(heading_input)
        group_input=VGroup(curve, Dot_1, secant_vector,text_2)
        heading_input_1=heading_input.copy()
        self.play(FadeOut(group_input))
        self.play(Transform(heading_input,heading_output))
        self.wait()

      
        Text_adish=MathTex(r"f(z)=a+bi", tex_to_color_map={"a": BLUE, "bi": RED}).next_to(text_1,DOWN).scale(0.8)
        arrow_1=Arrow(
            argand_plane_input.n2p(0), argand_plane_input.n2p(-3+2j), buff=0,
    color=YELLOW,
    max_tip_length_to_length_ratio=0.5
        )

        self.play(Create(Text_adish))
        self.wait()
        self.play(Create(arrow_1))
        label=MathTex(r"f(z)").scale(0.8).next_to(arrow_1.get_end(), RIGHT,buff=0.6)
        self.play(Create(label))

        group_arrow=VGroup(arrow_1, label)

        self.play(FadeOut(Text_adish),group_arrow.animate.to_edge(RIGHT).shift(0.5*LEFT))
        self.wait()
        self.play(Transform(heading_input,heading_input_1), FadeIn(group_input))
        self.wait()
        
        group_main=VGroup(imag_label,real_label, argand_plane_input, curve, Dot_1, text_2)
        self.play(FadeOut(group_main), FadeOut(label))
        self.wait()

        self.play(
    arrow_1.animate.shift(
        secant_vector.get_start() - arrow_1.get_start()
    )
)       
        self.wait()

        Vec_1=Arrow(
            arrow_1.get_start(), 
            argand_plane_input.n2p(-1.7+2.3j),  buff=0,
    color=GREEN,
    max_tip_length_to_length_ratio=0.3

        )

        self.play(Create(Vec_1))
        self.play(FadeOut(arrow_1), FadeOut(secant_vector))
        self.wait()

        self.play(FadeIn(group_main))
        self.wait()

        text_lmao=MathTex(r"f(z)dz").scale(0.6).next_to(Vec_1,UP)
        self.play(Write(text_lmao))
        self.wait()

        self.play(FadeOut(group_main), FadeOut(text_lmao), FadeOut(Vec_1))
        self.wait()

        text_new_try=Tex("Hence $f(z)dz$ means all the scaled and rotated tangential vectors in the input space").scale(0.8)
        text_new=MathTex(r"\int_a^b f(x)dx=\sum_{k=1}^{\infty} f(x_k)\cdot \Delta x").next_to(text_new_try,DOWN).scale(0.8)
        text_new_transform=MathTex(r"\int_a^b f(z)dz=\sum_{k=1}^{\infty} f(z_k)\cdot \Delta z").next_to(text_new_try,DOWN).scale(0.8)
        text_new_try_1=Tex("Hence, we take these f(z)dz vectors and add up all of them for the integral").next_to(text_new,DOWN).scale(0.8)

        self.play(Write(text_new_try))
        self.wait()
        self.play(Write(text_new))
        self.wait()
        self.play(Transform(text_new,text_new_transform))
        self.wait()
        self.play(Write(text_new_try_1))
        
        self.wait()
        self.play(FadeOut(text_new_try), FadeOut(text_new_try_1), text_new.animate.next_to(text_3,DOWN).shift(0.7*LEFT))
        self.wait()
        group_main=VGroup(imag_label,real_label, argand_plane_input, curve)
        self.play(FadeIn(group_main))
        self.wait()

        argand_plane_input_new = ComplexPlane(
            x_range=[-1, 15, 1],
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

        self.play(group_main.animate.to_edge(LEFT))
        self.wait()
        self.play(FadeOut(heading_input),Create(argand_plane_input_new))
        self.wait()


        ###############################################

        def f(z):
            return z**2

        def gamma(t):
            return (
                -3*(1-t)
                + 2j*t
                - 0.5*np.sin(2*np.pi*t)*np.exp(-0.5j)
                + 0.25*np.sin(np.pi*t)*1j
            )
         

            # ============================================================
        # PARAMETRIC CURVE
        # ============================================================

        N = 45

        ts = np.linspace(0, 1, N)

        z_points = [
            gamma(t)
            for t in ts
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points
        ]

        new_curve = VMobject()
        new_curve.set_points_smoothly(curve_points)
        new_curve.set_color(RED)

    

        # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dz = z_points[k + 1] - z_points[k]

            fz_dz = f(zk) * dz     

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
                color=GREEN,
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
        # BUILD HEAD-TO-TAIL SUM
        # ============================================================

        sum_start = argand_plane_input_new.n2p(0)

        current = sum_start

        sum_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dz = z_points[k + 1] - z_points[k]

            fz_dz = f(zk) * dz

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

        dot_final=Dot(argand_plane_input_new.n2p(9.3-2.76j)).scale(0.8)
        dot_final_label=MathTex(r"(9,\frac{8}{3})").next_to(dot_final,DOWN).scale(0.8)

        self.play(Create(dot_final))
        self.play(Create(dot_final_label))
        self.wait()

        mega_group=VGroup(curve,argand_plane_input,argand_plane_input_new,real_label,imag_label,fz_dz_arrows, dot_final,dot_final_label   )

        self.play(FadeOut(mega_group), text_67.animate.move_to(ORIGIN).scale(1/0.6 * 0.8))
        self.wait()

        text_67_2=MathTex(r"\int_{-3}^{2i} z^2 dz").scale(0.8)
        text_67_3=MathTex(r"\left[\frac{z^3}{3}\right]_{-3}^{2i}").scale(0.8).next_to(text_67_2,DOWN)
        text_67_4=MathTex(r"\frac{(2i)^3}{3}-\frac{(-3)^3}{3}").scale(0.8).next_to(text_67_3,DOWN)
        text_67_5=MathTex(r"9-\frac{8}{3}i").scale(0.8).move_to(text_67_4)

        self.play(Transform(text_67,text_67_2))
        self.wait()
        self.play(Write(text_67_3))
        self.wait()
        self.play(Write(text_67_4))
        self.wait()
        self.play(Transform(text_67_4,text_67_5))
        self.wait()

        lmao=VGroup(text_67,text_67_3,text_67_4)
        text_final=MathTex(r"\int_{-3}^{2i} f(z)dz=9-\frac{8}{3}i").scale(0.8)
        self.play(Transform(lmao, text_final))
        self.wait()
        self.play(lmao.animate.to_corner(UL))
        self.wait()


        self.play(FadeIn(mega_group))
        self.wait()


        
        

# ============================================================
# NEW CURVE FOR TRUE RIEMANN SUM DEMONSTRATION
# ============================================================

        def gamma_1(t):
            base = (-3)*(1-t) + (2j)*t

            wiggle = (
                1.1*np.sin(np.pi*t)
                + 0.35j*np.sin(2*np.pi*t)
            )

            return base + wiggle

        N_1 = 55

        z_points_1 = [
            gamma_1(t)
            for t in np.linspace(0, 1, N_1)
        ]

        curve_points_1 = [
            argand_plane_input.n2p(z)
            for z in z_points_1
        ]

        riemann_sum_1 = 0

        for k_1 in range(N_1 - 1):
            zk_1 = z_points_1[k_1]
            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]
            riemann_sum_1 += zk_1**2 * dz_1

        print("Riemann Sum =", riemann_sum_1)
        print("Exact =", 9 - 8j/3)

        new_curve_1 = VMobject()
        new_curve_1.set_points_smoothly(curve_points_1)
        new_curve_1.set_color(GREEN)

        self.play(Create(new_curve_1))
        self.wait()

        # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows_1 = VGroup()

        for k_1 in range(N_1 - 1):

            zk_1 = z_points_1[k_1]

            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]

            fz_dz_1 = (zk_1**2) * dz_1

            start_1 = argand_plane_input.n2p(zk_1)

            direction_1 = np.array([
                fz_dz_1.real,
                fz_dz_1.imag,
                0
            ])

            arrow_1 = Arrow(
                start=start_1,
                end=start_1 + direction_1,
                buff=0,
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            fz_dz_arrows_1.add(arrow_1)

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows_1],
                lag_ratio=0.08
            ),
            run_time=4
        )

        self.wait()

        # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start_1 = argand_plane_input_new.n2p(0)
        current_1 = sum_start_1

        sum_arrows_1 = VGroup()

        for k_1 in range(N_1 - 1):

            zk_1 = z_points_1[k_1]

            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]

            fz_dz_1 = (zk_1**2) * dz_1

            direction_1 = (
                argand_plane_input_new.n2p(fz_dz_1)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow_1 = Arrow(
                start=current_1,
                end=current_1 + direction_1,
                buff=0,
                color=BLUE,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            current_1 = current_1 + direction_1

            sum_arrows_1.add(new_arrow_1)

        self.play(
            *[
                Transform(
                    fz_dz_arrows_1[i],
                    sum_arrows_1[i]
                )
                for i in range(len(sum_arrows_1))
            ],
            run_time=5
        )

        self.wait()
# ============================================================
# NEW CURVE FOR TRUE RIEMANN SUM DEMONSTRATION
# ============================================================

        def gamma_1(t):

            base = (-3)*(1-t) + (2j)*t

            wiggle = (
                np.sin(np.pi*t)
                * (
                    1.2*np.sin(4*np.pi*t)
                    + 0.8j*np.cos(3*np.pi*t)
                )
            )

            return base + wiggle

        N_1 = 400

        z_points_1 = [
            gamma_1(t)
            for t in np.linspace(0, 1, N_1)
        ]

        curve_points_1 = [
            argand_plane_input.n2p(z)
            for z in z_points_1
        ]

        riemann_sum_1 = 0

        for k_1 in range(N_1 - 1):
            zk_1 = z_points_1[k_1]
            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]
            riemann_sum_1 += zk_1**2 * dz_1

        print("Riemann Sum =", riemann_sum_1)
        print("Exact =", 9 - 8j/3)

        new_curve_1 = VMobject()
        new_curve_1.set_points_smoothly(curve_points_1)
        new_curve_1.set_color(RED)

        self.play(Create(new_curve_1))
        self.wait()

        # ============================================================
        # DRAW f(z)Δz VECTORS ON CURVE
        # ============================================================

        fz_dz_arrows_1 = VGroup()

        for k_1 in range(N_1 - 1):

            zk_1 = z_points_1[k_1]

            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]

            fz_dz_1 = (zk_1**2) * dz_1

            start_1 = argand_plane_input.n2p(zk_1)

            direction_1 = np.array([
                fz_dz_1.real,
                fz_dz_1.imag,
                0
            ])

            arrow_1 = Arrow(
                start=start_1,
                end=start_1 + direction_1,
                buff=0,
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            fz_dz_arrows_1.add(arrow_1)

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows_1],
                lag_ratio=0.08
            ),
            run_time=4
        )

        self.wait()

        # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start_1 = argand_plane_input_new.n2p(0)
        current_1 = sum_start_1

        sum_arrows_1 = VGroup()

        for k_1 in range(N_1 - 1):

            zk_1 = z_points_1[k_1]

            dz_1 = z_points_1[k_1 + 1] - z_points_1[k_1]

            fz_dz_1 = (zk_1**2) * dz_1

            direction_1 = (
                argand_plane_input_new.n2p(fz_dz_1)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow_1 = Arrow(
                start=current_1,
                end=current_1 + direction_1,
                buff=0,
                color=BLUE,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            current_1 = current_1 + direction_1

            sum_arrows_1.add(new_arrow_1)

        self.play(
            *[
                Transform(
                    fz_dz_arrows_1[i],
                    sum_arrows_1[i]
                )
                for i in range(len(sum_arrows_1))
            ],
            run_time=5
        )
        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(dot_final)
    .scale(0.2),
    run_time=3
)
        self.wait(3)
        self.play(Restore(self.camera.frame))
        self.wait()


class VectorMultiplication(Scene):
    def construct(self):

        text_1=MathTex(r"a+bi= re^{i \theta}").scale(0.8)
        self.play(Write(text_1))
        self.wait()

        self.play(text_1.animate.to_corner(UR))

        self.wait()
        text_2=MathTex(r"(a+bi) \cdot (x+iy)").scale(0.8)
        self.play(Write(text_2))
        self.wait()

        text_3=MathTex(r"r_1 e^{i \theta_1} \cdot r_2 e^{i \theta_2}").next_to(text_2,DOWN).scale(0.8)
        self.play(Write(text_3))
        self.wait()

        text_4=MathTex(r"r_1r_2e^{i (\theta_1+\theta_2)}").move_to(text_3).scale(0.8)
        self.play(Transform(text_3,text_4))
        self.wait()

        group_1=VGroup(text_2,text_3)
        self.play(group_1.animate.next_to(text_1,DOWN))
        self.wait()


        argand_plane_input = ComplexPlane(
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
        

      


        input_Group=VGroup(argand_plane_input)
        self.play(Create(input_Group))
        self.wait()


        Line_1=Arrow(start=argand_plane_input.n2p(0),
                     end=argand_plane_input.n2p(1+2j), color=RED, buff=0)
        Line_2=Arrow(start=argand_plane_input.n2p(0),
            end=argand_plane_input.n2p(-2+2j), color=BLUE, buff=0)

        self.play(Create(Line_1))
        self.play(Create(Line_2))
        self.wait()

        
        
        x_axis_line = Line(
    argand_plane_input.n2p(0),
    argand_plane_input.n2p(1),
)
        y_axis_line = Line(
    argand_plane_input.n2p(0),
    argand_plane_input.n2p(1j),
)

        angle_1 = Angle(x_axis_line, Line_1,radius=0.3, color=GREEN)
        self.play(Create(angle_1))
        angle_2 = Angle(x_axis_line, Line_2, color=YELLOW, radius=0.4)
        self.play(Create(angle_2))
        self.wait()

        angular_text_1=MathTex(r"\theta_1").scale(0.6).next_to(angle_1,RIGHT).shift(0.1*UP)
        angular_text_2=MathTex(r"\theta_2").scale(0.6).next_to(angle_2,RIGHT).shift(0.4*UP+1*LEFT)
        self.play(Write(angular_text_1))
        self.play(Write(angular_text_2))
        self.wait()

        Line_1_group=VGroup(Line_1,angular_text_1,angle_1)
        self.play(Line_1_group.animate.to_edge(RIGHT))
        self.wait()

        text_1=MathTex(r"r_1").next_to(Line_1.get_end(), RIGHT, buff=0.03).scale(0.8)
        text_2=MathTex(r"r_2").next_to(Line_2.get_end(), RIGHT).scale(0.8)

        self.play(Write(text_1))
        self.play(Write(text_2))
        self.wait()
        
        Line_2_copy=Arrow(start=argand_plane_input.n2p(0),
            end=argand_plane_input.n2p(-3+3.2j), color=BLUE, buff=0)

       
        text_2_1=MathTex(r"r_1r_2").next_to(Line_2_copy.get_end(), RIGHT).scale(0.8)
        self.play(Transform(Line_2, Line_2_copy), Transform(text_2, text_2_1))
        self.wait()
        self.play(FadeOut(angular_text_2))
        self.wait()
        # ============================================================
        # SCALE r2 -> r1 r2
        # ============================================================

        Line_2_copy = Arrow(
            start=argand_plane_input.n2p(0),
            end=argand_plane_input.n2p(-3 + 3.2j),
            color=BLUE,
            buff=0
        )

        text_2_1 = MathTex(r"r_1r_2").scale(0.8)
        text_2_1.next_to(Line_2_copy.get_end(), RIGHT)

        self.play(
            Transform(Line_2, Line_2_copy),
            Transform(text_2, text_2_1)
        )

        self.wait()

        # ============================================================
        # DYNAMIC ANGLE ARC
        # ============================================================

        angle_dynamic = always_redraw(
            lambda: Angle(
                x_axis_line,
                Line_2,
                radius=0.4,
                color=YELLOW
            )
        )

        

        # Dynamic length label
        text_2_follow = always_redraw(
            lambda: MathTex(r"r_1r_2")
            .scale(0.8)
            .next_to(Line_2.get_end(), RIGHT, buff=0.4)
        )

        self.add(
            angle_dynamic,
            text_2_follow
        )

        # Hide old static label
        self.remove(text_2)

        self.wait()

        # ============================================================
        # ROTATE BY θ1 = arctan(2)
        # ============================================================

        self.play(
            Rotate(
                Line_2,
                angle=np.arctan(2),
                about_point=argand_plane_input.n2p(0)
            ),
            run_time=3,
            rate_func=smooth
        )

        self.wait()

        text_3=MathTex(r"\theta_1+\theta_2").scale(0.8).next_to(angle_dynamic,UP).shift(0.1*LEFT)
        self.play(Write(text_3))
        self.wait()
    
        