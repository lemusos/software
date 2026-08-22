import tkinter as tk

#------------------creating window------------------------#

root=tk.Tk()
root.title("this is the parent window")
root.geometry("320x200")
root.resizable(False, False)


#-----------adding the label control to parent  window-------------#

ibl_title=tk.Label(root, text="this is the main from")
ibl_title.grid(column=0, row=0, padx=5, pady=5, sticky="w")



iblTexto=tk.label(root,text="texto recibido")






def abrirModal():
    ventanaModal=tk.Toplevel(root)
    ventanaModal.title("estas en la ventana modal")
    ventanaModal.geometry("250x220")
    ventanaModal.resizable(False, False)
    ventanaModal.grab_set()
    lbltexto=tk.Label(ventanaModal,text="texto a pasar").grid(column=0,row=0,padx=5,pady=5,sticky="w")
    txtTextoPasar=tk.Entry(ventanaModal).grid(column=1,row=0, padx=5, pady=5, sticky="w")
    btbpasarDatos=tk.Button(ventana)


























    

#-----------adding botton to call the modal window-------------#

btn_abrirModal=tk.Button(root, text="abrir modal",command=abrirModal)
btn_abrirModal.grid(column=0, row=2, padx=5, pady=5)


#-----------adding botton to close the parent window-------------#
btn_cerrar=tk.Button(root, text="cerrar ventana")
btn_cerrar.grid(column=1,row=2,padx=5, pady=5)
btn_cerrar.mainloop()

