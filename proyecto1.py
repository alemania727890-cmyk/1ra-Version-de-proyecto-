import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk


USUARIO = "javier"
CONTRASENA = "123"


def cargar_imagen(ruta, tamaño):
    img = Image.open(ruta)
    img = img.resize(tamaño)
    return ImageTk.PhotoImage(img)


def crear_marco_superior(ventana):
    frame_superior = tk.Frame(ventana)
    frame_superior.grid(row=0, column=0, columnspan=2, pady=10)

    
    img_logo = cargar_imagen("C:/Users/alema/Downloads/logs.jpg", (100, 100))
    label_img = tk.Label(frame_superior, image=img_logo)
    label_img.image = img_logo
    label_img.grid(row=0, column=0, rowspan=2, padx=20)

    
    label_titulo = tk.Label(frame_superior, text="Fresita Makeup", font=("Arial", 20))
    label_titulo.grid(row=0, column=1, sticky="w")

    label_subtitulo = tk.Label(frame_superior, text="Belleza dulce como una fresa", font=("Arial", 14))
    label_subtitulo.grid(row=1, column=1, sticky="w")


def crear_imagenes_inferiores(ventana):
    img_izq = cargar_imagen("C:/Users/alema/Downloads/copi.jpg", (90, 90))
    label_izq = tk.Label(ventana, image=img_izq)
    label_izq.image = img_izq
    label_izq.place(x=0, rely=1.0, anchor="sw")  

    img_der = cargar_imagen("C:/Users/alema/Downloads/logos.jpg", (100, 60))
    label_der = tk.Label(ventana, image=img_der)
    label_der.image = img_der
    label_der.place(relx=1.0, rely=1.0, anchor="se") 


def limpiar_ventana(ventana):
    for widget in ventana.winfo_children():
        widget.destroy()


def crear_botones(ventana, botones_habilitados):
    frame_botones = tk.Frame(ventana)
    frame_botones.grid(row=2, column=0, columnspan=2, pady=20)

    b1 = ttk.Button(frame_botones, text="Login", command=lambda: mostrar_ventana1(ventana))
    b2 = ttk.Button(frame_botones, text="Inicio", command=lambda: mostrar_ventana2(ventana))
    b3 = ttk.Button(frame_botones, text="Pedidos y Mensaje", command=lambda: mostrar_ventana3(ventana))
    b4 = ttk.Button(frame_botones, text="Catalogo", command=lambda: mostrar_ventana4(ventana))
    b5 = ttk.Button(frame_botones, text="Cotizacion", command=lambda: mostrar_ventana5(ventana))
    b6 = ttk.Button(frame_botones, text="Factura", command=lambda: mostrar_ventana6(ventana))
    
    
    b1.grid(row=0, column=0, padx=5)
    b2.grid(row=0, column=1, padx=5)
    b3.grid(row=0, column=2, padx=5)
    b4.grid(row=0, column=3, padx=5)
    b5.grid(row=0, column=4, padx=5)
    b6.grid(row=0, column=5, padx=5)

    
    for i, habilitado in enumerate(botones_habilitados):
        if not habilitado:
            frame_botones.grid_slaves(row=0, column=i)[0].config(state="disabled")

    return [b1, b2, b3, b4, b5, b6]


def mostrar_ventana1(ventana=None):
    if ventana is None:
        ventana = tk.Tk()
        ventana.title("Ventana 1 - Login")
        ventana.geometry("700x700")
    else:
        limpiar_ventana(ventana)

    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)

    
    botones = crear_botones(ventana, [True, False, False, False, False, False])


    frame_login = tk.Frame(ventana)
    frame_login.grid(row=3, column=0, columnspan=2, pady=20)

    tk.Label(frame_login, text="Usuario:").grid(row=0, column=0, padx=5, pady=5)
    usuario_entry = ttk.Entry(frame_login)
    usuario_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_login, text="Contraseña:").grid(row=1, column=0, padx=5, pady=5)
    contrasena_entry = ttk.Entry(frame_login, show="*")
    contrasena_entry.grid(row=1, column=1, padx=5, pady=5)

    def validar_login():
        if usuario_entry.get() == USUARIO and contrasena_entry.get() == CONTRASENA:
            messagebox.showinfo("Éxito", "Login correcto")
            for b in botones:
                b.config(state="normal")
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    ttk.Button(frame_login, text="Iniciar sesión", command=validar_login).grid(row=2, column=0, columnspan=2, pady=10)

    label_olvido = tk.Label(frame_login, text="¿Olvidaste tu contraseña?", font=("Arial", 10))
    label_olvido.grid(row=3, column=0, columnspan=2, pady=5)

    def recuperar_contrasena():
        messagebox.showinfo("Recuperar contraseña", "Por favor contacta al administrador para restablecer tu contraseña.")
    ttk.Button(frame_login, text="Recuperar", command=recuperar_contrasena).grid(row=4, column=0, columnspan=2, pady=5)
    ventana.mainloop()

def mostrar_ventana2(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True])

    tk.Label(ventana, text="Inicio", font=("Arial", 12)).grid(row=4, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Visión: Ser tu distribuidora de maquillajes número uno", font=("Arial", 12)).grid(row=5, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Misión: Darte el mejor precio, calidad y hacerte feliz", font=("Arial", 12)).grid(row=6, column=0, columnspan=3, padx=50, pady=10)
    tk.Label(ventana, text="Ubicación: CBTIs 260, Puebla de Zaragoza, México", font=("Arial", 12)).grid(row=7, column=0, columnspan=3, padx=50, pady=10)

def mostrar_ventana3(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True])


    tk.Label(ventana, text="Contacto", font=("Arial", 12)).grid(row=3, column=0, columnspan=1, padx=50, pady=10)
    tk.Label(ventana, text="Ingresa tu mensaje:", font=("Arial", 12)).grid(row=4, column=0, columnspan=1, padx=50, pady=10)
    caja = ttk.Entry(ventana, width=50)
    caja.grid(row=5, column=0, columnspan=1, padx=50, pady=5)
    ttk.Button(ventana, text="Mandar", command=lambda: print("Mensaje:", caja.get())).grid(row=6, column=0, columnspan=1, pady=10)
    tk.Label(ventana, text="Pedidos:", font=("Arial", 12)).grid(row=3, column=1, columnspan=2, padx=50, pady=10)
    tk.Label(ventana, text="-Rubor Avon 20 piezas", font=("Arial", 12)).grid(row=4, column=1, columnspan=2, padx=50, pady=10)
    tk.Label(ventana, text="-Rimel Bissu 10 piezas", font=("Arial", 12)).grid(row=5, column=1, columnspan=2, padx=50, pady=10)
    tk.Label(ventana, text="-Delineador Dior 15 piezas", font=("Arial", 12)).grid(row=6, column=1, columnspan=2, padx=50, pady=10)
    tk.Label(ventana, text="-Gloss Dior 10 piezas", font=("Arial", 12)).grid(row=7, column=1, columnspan=2, padx=50, pady=10)
    tk.Label(ventana, text="-Enchinador 10 piezas", font=("Arial", 12)).grid(row=8, column=1, columnspan=2, padx=50, pady=10)
    
    

def mostrar_ventana4(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True])
    
    tk.Label(ventana, text="Precios por pieza:", font=("Arial", 12)).grid(row=3, column=0, columnspan=2, padx=50, pady=10)
def mostrar_ventana5(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True])

def mostrar_ventana6(ventana):
    limpiar_ventana(ventana)
    crear_marco_superior(ventana)
    crear_imagenes_inferiores(ventana)
    crear_botones(ventana, [True, True, True, True, True, True])


if __name__ == "__main__":
    mostrar_ventana1()






