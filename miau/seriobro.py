from tkinter import *

raiz = Tk()
barra = Menu(raiz)
raiz.config(menu = barra)
etiqueta = Menu(barra, tearoff = 0)
etiqueta.add_command(label = 'hoy')
etiqueta.add_command(label = 'mañana')
barra.add_cascade(label = 'Fecha', menu = etiqueta)

""" miFrame = Frame()
miFrame.pack()
miFrame.config(width = '350', height= '250')

#Labels
miLabel = Label(miFrame, text = 'Hola, carebola')
miLabel.place(x = 100, y = 150)
miLabel.config(fg = 'blue', font = ('comic Sans MS', 15))
miIma = PhotoImage(file = 'ratón.png')
miLabel2 = Label(miFrame, image = miIma)
miLabel2.place(x = 200, y = 250)
raiz.mainloop()   """

""" from tkinter import *

# Crear ventana principal
ventana = Tk()
ventana.title("Ejemplo de botón")
ventana.geometry("300x200")

# Función que se ejecuta al hacer clic en el botón
def saludar():
    print("¡Hola desde el botón!")

# Crear el botón
boton = Button(ventana, text="Haz clic aquí", command=saludar)
boton.pack(pady=20)

# Ejecutar la ventana
ventana.mainloop() """


miFrame = Frame(raiz, width = 300, height = 100)
miFrame.pack()

Label1 = Label(miFrame, text = 'Sexo')
Label1.grid(row = 1, column = 0, padx = 5, pady = 5)

option  = IntVar()

R1 = Radiobutton(miFrame, text = 'M', variable = option, value = 1).pack()
R1.grid(row = 2, column = 0, padx = 5, pady = 5)

R2 = Radiobutton(miFrame, text = 'F', variable = option, value = 2).pack()
R2.grid(row = 2, column = 1, padx = 5, pady = 5)

Label2 = Label(miFrame, text = 'Contacto')
Label2.grid(row = 5, column = 0, padx = 5, pady = 5)
t = IntVar()
m = IntVar()
n = IntVar()

check1 = Checkbutton(Frame, raiz, text = 'Mañana', variable = t, onvalue = 1, offvalue = 0).pack()
check1.grid(row = 4, column = 1, padx = 5, pady = 5)



check2 = Checkbutton(Frame, text = 'Tarde', variable = m, onvalue = 1, offvalue = 0).pack()
check2.grid(row = 5, column = 1, padx = 5, pady = 5)


check3 = Checkbutton(Frame, text = 'Noche', variable = n, onvalue = 1, offvalue = 0).pack()
check3.grid(row = 6, column = 1, padx = 5, pady = 5)



def envío():
    pass
boton = Button(raiz, text = 'Enviar', command = envío)
boton.pack()

raiz.mainloop()
 







