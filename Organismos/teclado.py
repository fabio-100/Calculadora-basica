
import customtkinter as ctk

from Atomos.botones import crear_boton


# Crea el teclado completo de la calculadora.
def crear_teclado(padre, presionar):

    contenedor = ctk.CTkFrame(
        padre,
        fg_color="transparent"
    )

    contenedor.pack(
        fill="both",
        expand=True,
        padx=5,
        pady=(5, 15)
    )

    botones = [
        ["C", "⌫", "%", "÷"],
        ["7", "8", "9", "×"],
        ["4", "5", "6", "-"],
        ["1", "2", "3", "+"],
        ["( )", "0", ".", "="]
    ]

    for fila in range(5):
        contenedor.grid_rowconfigure(fila, weight=1)

    for columna in range(4):
        contenedor.grid_columnconfigure(columna, weight=1)

    for fila in range(5):
        for columna in range(4):

            texto = botones[fila][columna]

            if texto in ["C", "⌫"]:
                color = "#C55959"
                hover = "#C04242"
                color_texto = "#000000"

            elif texto == "=":
                color = "#3BA05D"
                hover = "#257945"
                color_texto = "#1C422B"

            elif texto in ["%", "÷", "×", "-", "+"]:
                color = "#B8D1F3"
                hover = "#88A5CE"
                color_texto = "#2463A6"

            else:
                color = "#FFFFFF"
                hover = "#CBD8EE"
                color_texto = "#202938"

            boton = crear_boton(
                contenedor,
                texto,
                lambda valor=texto: presionar(valor),
                color,
                hover,
                color_texto
            )

            boton.grid(
                row=fila,
                column=columna,
                sticky="nsew",
                padx=4,
                pady=4
            )

    return contenedor
