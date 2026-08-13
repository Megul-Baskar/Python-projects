from turtle import *
colors=["red","blue","dark red","dark blue"]
bgcolor("black")
t=Pen()
for x in range(3600):
    t.pencolor(colors[x%4])
    t.width(x//90+1)
    t.forward(x)
    t.left(59)