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


class pathofindepedence(MovingCameraScene):
    def construct(self):
        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-1, 4, 1], 
            x_length=4, 
            y_length=3,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).to_edge(LEFT).to_edge(UP)

        real_label = MathTex(r"Re").next_to(
            argand_plane_input.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label = MathTex(r"Im").next_to(
            argand_plane_input.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)


        self.play(Create(argand_plane_input))
        self.play(Write(real_label))
        self.play(Write(imag_label))
        self.wait()


        argand_plane_input_1 = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-1, 4, 1], 
            x_length=4, 
            y_length=3,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).to_edge(LEFT).to_edge(DOWN)

        real_label_dupli = MathTex(r"Re").next_to(
            argand_plane_input_1.x_axis.get_end(), RIGHT
        ).scale(0.6)

        imag_label_dupli = MathTex(r"Im").next_to(
            argand_plane_input_1.y_axis.get_end(), UP, buff=0.03
        ).scale(0.6)


        self.play(Create(argand_plane_input_1))
        self.play(Write(real_label_dupli))
        self.play(Write(imag_label_dupli))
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

        real_label_new = MathTex(r"Re").next_to(
            argand_plane_input_new.x_axis.get_end(), RIGHT,buff=0.03
        ).scale(0.6)

        imag_label_new = MathTex(r"Im").next_to(
            argand_plane_input_new.y_axis.get_end(), UP
        ).scale(0.6)


        self.play(Create(argand_plane_input_new))
        self.play(Write(real_label_new))
        self.play(Write(imag_label_new))
        self.wait()
        
        def gamma(t):
            return (-3)*(1-t) + (2j)*t + 0.8j*np.sin(np.pi*t)

        N = 45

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

            dz = z_points[k + 1] - z_points[k]

            fz_dz = (zk**2) * dz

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


        Group_mega=VGroup(fz_dz_arrows, real_label,imag_label, argand_plane_input, new_curve)
        self.play(Group_mega.animate.to_edge(LEFT))
        self.wait()

        self.camera.frame.save_state()
        



        

                # ============================================================
        # BUILD HEAD-TO-TAIL SUM INSIDE argand_plane_input_new
        # ============================================================

        sum_start = argand_plane_input_new.n2p(0)
        current = sum_start

        sum_arrows = VGroup()

        for k in range(N - 1):

            zk = z_points[k]

            dz = z_points[k + 1] - z_points[k]

            fz_dz = (zk**2) * dz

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
                max_tip_length_to_length_ratio=0.25,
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



        ##########AIGHT BRUV

        def gamma(t):
            P0, P1, P2 = -3+0j, -1-2j, 2j 
            return (1-t)**2 * P0 + 2*(1-t)*t * P1 + t**2 * P2

        N = 45

        z_points = [
            gamma(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input_1.n2p(z)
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

            dz = z_points[k + 1] - z_points[k]

            fz_dz = (zk**2) * dz

            start = argand_plane_input_1.n2p(zk)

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

            dz = z_points[k + 1] - z_points[k]

            fz_dz = (zk**2) * dz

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
                color=YELLOW,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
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
        
        dot_1=Dot(argand_plane_input_new.n2p(9-2.67j), radius=0.02)
        self.play(Create(dot_1))
        self.play(
    self.camera.frame.animate
    .move_to(argand_plane_input_new.n2p(9-2.67j))
    .scale(0.3),
    run_time=3
)
        self.wait()


class LOOPandSquares(MovingCameraScene):
    def construct(self):
        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-1, 4, 1], 
            x_length=10, 
            y_length=9,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).shift(2*UP)

        

        def gamma_top(t):
            return (-3)*(1-t) + (2j)*t + 0.8j*np.sin(np.pi*t)

        N = 25

        z_points = [
            gamma_top(t)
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



        def gamma_bottom(t):
            P0, P1, P2 = -3+0j, -1-2j, 2j   # P1 is the "control point" pulling the curve
            return (1-t)**2 * P0 + 2*(1-t)*t * P1 + t**2 * P2

        N = 25

        z_points_1 = [
            gamma_bottom(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points_1
        ]

        new_curve_1 = VMobject()
        new_curve_1.set_points_smoothly(curve_points)
        new_curve_1.set_color(RED)

        self.play(Create(new_curve_1))
        self.wait()

        
        top_pts = [
    argand_plane_input.n2p(gamma_top(t))
    for t in np.linspace(0, 1, 300)
]

        bottom_pts = [
            argand_plane_input.n2p(gamma_bottom(t))
            for t in np.linspace(0, 1, 300)
        ]

        boundary_pts = top_pts + bottom_pts[::-1]

        # shapely polygon for inside/outside testing
        poly = SPolygon([(p[0], p[1]) for p in boundary_pts])

        # ============================================================
        # CREATE SQUARES INSIDE REGION
        # ============================================================

        square_size = 0.18

        inside_squares = VGroup()

        xmin = min(p[0] for p in boundary_pts)
        xmax = max(p[0] for p in boundary_pts)

        ymin = min(p[1] for p in boundary_pts)
        ymax = max(p[1] for p in boundary_pts)

        for x in np.arange(xmin, xmax, square_size):
            for y in np.arange(ymin, ymax, square_size):

                if poly.contains(Point(x, y)):

                    sq = Square(
                        side_length=square_size,
                        stroke_width=1,
                    )

                    sq.move_to([x, y, 0])

                    inside_squares.add(sq)

        # ============================================================
        # ANIMATE
        # ============================================================

        self.play(
            LaggedStart(
                *[Create(s) for s in inside_squares],
                lag_ratio=0.002
            ),
            run_time=3
        )
        
        self.wait()
        first_square = inside_squares[55]
        self.play(first_square.animate.set_fill(PINK, opacity=1))

        self.camera.frame.save_state()
        
        self.play(
    self.camera.frame.animate
    .move_to(first_square)
    .scale(0.2),
    run_time=3
)
        highlight_square=first_square.copy()
        self.add(highlight_square)
        curve_main=VGroup(new_curve, new_curve_1)
        mega_group=VGroup(inside_squares, curve_main)

        self.play(FadeOut(mega_group))
        self.wait()

        vertices = first_square.get_vertices()
        self.play(highlight_square.animate.set_fill(PINK, opacity=0))


        top_arrow = Arrow(
    vertices[0],
    (vertices[0] + vertices[1]) / 2,
    buff=0,
    color=RED,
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
            color=GREEN,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.5
        )

        
        # self.play(bottom_line.animate.set_color(GREEN))
        self.play(Create(bottom_arrow))
        self.wait() 
        
        self.play(Create(left_arrow))
        self.wait()
        self.play( Create(top_arrow))
        self.wait()
        self.play( Create(right_arrow))
        self.wait()

        group_hor=VGroup(bottom_arrow, top_arrow)
        group_ver=VGroup(left_arrow, right_arrow)

        self.play(FadeOut(group_ver))
        self.wait()

        text_1=MathTex(r"f(bottom) \approx f(top)", font_size=8).next_to(highlight_square,RIGHT, buff=0.03)
        self.play(Write(text_1))
        self.wait()

        self.play(FadeOut(highlight_square))
        self.wait()
        self.play(top_arrow.animate.scale(1.5).rotate(PI/180 * -35,about_point=vertices[0]), 
                  bottom_arrow.animate.scale(1.5).rotate(PI/180*-35, about_point=vertices[2])
                  )
        
        text_2=MathTex(r"f(z) dz", font_size=8).move_to(self.camera.frame.get_corner(UL)+RIGHT*0.5+DOWN*0.5)
        self.play(Write(text_2))

        self.play(text_1.animate.move_to(self.camera.frame.get_corner(UR)+LEFT*0.5 + DOWN*0.5))
        self.wait()

        self.play(FadeIn(highlight_square))
        self.wait()
        self.play(FadeIn(group_ver))
        text_3=MathTex(r"f(left) \approx f(right)", font_size=8).next_to(text_1,DOWN)
        self.play(Write(text_3))

        self.play(left_arrow.animate.scale(2).rotate(PI/180 * -75,about_point=vertices[3]), 
                  right_arrow.animate.scale(2).rotate(PI/180*-75, about_point=vertices[1])
                  )
        
        self.wait()

        text_4=MathTex(r"f(side) \approx f(opposite)", font_size=8).move_to(text_1)
        text_group=VGroup(text_1,text_3)
        self.play(Transform(text_group,text_4))
        self.wait()

        text_main=MathTex(r"\int_\square f(z) dz", font_size=8).move_to(text_2)
        self.play(Transform(text_2,text_main))
        self.wait()

        self.play(bottom_arrow.animate.move_to(top_arrow.get_start()))
        self.play(right_arrow.animate.move_to(left_arrow.get_start()))
        self.wait()
        self.play(FadeOut(group_hor), FadeOut(group_ver))
        self.wait()

        text_main=MathTex(r"\int_\square f(z) dz=0", font_size=8).move_to(text_2)
        self.play(Transform(text_2,text_main))

        self.wait()
        first_square.set_fill(PINK,opacity=0)
        self.play(text_2.animate.scale(3).to_edge(UR))
        self.play(text_group.animate.scale(3).next_to(text_2,DOWN))
        self.wait()

        self.play(
            Restore(self.camera.frame), 
            FadeIn(mega_group))
        self.wait()


class greenestheorem(MovingCameraScene):
    def construct(self):
        argand_plane_input = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-1, 4, 1], 
            x_length=10, 
            y_length=9,
            axis_config={
        "include_ticks": True,
    },
            background_line_style={
        "stroke_opacity": 0,
    },
        ).shift(2*UP)

        

        def gamma_top(t):
            return (-3)*(1-t) + (2j)*t + 0.8j*np.sin(np.pi*t)

        N = 45

        z_points = [
            gamma_top(t)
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



        def gamma_bottom(t):
            P0, P1, P2 = -3+0j, -1-2j, 2j   # P1 is the "control point" pulling the curve
            return (1-t)**2 * P0 + 2*(1-t)*t * P1 + t**2 * P2

        N = 45

        z_points_1 = [
            gamma_bottom(t)
            for t in np.linspace(0, 1, N)
        ]

        curve_points = [
            argand_plane_input.n2p(z)
            for z in z_points_1
        ]

        new_curve_1 = VMobject()
        new_curve_1.set_points_smoothly(curve_points)
        new_curve_1.set_color(RED)

        self.play(Create(new_curve_1))
        self.wait()

        
        top_pts = [
    argand_plane_input.n2p(gamma_top(t))
    for t in np.linspace(0, 1, 300)
]

        bottom_pts = [
            argand_plane_input.n2p(gamma_bottom(t))
            for t in np.linspace(0, 1, 300)
        ]

        boundary_pts = top_pts + bottom_pts[::-1]

        # shapely polygon for inside/outside testing
        poly = SPolygon([(p[0], p[1]) for p in boundary_pts])

        # ============================================================
        # CREATE SQUARES INSIDE REGION
        # ============================================================

        square_size = 0.18

        inside_squares = VGroup()

        xmin = min(p[0] for p in boundary_pts)
        xmax = max(p[0] for p in boundary_pts)

        ymin = min(p[1] for p in boundary_pts)
        ymax = max(p[1] for p in boundary_pts)

        for x in np.arange(xmin, xmax, square_size):
            for y in np.arange(ymin, ymax, square_size):

                if poly.contains(Point(x, y)):

                    sq = Square(
                        side_length=square_size,
                        stroke_width=1,
                    )

                    sq.move_to([x, y, 0])

                    inside_squares.add(sq)

        # ============================================================
        # ANIMATE
        # ============================================================

        self.play(
            LaggedStart(
                *[Create(s) for s in inside_squares],
                lag_ratio=0.002
            ),
            run_time=3
        )
        
        self.wait()
        labels = VGroup()

        for i, sq in enumerate(inside_squares):
            label = Text(str(i), font_size=4)
            label.move_to(sq.get_center())
            labels.add(label)

        # self.add(labels)
        
        text_1=MathTex(r"\int_\square f(z)dz=0").scale(0.8).to_edge(UR)
        text_2=MathTex(r"f(side) \approx f(opposite)").scale(0.7).next_to(text_1,DOWN)
        self.play(Write(text_1))
        self.play(Write(text_2))
        self.wait()

        
        first_square = inside_squares[308]
  

        second_square = inside_squares[291]
    

        third_square = inside_squares[290]
 
        fourth_square = inside_squares[307]
        self.play(fourth_square.animate.set_fill(PINK, opacity=1), first_square.animate.set_fill(PINK, opacity=1)
                  ,second_square.animate.set_fill(PINK, opacity=1), third_square.animate.set_fill(PINK, opacity=1))
        self.camera.frame.save_state()
        
        first_square_1=first_square.copy()
        second_square_1=second_square.copy()
        third_square_1=third_square.copy()
        fourth_square_1=fourth_square.copy()
        group_main=VGroup(new_curve, new_curve_1, inside_squares)
        squares_group=VGroup(first_square_1,second_square_1,third_square_1,fourth_square_1)

        self.add(squares_group)
        self.play((FadeOut(inside_squares)))
        self.play(
    self.camera.frame.animate
    .move_to(squares_group)
    .scale(0.2),
    run_time=3
)       
        self.wait()
        self.play(

            first_square_1.animate.set_fill(PINK, opacity=0), 
            second_square_1.animate.set_fill(PINK, opacity=0), 
            third_square_1.animate.set_fill(PINK, opacity=0), 
            fourth_square_1.animate.set_fill(PINK, opacity=0)
        )
        self.wait()

        
        vertices = first_square_1.get_vertices()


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
            color=GREEN,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.5
        )

        arrow_group_1=VGroup(bottom_arrow,left_arrow,top_arrow,right_arrow)
        self.play(Create(arrow_group_1))



        vertices = second_square_1.get_vertices()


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
            color=GREEN,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.5
        )

        arrow_group_2=VGroup(bottom_arrow,left_arrow,top_arrow,right_arrow)
        self.play(Create(arrow_group_2))


        vertices = third_square_1.get_vertices()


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
            color=GREEN,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.5
        )

        arrow_group_3=VGroup(bottom_arrow,left_arrow,top_arrow,right_arrow)
        self.play(Create(arrow_group_3))


        vertices = fourth_square_1.get_vertices()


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
            color=GREEN,
            max_tip_length_to_length_ratio=0.5
        )

        left_arrow = Arrow(
            vertices[3],
            (vertices[3] + vertices[0]) / 2,
            buff=0,
            color=RED,
            max_tip_length_to_length_ratio=0.5
        )

        arrow_group_4=VGroup(bottom_arrow,left_arrow,top_arrow,right_arrow)
        self.play(Create(arrow_group_4))

  

        group_fade=VGroup(arrow_group_1[3],arrow_group_1[0], arrow_group_2[1], arrow_group_2[0],
                          arrow_group_3[2], arrow_group_3[1], arrow_group_4[2], arrow_group_4[3])

        self.wait(2)
        self.play(FadeOut(group_fade))
        self.wait()
        vertices = inside_squares[271].get_vertices()


        top_arrow_1 = Arrow(
    vertices[0],
    (vertices[0] + vertices[1]) / 2,
    buff=0,
    color=YELLOW,
    max_tip_length_to_length_ratio=0.5
)
        vertices = inside_squares[322].get_vertices()


        top_arrow_2 = Arrow(
    vertices[0],
    (vertices[0] + vertices[1]) / 2,
    buff=0,
    color=YELLOW,
    max_tip_length_to_length_ratio=0.5
)
        squares_second=VGroup(inside_squares[271], inside_squares[322], inside_squares[270], inside_squares[321])
        self.play(Create(squares_second))
        self.wait()
        
        arrow_fade=VGroup(arrow_group_1[1], arrow_group_2[3], arrow_group_3[3], arrow_group_3[0], arrow_group_4[1], arrow_group_4[0])

        self.play(FadeOut(arrow_fade), FadeIn(top_arrow_1), FadeIn(top_arrow_2))
        self.wait()

        # first-left, first-bottom,
        # second-right, second-bottom,
        # third-top, third-right
        # fourth-top, fourth-left

        squares_lmao = VGroup(
 
    inside_squares[291],
    inside_squares[308],
   
    
    inside_squares[290],
    inside_squares[307], 
)       
        self.play(FadeOut(squares_second),FadeOut(squares_group), FadeOut(third_square_1), FadeOut(fourth_square_1))
        self.wait(2)
        
        self.play(
    Restore(self.camera.frame),
    run_time=2
)
        self.wait()
        # bottom, right, top, left


        indices = [
            271, 291, 308, 322, 332, 336,
            335, 334, 334, 327, 326,
            325,249,10,
            324,9,226,202,333,
            323, 178, 153, 129, 128, 106, 85, 84,
            65, 64, 47, 46, 32, 31, 19, 18,
            17, 8, 7, 2, 1, 0, 3, 9, 20, 33, 48, 66,
            86, 107, 130, 154, 179, 203, 204, 227,
            228, 229, 250, 251, 272, 273, 274, 275,
            292, 293, 294, 295, 309, 310, 311, 312
        ]

        squares_lmao_1 = VGroup(
            *[inside_squares[i] for i in indices]
)       
        squares_lmao_1.set_fill(YELLOW, opacity=0.5)
        self.play(FadeIn(squares_lmao_1))
        self.wait()


        

        squares_group=VGroup(first_square_1,second_square_1,third_square_1,fourth_square_1, arrow_group_1, arrow_group_2, arrow_group_3, arrow_group_4)

        self.play(squares_group.animate.to_edge(LEFT))    
        self.play(squares_group.animate.scale(3))
        self.wait()    

        text_3=Tex(r"Since every adjacent square cancels out one f(z).dz vector\\" 
        r"on one side the only squares that remain are ones along the edges").scale(0.6).to_edge(RIGHT)

        text_4=Tex(r"However within that suqares only those edges remain that are\\" 
        "in contact with edges and those dz vector perfectly trace out the tangential vector of the loops. ").scale(0.6).next_to(text_3,DOWN)

        self.play(Write(text_3))
        self.wait()
        self.play(Write(text_4))
        self.wait()

        text_4_1=MathTex(r"\sum \text{Remaining f(z)dz along the curve}").scale(0.8).to_edge(DOWN)
        text_5=MathTex(r"\sum \text{Remaining f(z)dz along the curve}= \int \text{All inside Squares}").scale(0.8).move_to(text_4_1)
        text_6=MathTex(r"\sum \text{Remaining f(z)dz along the curve}=\int \text{All inside Squares}= \oint_{C} f(z)dz").scale(0.8).move_to(text_4_1)
        text_7=MathTex(r"\sum \text{Remaining f(z)dz along the curve}=0= \oint_{C} f(z)dz").scale(0.8).move_to(text_4_1)
        text_8=MathTex(r"\oint_{C} f(z)dz=0").scale(0.8).move_to(text_4_1)
        self.play(Write(text_4_1))
        self.wait()
        self.play(Transform(text_4_1,text_5))
        self.wait()
        self.play(Transform(text_4_1,text_6))
        self.wait()
        self.play(text_1.animate.scale(1.4))
        self.play(text_1.animate.scale(1/1.4))
        self.play(Transform(text_4_1,text_7))
        self.wait()
        self.play(Transform(text_4_1,text_8))
        self.wait()

        self.play(FadeOut(text_1), FadeOut(text_3), FadeOut(text_4), text_2.animate.move_to(text_1), FadeOut(squares_lmao_1))
        self.wait()

        # ============================================================
        # DRAW f(z)Δz VECTORS ON BOTH CURVES
        # ============================================================

        fz_dz_arrows = VGroup()

        all_vectors = []

        # ---------- BOTTOM CURVE ----------
        for k in range(N - 1):

            zk = z_points_1[k]
            dz = z_points_1[k + 1] - z_points_1[k]

            fz_dz = zk**2 * dz

            all_vectors.append(fz_dz)

            start = argand_plane_input.n2p(zk)

            arrow = Arrow(
                start=start,
                end=start + np.array([
                    fz_dz.real,
                    fz_dz.imag,
                    0
                ]),
                buff=0,
                color=GREEN,
                stroke_width=4,
            )

            fz_dz_arrows.add(arrow)

        # ---------- TOP CURVE (REVERSED ORIENTATION) ----------

        z_top_rev = z_points[::-1]

        for k in range(N - 1):

            zk = z_top_rev[k]
            dz = z_top_rev[k + 1] - z_top_rev[k]

            fz_dz = zk**2 * dz

            all_vectors.append(fz_dz)

            start = argand_plane_input.n2p(zk)

            arrow = Arrow(
                start=start,
                end=start + np.array([
                    fz_dz.real,
                    fz_dz.imag,
                    0
                ]),
                buff=0,
                color=YELLOW,
                stroke_width=4,
            )

            fz_dz_arrows.add(arrow)

        

        self.play(
            LaggedStart(
                *[Create(a) for a in fz_dz_arrows],
                lag_ratio=0.03
            ),
            run_time=5
        )

        

        # ============================================================
        # BUILD HEAD-TO-TAIL SUM OF BOTH CURVES
        # ============================================================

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

        sum_arrows = VGroup()

        current = argand_plane_input_new.n2p(0)

        for vec in all_vectors:

            direction = (
                argand_plane_input_new.n2p(vec)
                - argand_plane_input_new.n2p(0)
            )

            new_arrow = Arrow(
                start=current,
                end=current + direction,
                buff=0,
                stroke_width=4,
                max_tip_length_to_length_ratio=0.25,
            )

            current = current + direction

            sum_arrows.add(new_arrow)

        # Create the new plane first
        self.play(Create(argand_plane_input_new))

        # Transform ALL arrows simultaneously
        self.play(
            Transform(
                fz_dz_arrows,
                sum_arrows
            ),
            run_time=5
        )
        
        self.play(text_4_1.animate.scale(1.3))
        self.play(text_4_1.animate.scale(1/1.3))
        self.wait(2) 

        self.play(FadeOut(argand_plane_input_new), FadeOut(fz_dz_arrows))


        self.wait()

        self.play(new_curve.animate.set_color(ORANGE), new_curve_1.animate.set_color(GREEN))
        new_curve_copy=new_curve.copy()
        new_curve_1_copy=new_curve_1.copy()
        self.add(new_curve,new_curve_1)
        t = 0.6

        p1 = argand_plane_input.n2p(gamma_top(t))
        p2 = argand_plane_input.n2p(gamma_top(t + 0.02))

        direction_arrow = Arrow(
            start=p2,
            end=p1,
            buff=0,
            color=WHITE,
            stroke_width=6,
            max_tip_length_to_length_ratio=3,
        )

        

        self.add(direction_arrow)

        p1 = argand_plane_input.n2p(gamma_bottom(t))
        p2 = argand_plane_input.n2p(gamma_bottom(t + 0.02))
        direction_arrow_1 = Arrow(
            start=p1,
            end=p2,
            buff=0,
            color=WHITE,
            stroke_width=6,
            max_tip_length_to_length_ratio=3,
        )

        

        self.add(direction_arrow_1)
        self.wait()

        label_1=MathTex(r"C_2").next_to(direction_arrow, UP)
        label_2=MathTex(r"C_1").next_to(direction_arrow_1,RIGHT)
        self.play(Write(label_1), Write(label_2))
        self.wait()
        label_point=MathTex(r"a").next_to(argand_plane_input.n2p(-3), LEFT)
        label_point_1=MathTex(r"b").next_to(argand_plane_input.n2p(0+2j), RIGHT)

        self.play(Write(label_point))
        self.play(Write(label_point_1))
        self.wait()
        text_main=MathTex(
    r"\int_{C_1:\,a\to b} f(z)\,dz"
).to_edge(RIGHT).scale(0.8)
        text_main_1=MathTex(
    r"\int_{C_2:\,b\to a} f(z)\,dz"
).next_to(text_main, DOWN).scale(0.8)
        self.play(Transform(new_curve_copy,text_main))
        self.play(Transform(new_curve_1_copy,text_main_1))
        self.wait()

        text_massive=MathTex(r"\int_{C_1:\,a\to b} f(z)\,dz+ \int_{C_2:\,b\to a} f(z)\,dz=0").move_to(text_4_1)
        tex_massive_1=MathTex(r"\int_{C_1:\,a\to b} f(z)\,dz=- \int_{C_2:\,b\to a} f(z)\,dz").move_to(text_4_1)
        text_final=MathTex(r"\int_{C_1:\,a\to b} f(z)\,dz= \int_{C_2:\,a\to b} f(z)\,dz=0").move_to(text_4_1)

        self.play(Transform(text_4_1,text_massive))
        self.wait()
        self.play(Transform(text_4_1,tex_massive_1))
        self.wait()
        self.play(Transform(text_4_1,text_final))
        self.wait()

        p1 = argand_plane_input.n2p(gamma_top(t))
        p2 = argand_plane_input.n2p(gamma_top(t + 0.02))

        direction_arrow_gg = Arrow(
            start=p1,
            end=p2,
            buff=0,
            color=WHITE,
            stroke_width=6,
            max_tip_length_to_length_ratio=3,
        )

        
        self.play(Transform(direction_arrow, direction_arrow_gg))
        self.wait()
        
        self.play(
            FadeOut(Group(*[m for m in self.mobjects if m != text_2])),
            text_2.animate.move_to(ORIGIN)
        )
        
        self.wait()
        