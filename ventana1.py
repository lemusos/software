import tkinter as tk
#crear ventana
ventana =tk.Tk()
#titulo de la ventana
ventana.title("mi primer formulario")

#etiqueta
tk.Label(ventana, text="nombre:").pack()
#cuadro de texto
tk.Entry(ventana).pack()
#boton
tk.Button(ventana, text="aceptar").pack()
#mostrar la ventana
ventana.mainloop()