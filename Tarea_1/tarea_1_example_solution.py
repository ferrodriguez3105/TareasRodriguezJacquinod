# -*- coding: utf-8 -*-
"""
Solucion para la Seccion Practica - Tarea 1
Contiene los metodos filtrar_vocales y encontrar_extremos.
"""


def filtrar_vocales(cadena, bandera):
    """Filtra vocales o consonantes de una cadena segun la bandera.

    Parametros:
        cadena (str): cadena de texto a filtrar.
        bandera (bool): True retorna solo vocales, False solo
            consonantes.

    Retorna:
        tuple: (codigo de estado, string filtrado o None en error).
    """
    # a. Verificar que cadena sea un string. Si no lo es, retorna -100.
    if type(cadena) is not str:
        return -100, None

    # c. Verificar que cadena no sea un string vacio. Retorna -300.
    if len(cadena) == 0:
        return -300, None

    # b. Verificar que cadena solo contenga letras del abecedario.
    # Retorna -200. Usamos isalpha().
    if not cadena.isalpha():
        return -200, None

    # d. Verificar que cadena no sea mayor a 30 caracteres. Retorna -400.
    if len(cadena) > 30:
        return -400, None

    # e. Verificar que bandera sea un booleano estricto. Retorna -500.
    if type(bandera) is not bool:
        return -500, None

    # Logica principal del metodo
    vocales = "aeiouAEIOU"
    resultado = ""

    if bandera:
        # f. Si la bandera es True, se guardan solo las vocales
        # manteniendo el orden original.
        for letra in cadena:
            if letra in vocales:
                resultado += letra
    else:
        # g. Si la bandera es False, se guardan solo las consonantes
        # manteniendo el orden original.
        for letra in cadena:
            if letra not in vocales:
                resultado += letra

    # h. Retorna exito (codigo 0) y el string resultante.
    return 0, resultado


def encontrar_extremos(lista_numeros):
    """Encuentra el valor minimo y maximo de una lista de numeros.

    Parametros:
        lista_numeros (list): lista de enteros o flotantes.

    Retorna:
        tuple: (codigo de estado, minimo, maximo). En caso de error
            se retorna None en minimo y maximo.
    """
    # a. Verificar que el parametro sea estrictamente una lista.
    # Retorna -600.
    if type(lista_numeros) is not list:
        return -600, None, None

    # b. Verificar que todos los elementos sean numeros (int o
    # float), excluyendo booleanos. Retorna -700.
    for elemento in lista_numeros:
        if type(elemento) not in [int, float] or type(elemento) is bool:
            return -700, None, None

    # c. Verificar que la lista no este vacia. Retorna -800.
    if len(lista_numeros) == 0:
        return -800, None, None

    # d. Verificar que la lista no tenga mas de 15 elementos.
    # Retorna -900.
    if len(lista_numeros) > 15:
        return -900, None, None

    # Logica principal: encontrar minimo y maximo con funciones
    # integradas de Python.
    minimo = min(lista_numeros)
    maximo = max(lista_numeros)

    # Retorna exito (codigo 0), el valor minimo y el maximo en ese
    # orden especifico.
    return 0, minimo, maximo
