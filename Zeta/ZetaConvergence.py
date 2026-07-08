from manim import *

class Zeta_frame_1(Scene):
    def construct(self):
        # Initialization of texts
        text_1 = Tex("For What Values of s ",font_size=25)
        text_2=Tex('does this series converge?', font_size=25)
        zeta_numbers = MathTex(r"1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \dots",font_size=30)
        zeta = MathTex(r"\zeta(s) =",font_size=30)
        zeta_series = MathTex(r"\sum_{n=1}^{\infty} \frac{1}{n^s}")
        domain_validation=MathTex(r"s \in \mathbb{R}")
        try_text=Tex("Try it Yourself!")



        text_1.shift(UP*1)
        text_2.next_to(text_1, DOWN)
        text_frame=VGroup(text_1, text_2)
        text_frame.shift(0.5*UP)
        self.play(Write(text_frame))

        self.wait(1.5)
        zeta_series.next_to(zeta, RIGHT)
        zeta_frame_1=VGroup(zeta,zeta_series)
        zeta_frame_1.shift(0.5*LEFT)
        zeta_frame_1.next_to(text_frame, DOWN)
        try_text.shift(3*DOWN)
        self.play(Write(zeta_frame_1))
        self.wait(2)

       



       
        


        
        