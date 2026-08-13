from tkinter import *
a=Tk()
C = Canvas(a, bg="green", height=350, width=300)
coord = 30, 30, 240, 300
arc = C.create_arc(coord, start=0, extent=150, fill="yellow")
C.pack()
a.mainloop()