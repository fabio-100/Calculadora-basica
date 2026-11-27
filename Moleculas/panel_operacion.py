
import customtkinter as ctk


# Crea la pantalla donde se muestran la operación y el resultado.
def crear_pantalla(padre):

    contenedor = ctk.CTkFrame(
        padre,
        fg_color="#EEEEEE",
        corner_radius=16
    )

    contenedor.pack(fill="x", padx=15, pady=(15, 10))

    etiqueta_operacion = ctk.CTkLabel(
        contenedor,
        text="",
        font=("Arial", 23),
        text_color="#64748B",
        anchor="e"
    )

    etiqueta_operacion.pack(
        fill="x",
        padx=15,
        pady=(20, 5)
    )

    etiqueta_resultado = ctk.CTkLabel(
        contenedor,
        text="0",
        font=("Arial", 36, "bold"),
        text_color="#172B4D",
        anchor="e"
    )

    etiqueta_resultado.pack(
        fill="x",
        padx=15,
        pady=(5, 20)
    )

    return contenedor, etiqueta_operacion, etiqueta_resultado
