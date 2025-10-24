import tkinter as tk
idara=tk.Tk()

idara.geometry("300x400")
idara.title("Arithmetic Operations")




def add():
    global displayResult
    num1 = int(value1.get())
    num2 = int(value2.get())
    result = num1 + num2
    displayResult = tk.Label(idara, text= result).place(x=130, y =120)
   

def mult():
    global displayResult
    num1 = int(value1.get())
    num2 = int(value2.get())
    result = num1 * num2
    displayResult = tk.Label(idara, text= result).place(x=130, y =120)

value1 = tk.StringVar()
num1Entery = tk.Entry(idara,textvariable=value1).place(x=90, y= 70)

value2 = tk.StringVar()
num2Entery = tk.Entry(idara, textvariable=value2).place(x=90, y= 100)

resultLabel = tk.Label(idara, text="Result: ").place(x = 90, y = 120)

addBtn = tk.Button(idara, text="Add", command= add).place(x= 40, y = 70)
multBtn = tk.Button(idara , text="mult", command= mult).place(x= 40,y = 120)

idara.mainloop()