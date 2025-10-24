import tkinter as tk
root=  tk.Tk
root.geometry ("300x500")
root.title ("Numbers ranging from 1 to 11")

def numRange():
    for x in range(1, 11):
        #print(x)
        resultLabel= tk.Label(root, text=str(x)).place(x = 70, y = 120 + x * 30 )

    displayNumRange = tk.Button(root, text="DisplayNum", command=numRange).place(x= 70, y=100)

root.mainloop()
