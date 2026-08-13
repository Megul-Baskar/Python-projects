from tkinter import *
a=Tk()
a.geometry('400x300')
a.resizable(False, False)
a.title('MY APPLICATION')
def check():
    Label(a,text=c.get()).pack()
c = StringVar(value=0)
s= Spinbox(a,from_=0,to=100,textvariable=c,wrap=True)
s.pack()
b1=Button(a,text="Click",command=check)
b1.pack()
a.mainloop()