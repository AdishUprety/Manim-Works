from manim import *
import numpy as np
config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)


        
        
class TwoLineGraph(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-2, 8, 1],   # small negative region
            y_range=[-1, 7, 1],   # small negative region
            x_length=6,
            y_length=6,
            axis_config={
                "include_ticks": False,
                "include_tip":False,
            }
        )

        labels = axes.get_axis_labels(x_label="x", y_label="y")

        # Example lines
        line1 = axes.plot(
            lambda x: -0.8*x + 5,
            x_range=[-0.5, 7],
            color=BLUE
        )

        line2 = axes.plot(
            lambda x: -1.3*x + 6,
            x_range=[-0.5, 5.5],
            color=RED
        )

        region_1 = Polygon(
    axes.c2p(0, 0),
    axes.c2p(0, 5),
    axes.c2p(6.25, 0),
    color=BLUE,          # border color
    fill_color=YELLOW,     # fill color
    fill_opacity=0.7       # 1 = fully opaque
)
        
        self.play(Create(axes), Write(labels))
        self.play(Create(line1))
        self.wait(1)
        self.play(FadeIn(region_1))
        self.wait()
        group1=VGroup(line1, region_1)
        self.play(FadeOut(group1))
        self.wait()




        self.play(Create(line2))

        region_2 = Polygon(
    axes.c2p(0, 0),
    axes.c2p(0, 6),
    axes.c2p(4.615, 0),
    color=RED,          # border color
    fill_color=ORANGE,     # fill color
    fill_opacity=0.7       # 1 = fully opaque
)
        self.play(FadeIn(region_2))
        self.wait()
        group2=VGroup(line2, region_2)
        self.wait(1)
        self.play(FadeIn(group1))
        self.wait()

        intersection_region=Polygon(
            axes.c2p(0,0), axes.c2p(0,5), axes.c2p(2,3.4), axes.c2p(4.61,0), 
            color=WHITE, 
            fill_color=GREEN,     # fill color
    fill_opacity=0.7
        )

        # region_group=VGroup(region_1, region_2)
        self.play(FadeOut(region_2),FadeOut(region_1),FadeIn(intersection_region))
        self.wait()
        self.play(FadeOut(line1),FadeOut(line2))
        self.wait()

        group_main=VGroup(axes,labels,intersection_region)
        self.play(group_main.animate.to_edge(LEFT))
        self.wait()

        # ==========================================
        # Objective Function Graph
        # ==========================================

        a = 2
        b = 3
        graph_lines = []

        obj_axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 20, 5],
            x_length=4,
            y_length=4,
            axis_config={
                "include_tip": False,
                "include_ticks": False,
            }
        ).to_edge(RIGHT)

        obj_labels = obj_axes.get_axis_labels(
            x_label="Point",
            y_label="ax+by"
        )

        self.play(
            Create(obj_axes),
            Write(obj_labels)
        )

        # Feasible points to visit
        points = [
            (1, 1),
            (0,5),
            (0.5, 4),
            (2, 3.4),
            (4, 0.5),

        ]

        # Moving point in feasible region
        dot = Dot(
            axes.c2p(*points[0]),
            color=YELLOW
        )

        self.play(FadeIn(dot))

        # First objective point
        z0 = a * points[0][0] + b * points[0][1]

        obj_dot = Dot(
            obj_axes.c2p(0, z0),
            color=RED
        )

        self.play(FadeIn(obj_dot))

        prev_graph_point = obj_axes.c2p(0, z0)

        

        for i, (x, y) in enumerate(points[1:], start=1):

            z = a*x + b*y

            new_graph_point = obj_axes.c2p(i, z)

            graph_dot = Dot(
                new_graph_point,
                color=RED
            )

            graph_line = Line(
    prev_graph_point,
    new_graph_point,
    color=RED
)

            graph_lines.append(graph_line)


            self.play(
                dot.animate.move_to(axes.c2p(x, y)),
                Transform(obj_dot, graph_dot),
                Create(graph_line),
                run_time=3 
            )

            prev_graph_point = new_graph_point

        self.wait(2)

        line_y = 16

        dotted_line = DashedLine(
            start=obj_axes.c2p(0, line_y),
            end=obj_axes.c2p(4, line_y),
            dash_length=0.1,
            color=YELLOW
        )

        label = Tex("Max?").scale(0.8).next_to(
            obj_axes.c2p(3, line_y),
            UP,
            buff=0.2
        )

        self.play(
            Create(dotted_line),
            Write(label)
        )

        self.wait()


        self.play(
    FadeOut(dot),
    FadeOut(dotted_line),
    FadeOut(label),
    FadeOut(obj_dot),
    *[FadeOut(line) for line in graph_lines], 
    
)        
        self.wait()

        text_2=Tex(r"Fundamental Theorem of Linear Programming").scale(0.8).shift(3*DOWN)
        text_1=Tex("The maximum Value of objective function occurs at the vertex").scale(0.8).next_to(text_2,DOWN)
        self.play(Write(text_2))
        self.play(Write(text_1))

                # ==========================================
        # Objective Function Graph
        # ==========================================

        a = 2
        b = 3
        graph_lines = []



        # Feasible points to visit
        points = [
            (0,0),
            (0,5),
            (2,3.4),
            (4.61, 0),

        ]

        # Moving point in feasible region
        dot = Dot(
            axes.c2p(*points[0]),
            color=YELLOW
        )

        self.play(FadeIn(dot))

        # First objective point
        z0 = a * points[0][0] + b * points[0][1]

        obj_dot = Dot(
            obj_axes.c2p(0, z0),
            color=RED
        )

        self.play(FadeIn(obj_dot))

        prev_graph_point = obj_axes.c2p(0, z0)

        

        for i, (x, y) in enumerate(points[1:], start=1):

            z = a*x + b*y

            new_graph_point = obj_axes.c2p(i, z)

            graph_dot = Dot(
                new_graph_point,
                color=RED
            )

            graph_line = Line(
    prev_graph_point,
    new_graph_point,
    color=RED
)

            graph_lines.append(graph_line)


            self.play(
                dot.animate.move_to(axes.c2p(x, y)),
                Transform(obj_dot, graph_dot),
                Create(graph_line),
                run_time=3 
            )

            prev_graph_point = new_graph_point

        self.wait(2)



       



        