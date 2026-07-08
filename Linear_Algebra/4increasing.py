from manim import *

config.background_color = "#184c56"
Tex.set_default(color=WHITE)
MathTex.set_default(color=WHITE)


class FirstScene(Scene):

    def foot_point(self, a, b, c_value, axes):
        x = (a * c_value) / (a * a + b * b)
        y = (b * c_value) / (a * a + b * b)
        return axes.c2p(x, y)

    def make_case(self, a, b, shift, color, c):

        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=3,
            y_length=2,
            axis_config={"include_ticks": False, "include_tip": False},
        ).shift(shift)

        # -------------------------
        # LINE
        # -------------------------
        line = always_redraw(lambda: axes.plot(
            lambda x: (-a / b) * x + c.get_value() / b,
            x_range=[-3, 3],
            color=color
        ))

        # -------------------------
        # FOOT OF PERPENDICULAR
        # -------------------------
        foot = always_redraw(lambda: Dot(
            self.foot_point(a, b, c.get_value(), axes),
            color=RED,
            radius=0.05
        ))

        # -------------------------
        # PERPENDICULAR LINE
        # -------------------------
        perp = always_redraw(lambda: Line(
            axes.c2p(0, 0),
            self.foot_point(a, b, c.get_value(), axes),
            color=RED
        ))

        # -------------------------
        # SIGN LABEL
        # -------------------------
        sign_a = "+" if a > 0 else "-"
        sign_b = "+" if b > 0 else "-"

        condition_label = MathTex(
            rf"a({sign_a}),\, b({sign_b})"
        ).scale(0.5)

        condition_label.next_to(axes, DOWN, buff=0.15)

        return VGroup(axes, line, foot, perp, condition_label)

    def construct(self):

        # ---------------------------------------
        # TITLE
        # ---------------------------------------
        title = Text(
            "Different cases of perpendicular distance increasing",
            font_size=28,
            color=WHITE
        ).to_edge(UP)

        self.play(Write(title))

        # ---------------------------------------
        # GLOBAL VALUE TRACKER
        # ---------------------------------------
        c = ValueTracker(2)

        # ✅ FIXED CENTER DISPLAY (NOW ADDED TO SCENE)
        c_value_display = always_redraw(lambda: VGroup(
            MathTex("c ="),
            DecimalNumber(c.get_value(), num_decimal_places=2)
        ).arrange(RIGHT, buff=0.2)
         .scale(1.2)
         .move_to(ORIGIN)
        )

        self.add(c_value_display)  # IMPORTANT: makes it visible

        # ---------------------------------------
        # CASES (4 quadrants)
        # ---------------------------------------
        cases = [
            (1, 1, LEFT * 3 + UP * 1.5, BLUE),
            (-1, 1, RIGHT * 3 + UP * 1.5, GREEN),
            (-1, -1, LEFT * 3 + DOWN * 1.5, RED),
            (1, -1, RIGHT * 3 + DOWN * 1.5, ORANGE)
        ]

        all_groups = VGroup()

        for a, b, shift, color in cases:
            group = self.make_case(a, b, shift, color, c)
            all_groups.add(group)

        # ---------------------------------------
        # SHOW ALL AT ONCE
        # ---------------------------------------
        self.play(Create(all_groups))
        self.wait()

        # ---------------------------------------
        # ANIMATE c INCREASING (SYNCHRONIZED)
        # ---------------------------------------
        self.play(c.animate.set_value(3), run_time=6)
        self.wait()