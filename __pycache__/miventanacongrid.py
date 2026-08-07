import tkinter as tk
#--window desing objet-----
window = tk.Tk()

window.title("Mi formulario gui con grid")

#---creating label nombre
label_nombre = tk.Label(window, text="Nombre:").grid(row=0, column=0)

#----creating entry objeto
txt_nombre=tk.Entry(window)
txt_nombre.grid(row=0, column=1)
window.mainloop()

