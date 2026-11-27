
import customtkinter as ctk

from tkinter import messagebox

from Moleculas.panel_operacion import crear_pantalla
from Organismos.teclado import crear_teclado

from Logica.motor_calculadora import (
    validar_expresion,
    calcular,
    formatear_resultado
)


# Crea y administra la ventana principal.
def crear_ventana():

    ventana = ctk.CTk()

    ventana.title("Calculadora")
    ventana.geometry("380x580")
    ventana.minsize(350, 580)

    ventana.configure(fg_color="#D3D3D3")

    expresion = ""
    resultado_actual = None

    # Crea la pantalla superior.
    _, etiqueta_operacion, etiqueta_resultado = crear_pantalla(ventana)

    etiqueta_resultado.configure(text="0")

    # Actualiza el contenido de la pantalla.
    def actualizar_pantalla():

        etiqueta_operacion.configure(text=expresion)

    # Procesa las pulsaciones de los botones.
    def presionar(valor):

        nonlocal expresion, resultado_actual

        # Limpia toda la operación.
        if valor == "C":

            expresion = ""
            resultado_actual = None

            etiqueta_operacion.configure(text="")
            etiqueta_resultado.configure(text="0")

            return

        # Elimina el último carácter.
        if valor == "⌫":

            if expresion:
                expresion = expresion[:-1]

            resultado_actual = None

            actualizar_pantalla()

            etiqueta_resultado.configure(text="0")

            return

        # Calcula el resultado.
        if valor == "=":

            if not expresion:
                return

            try:

                resultado_actual = calcular(expresion)

                texto_resultado = formatear_resultado(resultado_actual)

                etiqueta_resultado.configure(text=texto_resultado)

            except ZeroDivisionError:

                etiqueta_resultado.configure(text="Error: división por 0")

            except Exception:

                etiqueta_resultado.configure(text="Operación no válida")

            return

        # Si ya había un resultado, permite continuar
        # operando con él o comenzar una operación nueva.
        if resultado_actual is not None:

            if valor.isdigit() or valor == ".":
                expresion = ""

            elif valor in ["+", "-", "×", "÷", "%"]:
                expresion = formatear_resultado(resultado_actual)

            resultado_actual = None

        # Alterna entre paréntesis de apertura y cierre.
        if valor == "( )":

            abiertos = expresion.count("(")
            cerrados = expresion.count(")")

            if abiertos > cerrados and expresion and expresion[-1] in "0123456789)%":
                valor = ")"
            else:
                    valor = "("

        # Evita agregar más de un punto decimal por número.
        if valor == ".":

            numeros = __import__("re").findall(
            r"\d+(?:\.\d*)?|\.\d+",
            expresion
            )

            if numeros and "." in numeros[-1]:
                return

            if not numeros or not expresion or expresion[-1] in "+-×÷(":
                valor = "0."

        # Comprueba los límites antes de agregar el carácter.
        nueva_expresion = expresion + valor

        if not validar_expresion(nueva_expresion):
            return

        expresion = nueva_expresion

        actualizar_pantalla()

        etiqueta_resultado.configure(text="0")

    # Crea el teclado numérico
    crear_teclado(ventana, presionar)

    # Habilito el teclado
    def teclado_fisico(evento):

        tecla = evento.char

        # Convierte los operadores físicos a los símbolos de la calculadora.
        equivalencias = {
            "*": "×",
            "/": "÷"
        }

        tecla = equivalencias.get(tecla, tecla)

        # Permite ingresar números y operadores.
        if tecla in "0123456789.+-×÷%":
            presionar(tecla)


    ventana.bind_all("<Key>", teclado_fisico)

    ventana.bind_all("<Return>", lambda evento: presionar("="))
    ventana.bind_all("<KP_Enter>", lambda evento: presionar("="))

    # Permite borrar con Backspace.
    ventana.bind_all("<BackSpace>", lambda evento: presionar("⌫"))

    # Permite limpiar con Escape.
    ventana.bind_all("<Escape>", lambda evento: presionar("C"))


    return ventana
