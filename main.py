from turtle import *
from colorsys import *
import recorder

bgcolor("black")
speed(0)
pensize(3)
tracer(4)
recorder.start("twisting_petal_wheel", every=2, zoom=1.8, center=(-12, 2))

penup()
setposition(50, -50)
pendown()

hue = 0

for i in range(120):
    for j in range(4):
        color(hsv_to_rgb(hue, 1, 1))
        hue += 0.003
        circle(40 + j * 5, 90)
        forward(250)
        left(90)
    rt(10)

hideturtle()
recorder.stop()
done()
