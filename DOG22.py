from tkinter import *
from tkinter.ttk import *
from tkinter.filedialog import askopenfile,asksaveasfile
a = Tk()
a.geometry('200x100')
def open1():
    files = [('All Files', '*.*'),
            ('Python Files', '*.py'),
            ('text Document', '*.txt')]
    file = askopenfile(mode ='r', filetypes =files, defaultextnsion = files)
    if file is not None:
        content = file.read()
        print(content)
def save():
    files = [('All Files', '*.*'),
            ('Python Files', '*.py'),
            ('text Document', '*.txt')]
    file = asksaveasfile(filetypes = files, defaultextension = files)
l1=Label(a,text="CLICK HERE FOR OPEN")
l1.pack(side=TOP, pady =10)
b1 = Button(a, text = "Open", command = open1)
b1.pack(side = TOP, pady = 10)
l2=Label(a,text="CLICK HERE FOR SAVE")
l2.pack(side=TOP, pady=10)
b2 = Button(a, text = 'SAVE', command = save)
b2.pack(side = TOP, pady = 20)
a.mainloop()