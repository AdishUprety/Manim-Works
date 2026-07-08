from asyncio.base_subprocess import WriteSubprocessPipeProto
from tkinter import LEFT, RIGHT
from turtle import down
from manim import *

class Zeta_frame_1(Scene):
    def construct(self):
        # Initialization of texts
        text_1 = Tex("For What REAL Values of s ",font_size=25)
        text_2=Tex('does this series converge?', font_size=25)
        zeta_numbers = MathTex(r"1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} +\dots",font_size=20)|
        zeta = MathTex(r"\zeta(s) =",font_size=25)
        zeta_series = MathTex(r"\sum_{n=1}^{\infty} \frac{1}{n^s}", font_size=25)
        domain_validation=MathTex(r"s \in \mathbb{R}")
        series_text_1=Tex("Replacing Every Non powers of 2 ", font_size=21)
        series_text_2=Tex("with the nearest rounded down power of 2", font_size=21)
        series_text_3=Tex("Lets consider when", font_size=20)
        series_text_maths_3=MathTex(r"s \leq 0", font_size=20)
        series_text_maths_4=MathTex(r"s=-n \: (n \in \mathbb{R^+})",font_size=20)


        
        
        
        series_text_3.shift(0*LEFT+0*RIGHT)
        display_text=VGroup(series_text_3, series_text_maths_3)
        
        

        text_1.shift(UP*1)
        text_2.next_to(text_1, DOWN)
        text_frame=VGroup(text_1, text_2)
        text_frame.shift(0.5*UP)
        self.play(Write(text_frame))

        zeta_series.next_to(zeta, RIGHT)
        zeta_frame_1=VGroup(zeta,zeta_series)
        zeta_frame_1.shift(1*LEFT)
        zeta_frame_1.next_to(text_frame, DOWN)
        self.play(Write(zeta_frame_1))
        self.wait(1.5)

        text_frame=VGroup(text_frame,zeta)
        self.play(FadeOut(text_frame))
        # self.play(zeta_frame_1.animate.move_to(1 *LEFT))
        
        self.play(zeta_series.animate.move_to(0*LEFT+0*RIGHT))
        self.wait(2)

        zeta_numbers.move_to(0*LEFT+0*RIGHT)

        self.play(Transform(zeta_series,zeta_numbers))
        self.wait(1)


        display_text.shift(1.5*UP)
        series_text_maths_4.next_to(display_text,DOWN)
        series_text_maths_3.shift(0.5*LEFT)
        series_text_maths_3.next_to(series_text_3,RIGHT)
        series_text_maths_3.shift(0.2*LEFT)
        self.play(Write(display_text))
        self.play(Write(series_text_maths_4))
        self.wait(1.5)

        
        zeta_numbers_1 = MathTex(r"1 + \frac{1}{2^{-n}} + \frac{1}{3^{-n}} + \frac{1}{4^{-n}} +\dots", font_size=20)
        zeta_numbers_1.move_to(zeta_numbers.get_center()) 
        self.wait(1)
        self.play(Transform(zeta_series, zeta_numbers_1))
        self.wait(1)

        zeta_numbers_2=MathTex(r"1+2^n+3^n+4^n+\dots", font_size=20)
        self.play(Transform(zeta_series, zeta_numbers_2))


        zeta_text_2=MathTex(r"\text{This series Grows without Bound for  } n>0", font_size=20)

        zeta_conclusion_2=MathTex(r"\zeta(s)\text{diverges for } s \leq 0", font_size=20)

        zeta_text_2.shift(1*DOWN)
        zeta_conclusion_2.shift(1.5*DOWN)
        self.wait(1)
        self.play(Write(zeta_text_2))
        self.play(Write(zeta_conclusion_2))

        self.wait(1)

        self.clear()
        self.play(zeta_conclusion_2.animate.move_to(3.5*UP+1*RIGHT))
        self.wait(2)
        
  
class Zeta_frame_2(Scene):
    def construct(self):    
        zeta_conclusion_2=MathTex(r"\zeta(s)\text{diverges for } s \leq 0", font_size=20)
        self.play(zeta_conclusion_2.animate.move_to(3.5*UP+1*RIGHT))


        series_text_3=Tex("Lets consider when", font_size=20)
        series_text_maths_3=MathTex(r"0 <s \leq 1", font_size=20)
        series_text_3.shift(0*LEFT+0*RIGHT)
        series_text_3.shift(1.5*UP)
        series_text_maths_3.shift(1*UP)
        self.play(Write(series_text_3))
        self.play(Write(series_text_maths_3))
        self.wait(2)
        series_text_maths_3_dupl=MathTex(r"0 <s \leq 1", font_size=20)

       
        series_text_maths_4=MathTex(r"s \leq 1", font_size=20)
        self.play(Write(series_text_maths_3_dupl))
        series_text_maths_4.move_to(series_text_maths_3_dupl.get_center())
        self.play(Transform(series_text_maths_3_dupl, series_text_maths_4))
        self.wait(1)

        series_text_maths_5=MathTex(r"n^s \leq n", font_size=20)
        series_text_maths_5.move_to(series_text_maths_4.get_center())
        self.play(Transform(series_text_maths_3_dupl, series_text_maths_5))
        self.wait(1)
        
        series_text_maths_6=MathTex(r"\frac{1}{n^s} \geq \frac{1}{n}", font_size=20)
        self.play(Transform(series_text_maths_3_dupl,series_text_maths_6))
        self.wait(1)


        series_text_maths_7=MathTex(r"\sum_{n=1}^{\infty}\frac{1}{n^s} \geq \sum_{n=1}^{\infty}\frac{1}{n}", font_size=20)
        self.play(Transform(series_text_maths_3_dupl, series_text_maths_7))
        self.wait(1)

        harmonic_text=Tex("The RHS is the famous Harmonic series", font_size=20)
        harmonic_text_1=MathTex(r"1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}+\dots", font_size=20)
        harmonic_text_2=Tex(" which is known to be divergent", font_size=20)


         
        harmonic_text.shift(1*DOWN)
        harmonic_text_1.shift(1.5*DOWN)
        harmonic_text_2.shift(2*DOWN)

        self.play(Write(harmonic_text))
        self.play(Write(harmonic_text_1))
        self.play(Write(harmonic_text_2))
        self.wait(2)

        series_text_maths_8=MathTex(r"\sum_{n=1}^{\infty}\frac{1}{n^s} \geq \infty", font_size=20)

        self.play(  
            FadeOut(harmonic_text), FadeOut(harmonic_text_1), FadeOut(harmonic_text_2), Transform(series_text_maths_3_dupl, series_text_maths_8)
        )
        self.wait(2)

        series_text=Tex(r"Hence By Comparision Test of Series", font_size=20)
        series_conclusion=MathTex(r"\zeta(s) \text{ diverges for } s \leq 1 ", font_size=20)

        series_text.shift(1*DOWN)
        series_conclusion.shift(1.5*DOWN)
        self.play(Write(series_text))
        self.play(Write(series_conclusion))
        self.wait(2)

        self.play(FadeOut(series_text_3), FadeOut(series_text_maths_3), FadeOut(series_text_maths_3_dupl)
        ,FadeOut(series_text),series_conclusion.animate.move_to(3*UP+1*RIGHT))
        self.wait(2)



class Zeta_frame_3(Scene):
    def construct(self): 
        

        text_1 = Tex("For What REAL Values of s ",font_size=25)
        text_2=Tex('does this series converge?', font_size=25)
        zeta_numbers = MathTex(r"1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \frac{1}{5^s}+ \frac{1}{6^s}+ \frac{1}{7^s}++ \frac{1}{8^s}+\dots",font_size=18)
        zeta = MathTex(r"\zeta(s) =",font_size=25)
        zeta_series = MathTex(r"\sum_{n=1}^{\infty} \frac{1}{n^s}", font_size=25)
        domain_validation=MathTex(r"s \in \mathbb{R}")
        series_text_1=Tex("Replacing Every Non powers of 2 ", font_size=21)
        series_text_2=Tex("with the nearest rounded down power of 2", font_size=21)
        series_text_3=Tex("Lets consider when", font_size=20)
        series_text_maths_3=MathTex(r"s \leq 0", font_size=20)
        series_text_maths_4=MathTex(r"s=-n \: (n \in \mathbb{R^+})",font_size=20)
        zeta_conclusion_2=MathTex(r"\zeta(s)\text{diverges for } s \leq 0", font_size=20)
        self.play(zeta_conclusion_2.animate.move_to(3.5*UP+1*RIGHT))
        series_conclusion=MathTex(r"\zeta(s) \text{ diverges for } s \leq 1 ", font_size=20)

        self.play(series_conclusion.animate.move_to(3*UP+1*RIGHT))
        self.wait(2)


        series_text_3=Tex("Lets consider when", font_size=20)
        series_text_maths_3=MathTex(r"s > 1", font_size=20)
        series_text_3.shift(0*LEFT+0*RIGHT)
        series_text_3.shift(1.5*UP)
        series_text_maths_3.shift(1*UP)
        self.play(Write(series_text_3))
        self.play(Write(series_text_maths_3))
        self.wait(2)
        # zeta_numbers.shift(LEFT)
        self.play(Write(zeta_numbers))
        self.wait(1)
        series_text_maths_3_dupl=MathTex(r"s > 1", font_size=20)
        series_text=MathTex(r"2^s<3^s", font_size=20)

        series_text_o_1=MathTex(r"\frac{1}{2^s}>\frac{1}{3^s}", font_size=20)
        series_text_maths_3_dupl.shift(1*DOWN)
        self.play(Write(series_text_maths_3_dupl))
        series_text.shift(1*DOWN)
        self.play(Transform(series_text_maths_3_dupl, series_text))
        self.wait(1)
        series_text_o_1.shift(1*DOWN)
        self.play(Transform(series_text_maths_3_dupl, series_text_o_1))
        series_text_o_2=MathTex(r"\frac{1}{4^s}>\frac{1}{5^s}, \frac{1}{6^s}, \frac{1}{7^s}", font_size=20)
        series_text_o_2.shift(2*DOWN)
        self.wait(1)
        self.play(Write(series_text_o_2))
        self.wait(2)

        series_transform=MathTex(r"<1+\frac{1}{2^s}+\frac{1}{2^s}+\frac{1}{4^s}+\frac{1}{4^s}+\frac{1}{4^s}+\frac{1}{4^s}+\frac{1}{8^s}", font_size=20)
        
        self.play(
            FadeOut(series_text_maths_3_dupl), FadeOut(series_text_o_2)
        )


        self.wait(2)
        series_text_1.shift(1*DOWN)
        series_text_2.shift(1.5*DOWN)
        self.play(Write(series_text_1))
        self.play(Write(series_text_2))

        self.play(Transform(zeta_numbers, series_transform))
        self.wait(2)

        series_transform_1=MathTex(r"<1+\frac{2}{2^s}+\frac{4}{4^s}+\frac{8}{8^s}+\frac{16}{16^s}+\dots", font_size=20)
        self.play(Transform(zeta_numbers, series_transform_1))

        self.wait(2)


        series_transform_2=MathTex(r"<1+\frac{1}{2^{1-s}}+\frac{1}{4^{1-s}}+\frac{1}{8^{1-s}}+\frac{1}{16^{1-s}}+\dots", font_size=20)
        self.play(Transform(zeta_numbers, series_transform_2))
        self.wait(2)

        text_series_1=Tex("The RHS is a Geometric Progression", font_size=20)
        text_series_2=MathTex(r"\text{With the Common Ratio } \frac{1}{2^{1-s}}", font_size=20)

        text_series_1.shift(1*DOWN)
        text_series_2.shift(1.5*DOWN)
        self.play(
            FadeOut(series_text_1), FadeOut(series_text_2)
        )

        self.play(Write(text_series_1))
        self.play(Write(text_series_2))
        self.wait(2)

        text_series_3=Tex("For Convergence : ", font_size=20)
        text_series_4=MathTex(r"\frac{1}{2^{1-s}}<1", font_size=20)
        text_series_3.shift(2*DOWN)
        text_series_4.shift(2.5*DOWN)

        self.play(Write(text_series_3))
        self.play(Write(text_series_4))

        text_transform_1=MathTex(r"2^{s-1}>2^0", font_size=20)
        text_transform_1.shift(2.5*DOWN)
        self.wait(1)
        self.play(Transform(text_series_4,text_transform_1))

        self.wait(2)
        text_transform_2=MathTex(r"s>1", font_size=20)
        text_transform_2.shift(2.5*DOWN)
        self.play(Transform(text_series_4, text_transform_2))
        self.wait(2)

        self.play(
            FadeOut(text_series_1), FadeOut(text_series_2), text_series_3.animate.move_to(1*DOWN),text_series_4.animate.move_to(1.5*DOWN)
        )

        self.wait(2)
        

        text_transform_3=MathTex(r"\zeta(s)<1+\frac{1}{2^{1-s}}+\frac{1}{4^{1-s}}+\frac{1}{8^{1-s}}+\frac{1}{16^{1-s}}+\dots", font_size=20)
        self.play(Transform(zeta_numbers, text_transform_3))
        self.wait(2)

        text_transform_4=MathTex(r"\zeta(s)<\sum_{n=0}^{\infty} 2^{n({s-1})}", font_size=20)
        self.play(Transform(zeta_numbers,text_transform_4))
        self.wait(2)


        text_final=MathTex(r"\text{The RHS converges for } s>1", font_size=20)
        text_final_1=Tex("Thus By Comparision Test for Series", font_size=20)
        text_final_2=MathTex(r"\zeta(s) \text{converges for } s>1", font_size=20)

        text_final.shift(1*DOWN)
        text_final_1.shift(1.5*DOWN)
        text_final_2.shift(2*DOWN)
        self.play(FadeOut(text_series_3), FadeOut(text_series_4))

        self.play(Write(text_final))
        self.play(Write(text_final_1))
        self.play(Write(text_final_2))
        self.wait(2)

        self.play(
            FadeOut(series_text_3), FadeOut(series_text_maths_3), FadeOut(zeta_numbers), FadeOut(text_final), FadeOut(text_final_1), text_final_2.animate.move_to(2.5*UP+1*RIGHT)
        )

        self.wait(2)

        lmao=VGroup(text_final_2,zeta_conclusion_2, series_conclusion)
        self.play(lmao.animate.move_to(2.5*UP+0*RIGHT+0*LEFT))
        self.wait(2)

        final_conclusion_1=Tex("All of this shows that", font_size=20)
        final_conclusion_2=MathTex(r"\zeta(s) \text{ converges for } s>1", font_size=20)
        final_conclusion_3=MathTex(r"s \in \mathbb{R}", font_size=20)

        self.play(Write(final_conclusion_1))
        final_conclusion_2.shift(0.5*DOWN)
        self.play(Write(final_conclusion_2))
        final_conclusion_3.shift(1*DOWN)
        self.play(Write(final_conclusion_3))
        self.wait(2)

        box=SurroundingRectangle(final_conclusion_2)
        self.add(box)
        self.wait(2)