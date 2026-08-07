import tkinter as tk
#crear ventana
ventana =tk.Tk()
#titulo de la ventana
ventana.title("mi primer formulario")

ventana.geometry ("420x540")

#etiqueta
tk.Label(ventana, text="CODIGO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="NOMBRE:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="APELLIDO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()

#etiqueta
tk.Label(ventana, text="EDAD:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="GENERO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()




#etiqueta
tk.Label(ventana, text="GRADO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="SECCION:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="FECHA DE ACIMIENTO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()


#etiqueta
tk.Label(ventana, text="ESTADO CIVIL:").pack()
#cuadro de texto
tk.Entry(ventana).pack()



#etiqueta
tk.Label(ventana, text="ESTADO CIVIL:").pack()
#cuadro de texto
tk.Entry(ventana).pack()



#etiqueta
tk.Label(ventana, text="COLOR FAVORITO:").pack()
#cuadro de texto
tk.Entry(ventana).pack()



#etiqueta
tk.Label(ventana, text="EMAIL:").pack()
#cuadro de texto
tk.Entry(ventana).pack()









#boton
tk.Button(ventana, text="guardar").pack()
#boton
tk.Button(ventana, text="salir").pack()


#mostrar la ventana
ventana.mainloop()


