from tkinter import *
from tkinter import messagebox
import tkinter.font as f
def new():
    messagebox.showinfo("WELCOME","NEW PAGE")
def open1():
    messagebox.showinfo("WELCOME","OPENING MENU")
def save():
    messagebox.showinfo("WELCOME","FILE SAVE")
def saveas():
    messagebox.showinfo("WELCOME","FILE SAVE AS OPTIONS")
def close():
    messagebox.showinfo("WELCOME","CLOSING THE MENU")
def undo():
    messagebox.showinfo("WELCOME","UNDO OPERATION")
def cut():
    messagebox.showinfo("WELCOME","CUT OPERATION")
def copy():
    messagebox.showinfo("WELCOME","COPY OPERATION")
def paste():
    messagebox.showinfo("WELCOME","PASTE OPERATION")
def delete():
    messagebox.showinfo("WELCOME","DELETE ALL DATA")
def selectall():
    messagebox.showinfo("WELCOME","SELECT ALL")
def edit():
    messagebox.showinfo("WELCOME","EDTITING OPTION")
def index():
    messagebox.showinfo("WELCOME","INDEX FILE")
def about():
    messagebox.showinfo("WELCOME","SYSTECH GROUP")
a = Tk()
d = f.Font(family='Times New Roman', size=24, weight='bold')
e = f.Font(family='Times New Roman', size=18, weight='bold')
l1=Label(a,text="WELCOME TO SYSTECH",fg="red")
l1.pack()
l1['font']=d
l2=Label(a,text="MENU OPERATION",fg="black")
l2.pack()
l2['font']=e
menubar = Menu(a)
filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="NEW", command=new)
filemenu.add_command(label="OPEN", command=open1)
filemenu.add_command(label="SAVE", command=save)
filemenu.add_command(label="SAVE AS...", command=saveas)
filemenu.add_command(label="CLOSE", command=close)
filemenu.add_separator()
filemenu.add_command(label="EXIT", command=a.destroy)
filemenu.add_cascade(label="FILE", menu=filemenu)
editmenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="UNDO", command=undo)
editmenu.add_separator()
filemenu.add_command(label="CUT", command=cut)
filemenu.add_command(label="COPY", command=copy)
filemenu.add_command(label="PASTE", command=paste)
filemenu.add_command(label="DELETE", command=delete)
filemenu.add_command(label="SELECT ALL", command=selectall)
menubar.add_cascade(label="EDIT", menu=editmenu)
helpmenu = Menu(menubar, tearoff=0)
helpmenu.add_command(label="HELP INDEX", command=index)
helpmenu.add_command(label="ABOUT...", command=about)
helpmenu.add_cascade(label="HELP", menu=helpmenu)
a.config(menu=menubar)
a.mainloop()