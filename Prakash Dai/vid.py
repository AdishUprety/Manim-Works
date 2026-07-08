from manim import *


BG = "#184c56"   
TEXT = "#f4e49c"
RADIUS_COLOR = GREEN
CIRCLE_COLOR = BLUE
ANGLE_COLOR = YELLOW
config.background_color = "#184c56"   
Tex.set_default(color="#f4e49c" )
MathTex.set_default(color="#f3e190" )


class twodimensionintro(Scene):
    def construct(self):

        maths_1=MathTex(r"x_1+x_2 \leq 1")
        text_1=Tex("When you pick two numbers between [0,1] at random, what is the probability that their sum is less than or equal to 1?").next_to(maths_1,DOWN).scale(0.8)
        self.play(Write(maths_1))
        self.wait()
        self.play(Write(text_1))
        self.wait() 


        self.play(maths_1.animate.to_edge(UP), FadeOut(text_1))
        self.wait()

        text_2=Tex("Lets understand our sample space first:").shift(2*UP).scale(0.8)
        self.play(Write(text_2))
        self.wait(2)


        text_3=Tex(r"Whats the minimum value that $x_1$ and $x_2$ can take?").next_to(text_2,DOWN).scale(0.8)
        self.play(Write(text_3))
        self.wait(1)

        maths_2=MathTex(r"(x_1,x_2) \in [0,1]")
        self.play(Write(maths_2))

        text_4=Tex("Hence, the lowest value the both variables can take individually is 0").next_to(maths_2,DOWN).scale(0.8)
        self.play(Write(text_4))
        self.wait(2)
        self.play(FadeOut(text_3),FadeOut(maths_2),FadeOut(text_4))
        
        text_3_=Tex(r"Whats the maximum value that $x_1$ and $x_2$ can take?").next_to(text_2,DOWN).scale(0.8)
        self.play(Write(text_3_))
        self.wait(1)

        maths_2=MathTex(r"(x_1,x_2) \in [0,1]")
        self.play(Write(maths_2))


        text_4=Tex("Hence, the maximum value the both variables can take individually is 1").next_to(maths_2,DOWN).scale(0.8)
        self.play(Write(text_4))
        self.wait(2)

        self.clear()

        self.play(Write(maths_1))
        text_5=Tex(r"Max$\{x_1\}=1$").shift(2*UP).scale(0.8)
        text_5_1=Tex(r"Max$\{x_2\}=1$").next_to(text_5,DOWN).scale(0.8)

        text_6=Tex(r"Min$\{x_1\}=0$").next_to(text_5_1,DOWN).scale(0.8)
        text_6_1=Tex(r"Min$\{x_2\}=0$").next_to(text_6,DOWN).scale(0.8)

        self.play(Write(text_5), Write(text_5_1))
        self.wait()
        self.play(Write(text_6), Write(text_6_1))
        self.wait()

        text_main=Tex("Do note that these values represent the values each variable can individually take within our sample space.").scale(0.8).shift(1*DOWN)
        self.play(Write(text_main))
        self.wait(1)       



class twodimensionintrograph(Scene):
    def construct(self): 

        axes = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={
        "include_ticks": False},
        )

        labels = axes.get_axis_labels(x_label="x_1", y_label="x_2")
        self.play(Create(axes))
        self.play(Create(labels))
        self.wait(1)

        dot_low=Dot(axes.c2p(0,0), color=YELLOW)

        dot_max_1=Dot(axes.c2p(0,1), color=RED)
        dot_max_2=Dot(axes.c2p(1,0), color=GREEN)
        text_1=Tex(r"Max $\{ x_2\}$").next_to(dot_max_1,LEFT).scale(0.8)
        text_2=Tex(r"Max$\{x_1\}$").next_to(dot_max_2,DOWN).scale(0.8)
        text_3=Tex(r"Min$\{x_1,x_2\}$").next_to(dot_low,LEFT).scale(0.8)
        self.play(Create(dot_low))
        self.play(Create(text_3))
        self.wait()
        self.play(Create(dot_max_2))
        self.play(Write(text_2))
        self.wait()
        self.play(Create(dot_max_1))
        self.play(Write(text_1))
        self.wait()

        region=Polygon(
            axes.c2p(0,1),
            axes.c2p(0,0),
            axes.c2p(1,0),
            axes.c2p(1,1),
            fill_color=WHITE,
            fill_opacity=0.35,
        )


        self.play(Create(region))
        self.wait()
        fade=VGroup(text_1,text_2,text_3)
        move=VGroup(axes,dot_low,dot_max_1,dot_max_2,region,labels)
        self.play(FadeOut(fade))
        self.play(move.animate.to_edge(LEFT))
        text_main = Tex(
        r"The shaded white square represents\\"
         r"all the possible values\\"
        r"that $x_1$ and $x_2$ can take in our sample space."
        ).scale(0.8).to_edge(RIGHT)


        text_main_1=Tex(r"But the inequality \\"
                        r"$x_1+x_2 \leq 1$\\"
                        r"doesn't allow us to use this space entirely\\").scale(0.8).move_to(text_main)
        
        self.play(Write(text_main))
        self.wait()

        self.play(Transform(text_main,text_main_1))
        self.wait(1)

        self.play(text_main.animate.to_edge(UP))


        text_main_2=Tex(r"To Visualize this\\"
                        r"I will pick two points as shown\\").scale(0.8).next_to(text_main,DOWN,buff=1)
        
        self.play(Write(text_main_2))
        self.wait(1)
        dot_1=Dot(axes.c2p(0.4,0.4),color=PURPLE).scale(0.7)
        label_dot_1=Tex("(0.4,0.5)").scale(0.4).next_to(dot_1,DOWN,buff=0)
        dot_2=Dot(axes.c2p(0.8,0.3),color=PURPLE_A).scale(0.7)
        label_dot_2=Tex("(0.8,0.3)").scale(0.4).next_to(dot_2,DOWN,buff=0)

        self.play(Create(dot_1),Create(label_dot_1))
        self.wait()
        self.play(Create(dot_2),Create(label_dot_2))
        self.wait(2)

        dot_purple=VGroup(dot_1,label_dot_1)
        dot_not=VGroup(dot_2,label_dot_2)

        self.play(dot_purple.animate.next_to(text_main_2,DOWN,buff=1).scale(2))
        self.play(dot_not.animate.next_to(dot_purple,DOWN).scale(2))
        
        self.wait(1)

        text_main_3=Tex(r"The first one preserves the inequality: \\"
                        r" $x_1+x_2=0.9 \leq 1$\\"
                        r"While the second one doesn't:\\"
                        r" $x_1+x_2=1.1>1$").scale(0.8)
        
        text_main_3.move_to(text_main_2)
        self.play(Transform(text_main_2,text_main_3))
        self.wait(2)

        text_main_main=Tex(r"So there's a region in this square\\"
                           r"where all the points within the region\\"
                           r"satisfy this inequality").scale(0.8).move_to(text_main_2)
        self.play(FadeOut(text_main_2),FadeOut(dot_purple),FadeOut(dot_not))

        self.play(Write(text_main_main))
        self.wait(2)

        a = ValueTracker(0.1)

        line = always_redraw(
            lambda: axes.plot(
                lambda x: a.get_value() - x,
                x_range=[0, a.get_value()],
                color=YELLOW
            )
        )

        region = always_redraw(
            lambda: Polygon(
                axes.c2p(0, 0),
                axes.c2p(min(a.get_value(), 1), 0),
                axes.c2p(0, min(a.get_value(), 1)),
                fill_color=YELLOW,
                fill_opacity=0.4,
                stroke_width=0
            )
        )

        self.add(region, line)


        self.play(a.animate.set_value(1), run_time=3, rate_func=smooth)
        self.wait(2)



class coherent(Scene):
    def construct(self): 

        axes = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={
        "include_ticks": False},
        )

        labels = axes.get_axis_labels(x_label="x_1", y_label="x_2")
        self.play(Create(axes))
        self.play(Create(labels))
        self.wait(1)

        dot_low=Dot(axes.c2p(0,0), color=YELLOW)

        dot_max_1=Dot(axes.c2p(0,1), color=RED)
        dot_max_2=Dot(axes.c2p(1,0), color=GREEN)


        region=Polygon(
            axes.c2p(0,1),
            axes.c2p(0,0),
            axes.c2p(1,0),
            axes.c2p(1,1),
            fill_color=WHITE,
            fill_opacity=0.35,
           
        )


        self.play(Create(dot_low),Create(dot_max_1),Create(dot_max_2), Create(region))
        self.wait()

        math_text=MathTex(r"x_1+x_2 \leq 1").scale(0.8).to_corner(UR)

        line_x=Line(axes.c2p(0,1), axes.c2p(1,0))

        arrow_1=Arrow(axes.c2p(0,1), axes.c2p(-0.3,0.8), buff=0)
        arrow_2=Arrow(axes.c2p(1,0), axes.c2p(0.7, -0.2), buff=0)


        self.play(Write(math_text))
        self.wait()
        

        self.play(Create(line_x))

        self.wait()


        self.play(Create(arrow_1))
        self.play(Create(arrow_2))

        self.wait()


        region1=Polygon(

            axes.c2p(1,0), 
            axes.c2p(0,0), 
            axes.c2p(0,1), 
            fill_color=YELLOW, 
            fill_opacity=0.8,
            color=YELLOW
        )

        self.play(Create(region1))
        self.wait(1)        

        self.play(FadeOut(arrow_1), FadeOut(arrow_2))

        fading=VGroup(axes, labels,dot_low,dot_max_1, dot_max_2,line_x) 
        self.play(FadeOut(fading))

        self.wait()
        main=VGroup(region,region1) 

        self.play(main.animate.move_to([0,0,0]).scale(1.5))

        self.wait()      

        points = VGroup()

        N = 300 
        L=1
        for _ in range(N):
            while True:
                x = L*np.random.rand()
                y = L*np.random.rand()
                if x + y <= L:
                    break

            dot = Dot(
                axes.c2p(x, y),
                radius=0.03,
                color=RED
            )
            points.add(dot)

        points.move_to([0.1,0.1,0]).scale(1.5)
        self.play(LaggedStart(*[Create(p) for p in points], lag_ratio=0.02))
        self.wait()


        lmao=VGroup(region,region1,points)
        self.play(lmao.animate.to_edge(UP))
        self.wait()

        left_text=Tex("Now imagine we generate 300 random points").scale(0.8).next_to(region,DOWN)
        maths_1=Tex(r"Emperical Probability ($P$) that point lies in the traingle is:").scale(0.8).next_to(left_text,DOWN)
        self.play(Write(left_text))
        self.wait(1)
        self.play(Write(maths_1))
        self.wait(1)

        fraction = MathTex(
        r"P=\frac{N(\bullet \text{ inside Triangle})}{N(\bullet \text{ inside Square})}"
        ).scale(0.8).next_to(maths_1,DOWN)

        self.play(Write(fraction))

        self.wait(1)

        text_1=Tex(r"But do note that:").scale(0.8).next_to(fraction,DOWN)
        self.play(Write(text_1))
        self.wait(2)


        text_2=Tex(r"The more the Area, the more number of points it can accumulate").scale(0.8).move_to(text_1)

        self.play(Transform(text_1,text_2))
        self.wait(2)
        fraction1 = MathTex(
    r"N(\bullet \text{ inside Triangle}) \propto \text{Area}(\Delta)"
        ).scale(0.8).next_to(text_1,DOWN)
        self.play(Write(fraction1))
        self.wait(1)

        fraction2 = MathTex(
    r"N(\bullet \text{ inside Square}) \propto \text{Area}(\square)"
        ).scale(0.8).next_to(fraction1,DOWN)
        self.play(Write(fraction2))
        self.wait(1)


        fraction_main = MathTex(
        r"P=\frac{N(\bullet \text{ inside Triangle})}{N(\bullet \text{ inside Square})}=\frac{\text{Area}(\Delta)}{\text{Area}(\square)}"
        ).scale(0.8).move_to(fraction)

        lmao2=VGroup(text_1,fraction1,fraction2)
        self.play(FadeOut(lmao2))
        self.wait()

        self.play(Transform(fraction,fraction_main))
        self.wait(1)

        fraction_sub=MathTex(r"P=\frac{N(\bullet \text{ inside Triangle})}{N(\bullet \text{ inside Square})}=\frac{\text{Area}(\Delta)}{\text{Area}(\square)}=\frac{\frac{1}{2}}{1}"
        ).scale(0.8).move_to(fraction)

        self.play(Transform(fraction,fraction_sub))
        self.wait(1)

        self.clear()
        text_1_=Tex(r"Hence, The probability of the sum of two random numbers \\",
                    r"between 0 and 1 summing upto less than 1 is $\frac{1}{2}$").scale(0.8)
        
        self.play(Write(text_1_))




        

    







        











class twodimension(Scene):
    def construct(self):
        maths_1=MathTex(r"x+y=a")
        self.play(Write(maths_1))
        self.wait(1)
        maths_2=MathTex(r"\frac{x}{a}+\frac{y}{a}=1")
        self.play(Transform(maths_1,maths_2))
        self.wait(1)

        self.play(maths_1.animate.to_corner(UR))
        self.wait(1)
        axes = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={
        "include_ticks": False},
        )

        labels = axes.get_axis_labels(x_label="x", y_label="y")


        line = axes.plot(
            lambda x: 2 - x,
            x_range=[-0.2, 2.2],
            color=YELLOW
        )

        dot_A = Dot(axes.c2p(0, 2))
        dot_B = Dot(axes.c2p(2, 0))

        label_a = MathTex(r"(0,a)").next_to(dot_A, LEFT)
        label_b = MathTex(r"(a,0)").next_to(dot_B, DOWN)

        labels=VGroup(dot_A,dot_B, label_a, label_b)

       
    
        self.play(Create(axes))
        self.play(Create(line))
        self.wait(1)

        self.play(Create(labels))
        self.wait()


        maths_3=MathTex(r"x+y=a").move_to(maths_1)
        self.play(Transform(maths_1,maths_3))
        self.wait()
        arrow1=Arrow(
            axes.c2p(0,2),
            axes.c2p(0.5,2.5),
            buff=0,
        )

        arrow2=Arrow(
            axes.c2p(2,0),
            axes.c2p(2.5,0.5),
            buff=0,
        )
        self.play(Create(arrow1), Create(arrow2))
        self.wait(1)

        region1 = Polygon(
        axes.c2p(0, 2),
        axes.c2p(0, 3),
        axes.c2p(3,0),
        axes.c2p(2, 0),
        
        fill_color=BLUE,
        fill_opacity=0.35,
        stroke_width=0
    )
            
        self.play(Create(region1))


        text_1=MathTex(r"x+y \geq a")
        text_1.move_to(maths_1)
        self.play(Transform(maths_1,text_1))
        self.wait()


        region1_ = Polygon(
        axes.c2p(0,2),
        axes.c2p(0, 0),
        axes.c2p(2, 0),
        
        fill_color=BLUE,
        fill_opacity=0.35,
        stroke_width=0
    )
        
        arrow1_=Arrow(
            axes.c2p(0,2),
            axes.c2p(-0.5,1.5),
            buff=0,
        )

        arrow2_=Arrow(
            axes.c2p(2,0),
            axes.c2p(1.5,-0.5),
            buff=0,
        )
        

        self.play(Transform(arrow1,arrow1_), Transform(arrow2,arrow2_))
        self.wait()
        self.play(Transform(region1,region1_))
        text_2=MathTex(r"x+y \leq a").move_to(maths_1)
        self.play(Transform(maths_1,text_2))
        self.wait()
