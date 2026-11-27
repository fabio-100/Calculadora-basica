
import customtkinter as ctk

from Ventanas.ventana_calculadora import crear_ventana

def centrar_ventana(ventana, ancho, alto):

    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()

    posicion_x = (pantalla_ancho - ancho) // 2
    posicion_y = (pantalla_alto - alto) // 2

    ventana.geometry(f"{ancho}x{alto}+{posicion_x}+{posicion_y}")


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

ventana = crear_ventana()
centrar_ventana(ventana, 380, 580)

ventana.mainloop()

