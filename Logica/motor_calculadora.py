import ast
import re

from decimal import Decimal, getcontext


# Configura la precisión de los cálculos decimales.
getcontext().prec = 50


# Comprueba los límites de una expresión.
def validar_expresion(expresion):

    if len(expresion) > 45:
        return False

    numeros = re.findall(r"\d+(?:\.\d*)?|\.\d+", expresion)

    for numero in numeros:
        cantidad_digitos = sum(caracter.isdigit() for caracter in numero)

        if cantidad_digitos > 8:
            return False

    return True


# Evalúa de forma segura los componentes matemáticos.
def evaluar_nodo(nodo, expresion):

    if isinstance(nodo, ast.Expression):
        return evaluar_nodo(nodo.body, expresion)

    # Procesa números.
    elif isinstance(nodo, ast.Constant):

        if isinstance(nodo.value, (int, float)):
            texto = ast.get_source_segment(expresion, nodo)

            if texto is not None:
                return Decimal(texto)

        raise ValueError("Número no válido")

    # Procesa operaciones con signos.
    elif isinstance(nodo, ast.UnaryOp):

        valor = evaluar_nodo(nodo.operand, expresion)

        if isinstance(nodo.op, ast.UAdd):
            return valor

        elif isinstance(nodo.op, ast.USub):
            return -valor

    # Procesa operaciones matemáticas.
    elif isinstance(nodo, ast.BinOp):

        izquierda = evaluar_nodo(nodo.left, expresion)
        derecha = evaluar_nodo(nodo.right, expresion)

        if isinstance(nodo.op, ast.Add):
            return izquierda + derecha

        elif isinstance(nodo.op, ast.Sub):
            return izquierda - derecha

        elif isinstance(nodo.op, ast.Mult):
            return izquierda * derecha

        elif isinstance(nodo.op, ast.Div):
            if derecha == 0:
                raise ZeroDivisionError("No se puede dividir por cero")

            return izquierda / derecha

    raise ValueError("Operación no permitida")


# Calcula la expresión completa.
def calcular(expresion):

    if not expresion:
        raise ValueError("No hay ninguna operación")

    if not validar_expresion(expresion):
        raise ValueError("Se superó un límite permitido")

    # Convierte los símbolos visuales a operadores de Python.
    expresion_python = expresion.replace("×", "*").replace("÷", "/")

    # Convierte porcentajes numéricos a divisiones por 100.
    expresion_python = re.sub(
        r"(\d+(?:\.\d*)?|\.\d+)%",
        r"(\1/100)",
        expresion_python
    )

    # Analiza la expresión sin ejecutarla directamente.
    arbol = ast.parse(expresion_python, mode="eval")

    resultado = evaluar_nodo(arbol, expresion_python)

    return resultado


# Da formato al resultado para mostrarlo en pantalla.
def formatear_resultado(resultado):

    if resultado == 0:
        return "0"

    texto = format(resultado, "f")

    if "." in texto:
        texto = texto.rstrip("0").rstrip(".")

    return texto
