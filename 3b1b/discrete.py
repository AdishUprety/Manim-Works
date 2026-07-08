from manim import *
import numpy as np
config.background_color = "#184c56"

Tex.set_default(color="#f4e49c", font_size=40)
MathTex.set_default(color="#f3e190", font_size=40)

class ChoicesTable(Scene):
    def construct(self):
       
        math_text = Tex(r"[0,1]")
        self.play(Write(math_text))
        self.wait(1)

        number_line = NumberLine(
            x_range=[0, 1, 1],
            length=10,
            include_numbers=True,
        )
        self.play(FadeOut(math_text))
        self.play(Create(number_line))
        self.wait(1)

        dot_half = Dot(number_line.n2p(1/2), color=PINK)
        dot_sqrt2 = Dot(number_line.n2p(1/np.sqrt(2)), color=RED)
        dot_pi = Dot(number_line.n2p(1/np.pi), color=PURPLE)
        

        label_pi = DecimalNumber(1/np.pi, num_decimal_places=3, color=BLUE).next_to(dot_pi, UP, buff=0.4).set_opacity(0)
        label_half = DecimalNumber(1/2, num_decimal_places=3, color=PINK).next_to(dot_half, UP, buff=0.4).set_opacity(0)
        label_sqrt2 = DecimalNumber(1/np.sqrt(2), num_decimal_places=3, color=RED).next_to(dot_sqrt2, UP, buff=0.4).set_opacity(0)
        
    
        tracker = ValueTracker(0)
        moving_dot = Dot(color=YELLOW)
        moving_dot.add_updater(
            lambda d: d.move_to(number_line.n2p(tracker.get_value()))
        )

        counter = DecimalNumber(
            0,
            num_decimal_places=3,
            color="#f4e49c"
        )
        counter.add_updater(
            lambda m: m.set_value(tracker.get_value()).next_to(moving_dot, UP)
        )

        # ✅ Add them to the scene
        self.add(moving_dot, counter)

        # Animate the tracker
        self.play(tracker.animate.set_value(1), run_time=4)
        self.wait()


        label_pi_1=MathTex(r"\frac{1}{\pi}", font_size=32).move_to(label_pi)
        label_half_1=MathTex(r"\frac{1}{2}", font_size=32).move_to(label_half)
        label_sqrt2_1=MathTex(r"\frac{1}{\sqrt{2}}", font_size=32).move_to(label_sqrt2)


        self.play(Create(dot_half))
        self.play(Write(label_half_1))

        self.wait(1)

        
        
        self.play(Create(dot_sqrt2))
        self.play(Write(label_sqrt2_1))
        self.wait(1)

        self.play(Create(dot_pi))
        self.play(Write(label_pi_1))
        self.wait(1)

        lmao=VGroup(number_line,dot_half, dot_pi,dot_sqrt2, moving_dot,counter,label_pi_1, label_sqrt2_1)

        probability_label=MathTex(r"P \left( \frac{1}{2}\right)=?").move_to(label_half_1)

        self.play(FadeOut(lmao))
        self.wait(1)
        self.play(Transform(label_half_1, probability_label))
        self.wait(1)

        probability_label_1=MathTex(r"P \left( \frac{1}{2}\right)= \frac{\text{Number of 1/2 in the Sample}}{\text{Sample Space}}").move_to(label_half_1)
        self.play(Transform(label_half_1,probability_label_1))
        self.wait(1)
        probability_label_2=MathTex(r"P \left( \frac{1}{2}\right)= \frac{1}{\text{Sample Space}}").move_to(label_half_1)
        self.play(Transform(label_half_1,probability_label_2))
        sample=Tex(r"Sample Space=Cardinality of the set containing all the choices you can pick from").shift(1*DOWN).scale(0.8)
        self.wait(2)
        self.play(Write(sample))
        self.wait(2)
        sample1= Tex(r"Sample Space=The number of numbers you can pick.").move_to(sample)
        self.play(Transform(sample,sample1))
        self.wait(1)

        sample2= Tex(r"Sample Space= $\infty$").move_to(sample)
        self.play(Transform(sample,sample2))
        self.wait(1)
        self.play(FadeOut(sample))
        probability_label_3=MathTex(r"P \left( \frac{1}{2}\right)= 0").move_to(label_half_1)
        self.play(Transform(label_half_1,probability_label_3))



class threeb1bidea(Scene):
    def construct(self):
    

        number_line = NumberLine(
            x_range=[0, 1, 0.2],
            length=10,
            include_numbers=True,
        ).to_edge(DOWN)
        self.play(Create(number_line))
        self.wait(1)

        mathtext=MathTex(r"P(x=0.700000)=???")
        self.play(Write(mathtext))
        self.wait()
        mathtext1=MathTex(r"P(x=\quad\quad\quad\quad      )=???").move_to(mathtext)
        self.play(mathtext1.animate.next_to(mathtext,DOWN))
        self.wait(1)

        mathtext2=MathTex(r"P(x=0.700001)=???").move_to(mathtext1)
        self.play(Transform(mathtext1,mathtext2))
        self.wait()
        self.play(FadeOut(mathtext))
        
        mathtext3=MathTex(r"P(x=0.700000)=???\\" 
        r"P(x=0.700001)=???\\"
        r"P(x=0.720067)=???\\" 
        r"P(x=0.760012)=???\\"
        r"P(x=0.730920)=???\\" 
        r"P(x=0.780321)=???\\")




      
        self.play(Transform(mathtext1,mathtext3))
        self.wait( )
        self.play(mathtext1.animate.shift(1*DOWN))
        self.play(number_line.animate.shift(4.85*UP))
        self.wait()

        mathtext4=MathTex(r"P(x=0.700000)>0\\" 
        r"P(x=0.700001)>0\\"
        r"P(x=0.720067)>0\\" 
        r"P(x=0.760012)>0\\"
        r"P(x=0.730920)>0\\" 
        r"P(x=0.780321)>0\\").move_to(mathtext1)

        self.play(Transform(mathtext1,mathtext4))
        self.wait()

        def height_func(x):
            return 2 * np.exp(-200 * (x - 0.7)**2)  # bell shape

        strips = VGroup()
        xs = np.arange(0.65, 0.75, 0.005)

        colors = [BLUE, RED]  # alternating colors

        for i, x in enumerate(xs):
            h = height_func(x)

            rect = Rectangle(
                width=0.005 * number_line.get_unit_size(),
                height=h,
                stroke_width=0.5,
                fill_color=colors[i % 2],  # alternate colors
                fill_opacity=1,
            )

            rect.move_to(
                number_line.n2p(x) + UP * h / 2
            )

            strips.add(rect)

        # Create vertical strips first
        self.play(Create(strips), run_time=2)
        self.wait()

        # Rotate strips 90 degrees to lie horizontally
        flat_strips = strips.copy()
        flat_strips.rotate(-PI/2, about_point=number_line.get_center())

        # Arrange them side by side to form a horizontal chain
        flat_strips.arrange(RIGHT, buff=0)
        flat_strips.to_edge(UP)  # move to top if desired


        mathtext_1=MathTex(r"P(\text{Any single Value})= \sum_{0 \leq x \leq 1}=\infty").shift(2*RIGHT)

        self.play(mathtext1.animate.to_edge(LEFT))
        self.wait()

        self.play(Write(mathtext_1))
        # Animate transform with alternating colors preserved
        self.play(Transform(strips, flat_strips), run_time=2)
        self.wait()

        mathtext5=MathTex(r"P(x=0.700000)=0\\" 
        r"P(x=0.700001)=0\\"
        r"P(x=0.720067)=0\\" 
        r"P(x=0.760012)=0\\"
        r"P(x=0.730920)=0\\" 
        r"P(x=0.780321)=0\\").move_to(mathtext1)

        self.play(Transform(mathtext1,mathtext5))
        mathtext_2=MathTex(r"P(\text{Any single Value})= \sum_{0 \leq x \leq 1}=0").move_to(mathtext_1)
        
        self.play(FadeOut(strips))
        self.play(Transform(mathtext_1,mathtext_2))

        self.wait()






        