from tkinter import *
a= Tk()
c = Canvas(a,bg="red")
c.pack()
def circle(x, y, radius, v):
    x0 = x - radius
    y0 = y - radius
    x1 = x + radius
    y1 = y + radius
    return v.create_oval(x0, y0, x1, y1,fill="black")
circle(100, 100, 20, c)
circle(180, 100, 20, c)
circle(100, 100, 10, c)
circle(180, 100, 10, c)
circle(140, 140, 10, c)
a.mainloop()