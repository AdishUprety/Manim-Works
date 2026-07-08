from manim import *
import numpy as np
# ---- Palette ----
BG_COLOR      = "#184c56"   # warm paper white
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

class InputOutputNumberLines(Scene):
    def construct(self):
        text_1=Tex(r"WTF is complex integration?")
        self.play(Write(text_1))
        self.wait()