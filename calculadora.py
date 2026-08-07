import tkinter as tk
from tkinter import messagebox

#=============================
# Creating the window object
#=============================
w = tk.Tk()
w.title(" CALCULADORA")
w.geometry("350x220")
w.resizable(False, False)

#=============================
# Window title object
#=============================
lbl_title = tk.Label(
    w,
    text=" CALCULADORA"
)
lbl_title.grid(row=0, column=1, padx=10, pady=10, sticky="w")

#======================================
# Functions
#======================================
def suma():
    n1 = float(txt_num1.get())
    n2 = float(txt_num2.get())
    result = n1 + n2
    messagebox.showinfo("Result", "suma: " + str(result))

def resta():
    n1 = float(txt_num1.get())
    n2 = float(txt_num2.get())
    result = n1 - n2
    messagebox.showinfo("Result", "resta: " + str(result))

def multiplicacion():
    n1 = float(txt_num1.get())
    n2 = float(txt_num2.get())
    result = n1 * n2
    messagebox.showinfo("Result", "multiplicacion: " + str(result))

def division():
    n1 = float(txt_num1.get())
    n2 = float(txt_num2.get())

    if n2 == 0:
        messagebox.showerror("Error", "NO HAY RESULTADO buu")
    else:
        result = n1 / n2
        messagebox.showinfo("Result", "division: " + str(result))

#=======================================
# Number 1
#=======================================
lbl_num1 = tk.Label(
    w,
    text="Numero 1:"
)
lbl_num1.grid(row=1, column=0, padx=10, pady=5, sticky="w")

txt_num1 = tk.Entry(w, width=15)
txt_num1.grid(row=1, column=1, padx=10, pady=5)

#=======================================
# Number 2
#=======================================
lbl_num2 = tk.Label(
    w,
    text="Numero 2:"
)
lbl_num2.grid(row=2, column=0, padx=10, pady=5, sticky="w")

txt_num2 = tk.Entry(w, width=15)
txt_num2.grid(row=2, column=1, padx=10, pady=5)

#==================================
# boton de suma
#==================================
btn_add = tk.Button(
    w,
    text="SUMA",
    width=7,
    command=suma
)
btn_add.grid(row=3, column=0, padx=10, pady=5)


#------------------------------
#boton de resta
#------------------------------

btn_subtract = tk.Button(
    w,
    text="RESTA",
    width=7,
    command=resta
)
btn_subtract.grid(row=3, column=1, padx=10, pady=5)


#------------------------------
#boton de multiplicacion
#------------------------------

btn_multiply = tk.Button(
    w,
    text="MULTIPLICACION",
    width=14,
    command=multiplicacion
)
btn_multiply.grid(row=4, column=0, padx=10, pady=5)

#------------------------------
#boton de division
#------------------------------


btn_divide = tk.Button(
    w,
    text="DIVISION",
    width=10,
    command=division
)
btn_divide.grid(row=4, column=1, padx=10, pady=5)






btn_close = tk.Button(
    w,
    text="Close",
    width=10,
    command=w.destroy
)
btn_close.grid(row=5, column=0, columnspan=2, pady=10)

w.mainloop()