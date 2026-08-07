import tkinter as tk
from tkinter import messagebox


def convertir_libras():
    try:
        num = float(txt_num1.get())
        resultado = num * 2.20462
        txt_res1.delete(0, tk.END)
        txt_res1.insert(0, round(resultado, 2))
    except:
        messagebox.showerror("Error", "Ingrese un número")


def convertir_metros():
    try:
        num = float(txt_num2.get())
        resultado = num * 1.09361
        txt_res2.delete(0, tk.END)
        txt_res2.insert(0, round(resultado, 2))
    except:
        messagebox.showerror("Error", "Ingrese un número")


def convertir_yarda():
    try:
        num = float(txt_num3.get())
        resultado = num * 0.9144
        txt_res3.delete(0, tk.END)
        txt_res3.insert(0, round(resultado, 2))
    except:
        messagebox.showerror("Error", "Ingrese un número")


w = tk.Tk()
w.title("CONVERSOR DE MEDIDAS")
w.geometry("350x250")


titulo = tk.Label(w, text="CONVERSOR DE MEDIDAS")
titulo.grid(row=0, column=2, pady=10)


lbl_num1 = tk.Label(w, text="KILOS")
lbl_num1.grid(row=1, column=0)

txt_num1 = tk.Entry(w, width=10)
txt_num1.grid(row=1, column=1)

btn1 = tk.Button(
    w, 
    text="Libras",
 command=convertir_libras
 )
btn1.grid(row=1, column=2)

txt_res1 = tk.Entry(w, width=10)
txt_res1.grid(row=1, column=3)


lbl_num2 = tk.Label(w,
     text="METROS"
     )
lbl_num2.grid(row=2, column=0)

txt_num2 = tk.Entry(w, width=10)
txt_num2.grid(row=2, column=1)

btn2 = tk.Button(
    w,
    text="Yardas",
    command=convertir_metros,
    width=7
)
btn2.grid(row=2, column=2)

txt_res2 = tk.Entry(w, width=10)
txt_res2.grid(row=2, column=3, padx=5, pady=5)


lbl_num3 = tk.Label(
    w,
     text="YARDAS"
     )
lbl_num3.grid(row=3, column=0)

txt_num3 = tk.Entry(w, width=10)
txt_num3.grid(row=3, column=1)

btn3 = tk.Button(
    w,
     text="Metros", 
     command=convertir_yarda
     )
btn3.grid(row=3, column=2)

txt_res3 = tk.Entry(w, width=10)
txt_res3.grid(row=3, column=3)


w.mainloop()
