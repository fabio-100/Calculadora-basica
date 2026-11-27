import customtkinter as ctk


# Crea un botón individual de la calculadora.
def crear_boton(padre, texto, comando, color="#E8EDF5", color_hover="#D5DEEC",
                color_texto="#202938"):

    boton = ctk.CTkButton(
        padre,
        text=texto,
        command=comando,
        font=("Arial", 22, "bold"),
        fg_color=color,
        hover_color=color_hover,
        text_color=color_texto,
        corner_radius=12,
        height=65,
        border_width=0
    )

    return boton
