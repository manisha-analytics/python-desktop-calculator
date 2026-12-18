import tkinter as tk
def calculate():
    x = eval(entry1.get())
    y = entry_op.get()
    z = eval(entry2.get())

    if y == '+':
        result_Lable.config(text=f"sum{x+z}")
    elif y == '-':
        result_Lable.config(text=f"saparation{x-z}")
    elif y == '*':
        result_Lable.config(text=f"mult{x*z}")
    elif y == '/':
        result_Lable.config(text=f"dev{x / z}")
    elif y == '%':
        result_Lable.config(text=f"persentage{x % z}")
    elif y == '//':
        result_Lable.config(text=f"reminder{x // z}")
    else:
        print("operater not mach ") 

def clear():
    entry1.delete(0, tk.END)
    entry_op.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_Lable.config(text="results here")


window=tk.Tk()
window.title("calculater ")
window.geometry("300x250")
tk.Label(window, text="enter value : ").pack()
entry1=tk.Entry(window)
entry1.pack()

tk.Label(window,text="enter operater :").pack()
entry_op=tk.Entry(window)
entry_op.pack()

tk.Label(window,text="enter value : ").pack()
entry2=tk.Entry(window)
entry2.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)
tk.Button(window, text="Clear", command=clear).pack(pady=10)


result_Lable= tk.Label(window,text="results here", font=("Arial",12,"bold"))
result_Lable.pack()

window.mainloop()
