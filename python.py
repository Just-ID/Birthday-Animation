import tkinter as tk
root=tk.Tk()

root.geometry('300x400')
root.title("Arithmetric Operations")

def add():
     num1 = int(value1.get())
     num2 = int(value2.get())
     result = num1 + num2
     displayResult = tk.Label(root, text= result).place(x=130, y = 120)

def mult():
    num1 = int(value1.get())
    num2 = int(value2.get())
    result = num1 * num2
    displayResult = tk.Label(root, text= result).place(x=130, y =120)
 
def sub():
    num1 = int(value1.get())
    num2 = int(value2.get())
    result = abs(num1 - num2)
    displayResult = tk.Label(root, text= result).place(x=130, y =120)

def div():
    num1 = int(value1.get())
    num2 = int(value2.get())
    if num2 == 0:
        displayResult = tk.Label(root, text="Cannot divide by zero").place(x=130, y=120)
        return
    
    result = num1 / num2
    displayResult = tk.Label(root, text= result).place(x=130, y =120)

value1 = tk.StringVar()
num1Entery = tk.Entry(root,textvariable=value1).place(x=90, y= 70)

value2 = tk.StringVar()
num2Entery = tk.Entry(root, textvariable=value2).place(x=90, y= 100)


resultLabel = tk.Label(root, text="Result: ").place(x = 90, y = 120)

tk.Button(root, text="Add", command= add).place(x= 40, y = 70)
tk.Button(root, text="mult", command= mult).place(x= 40,y = 120)
tk.Button(root, text="sub", command= sub).place(x= 40, y=160)
tk.Button(root, text="div", command= div).place(x= 40, y=200)

root.mainloop()


