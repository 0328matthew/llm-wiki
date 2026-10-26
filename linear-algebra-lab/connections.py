"""Render with: manim -ql connections.py Connections
A visual bridge: linear combination -> span -> dependence -> linear map.
"""
from manim import *

class Connections(Scene):
    def construct(self):
        self.camera.background_color = "#172E28"
        plane = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
            x_length=10, y_length=6, background_line_style={"stroke_color":"#547365", "stroke_opacity":0.35})
        title = Text("1. Linear combination: a*u + b*v", font_size=28).to_edge(UP)
        self.play(Create(plane), Write(title))
        origin = plane.c2p(0, 0)
        u = Arrow(origin, plane.c2p(2, 0), buff=0, color=BLUE)
        v = Arrow(origin, plane.c2p(0, 1), buff=0, color=ORANGE)
        self.play(GrowArrow(u), GrowArrow(v))
        shifted = Arrow(plane.c2p(2,0), plane.c2p(2,1), buff=0, color=ORANGE)
        total = Arrow(origin, plane.c2p(2,1), buff=0, color=GREEN)
        self.play(TransformFromCopy(v, shifted), GrowArrow(total))
        self.wait(1)
        self.play(Transform(title, Text("2. Independent directions span the plane", font_size=28).to_edge(UP)))
        dots = VGroup(*[Dot(plane.c2p(x,y),radius=0.045,color=GREEN) for x in range(-4,5) for y in range(-2,3)])
        self.play(LaggedStart(*[FadeIn(d) for d in dots],lag_ratio=0.015),run_time=2)
        self.wait(1)
        self.play(FadeOut(dots), FadeOut(shifted), FadeOut(total))
        self.play(Transform(title, Text("3. Dependent directions span one line", font_size=28).to_edge(UP)),
            Transform(u, Arrow(origin,plane.c2p(1,1),buff=0,color=BLUE)),
            Transform(v, Arrow(origin,plane.c2p(2,2),buff=0,color=ORANGE)))
        line = Line(plane.c2p(-3,-3),plane.c2p(3,3),color=GREEN,stroke_width=6).set_opacity(0.6)
        self.play(Create(line)); self.wait(2)
        self.play(FadeOut(u),FadeOut(v),FadeOut(line),
            Transform(title, Text("4. A linear map moves the entire grid",font_size=28).to_edge(UP)))
        e1=Arrow(origin,plane.c2p(1,0),buff=0,color=BLUE)
        e2=Arrow(origin,plane.c2p(0,1),buff=0,color=ORANGE)
        self.play(GrowArrow(e1),GrowArrow(e2))
        moving=VGroup(plane,e1,e2)
        self.play(ApplyMatrix([[1,1],[0,1]],moving),run_time=3)
        self.wait(1)
        self.play(Transform(title,Text("5. Rank 1: the plane collapses to a line",font_size=28).to_edge(UP)))
        self.play(ApplyMatrix([[1,0],[1,0]],moving),run_time=3)
        self.wait(2)
