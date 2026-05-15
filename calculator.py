from tkinter import *
from tkinter import ttk


windows=Tk()
windows.title("Calculator")
label=ttk.Label(windows, text="Calculator", font=("Times New Roman", 20, "bold"))
label.place(x=50,y=0)
windows.minsize(500, 500)
entry=ttk.Entry(windows, width=30)
entry.place(x=20,y=30)

def button_click(number):
    current = entry.get()
    entry.delete(0,END)
    entry.insert(0, str(current) + str(number))

button=ttk.Button(windows,text="1", width=12, command=lambda: button_click(1))
button.place(x=10,y=60)
button=ttk.Button(windows,text="2", width=12, command=lambda: button_click(2))
button.place(x=80,y=60)
button=ttk.Button(windows,text="3", width=12, command=lambda: button_click(3))
button.place(x=150,y=60)
button=ttk.Button(windows,text="4", width=12, command=lambda: button_click(4))
button.place(x=10,y=120)
button=ttk.Button(windows,text="5", width=12, command=lambda: button_click(5))
button.place(x=80,y=120)
button=ttk.Button(windows,text="6", width=12, command=lambda: button_click(6))
button.place(x=150,y=120)
button=ttk.Button(windows,text="7", width=12, command=lambda: button_click(7))
button.place(x=10,y=180)
button=ttk.Button(windows,text="8", width=12, command=lambda: button_click(8))
button.place(x=80,y=180)
button=ttk.Button(windows,text="9", width=12, command=lambda: button_click(9))
button.place(x=150,y=180)

def float():
    num1=entry.get()
    global f_num
    global math
    math="float"
    f_num = float(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="00", width=12, command=lambda: button_click('00'))
button.place(x=10,y=240)
button=ttk.Button(windows,text="0", width=12, command=lambda: button_click(0))
button.place(x=80,y=240)
def percentage():
    num1=entry.get()
    global f_num
    global math
    math="percentage"
    f_num = int(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="%", width=12, command=percentage)
button.place(x=150,y=240)

def add():
    num1=entry.get()
    global f_num
    global math
    math="addition"
    f_num = int(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="+", width=12, command=add)
button.place(x=10,y=300)

def subtract():
    num1=entry.get()
    global f_num
    global math
    math="subtraction"
    f_num = int(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="-", width=12, command=subtract)
button.place(x=80,y=300)

def multiply():
    num1=entry.get()
    global f_num
    global math
    math="multiplication"
    f_num = int(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="*", width=12, command=multiply)
button.place(x=150,y=300)

def divide():
    num1=entry.get()
    global f_num
    global math
    math="division"
    f_num = int(num1)
    entry.delete(0, END)
button=ttk.Button(windows,text="/", width=12, command=divide)
button.place(x=10,y=360)

def button_equal():
    num2=entry.get()
    entry.delete(0, END)
    if math=="addition":
        entry.insert(0, f_num + int(num2))
    elif math=="subtraction":
        entry.insert(0, f_num - int(num2))
    elif math=="multiplication":
        entry.insert(0, f_num * int(num2))
    elif math=="division":
        entry.insert(0, f_num / int(num2))
    elif math=="percentage":
        entry.insert(0, f_num * int(num2) / 100)

button=ttk.Button(windows,text="=", width=12, command=button_equal)
button.place(x=80,y=360)

def button_clear():
    entry.delete(0,END)
button=ttk.Button(windows,text="Clear", width=12, command=button_clear)
button.place(x=150,y=360)

quit_button=ttk.Button(text="Quit",command=windows.destroy)
quit_button.place(x=80,y=420)

windows.mainloop()