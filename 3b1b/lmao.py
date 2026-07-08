from manim import *
import numpy as np
config.background_color = "#184c56"

Tex.set_default(color="#f4e49c", font_size=40)
MathTex.set_default(color="#f3e190", font_size=40)

class ChoicesTable(Scene):
    def construct(self):
       
        text1=MathTex(r"\frac{4}{3}")
        self.play(Write(text1))
        self.wait(1)