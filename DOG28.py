from tkinter import *
from tkinter.ttk import *
x = Tk()
pb = Progressbar(x,orient='horizontal',mode='indeterminate',length=280)
pb.grid(column=5, row=0)
start = Button(x,text='Start',command=pb.start)
start.grid(column=0, row=1)
stop = Button(x,text='Stop',command=pb.stop)
stop.grid(column=1, row=1)
a.mainloop()