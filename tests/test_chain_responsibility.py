"""
Test para el patrón de diseño Chain of Responsibility
"""

import os
import sys
import time
import random
from typing import Any

import pytest 
import asyncio
from datetime import datetime, timedelta

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utils.generador_ids import generador_id
from src.procesador_datos import *


def get_datos_ejemplos() -> tuple[Any]:
    """Generar ejemplo."""
    t, h = 2, 90
    id_camion = generador_id()
    mensaje_camion = (datetime.now(), t, None, None, h)
    # Hacemos un historial ficticio de 60 s
    historial_datos = {
        id_camion: {
            mensaje_camion[0]: [t, None, h]
        }
    }

    segundos_lst = [segundos for segundos in range(5, 60, 5)]
    temp_hum_lst = [
        (0, 90), (1, 92), (2, 94), (3, 88), (4, 85), (5, 91),
        (6, 89), (7, 95), (3, 87), (2, 100), (-1, 102)
    ]
    for segundos, temp_hum in zip(segundos_lst, temp_hum_lst):
        historial_datos[id_camion][datetime.now() - timedelta(seconds=segundos)] = [temp_hum[0], None, temp_hum[1]]

    return id_camion, mensaje_camion, historial_datos

async def test_estadisticos():
    """Comprobamos el correcto funcionamiento de la clase Calculadora."""
    # Paso 1: Preparación
    calculadora = Calculadora()
    id_camion, mensaje_camion, historial_datos = get_datos_ejemplos()
    
    # Paso 2: Definimos los resultados teóricos (aproximación)
    media_temp = 2.83
    sigma_temp = 2.27
    media_hum  = 92.75
    sigma_hum  = 4.95

    # Paso 3: Resultados de la función procesar
    mu_temp, std_temp, mu_hum, std_hum = await calculadora.procesar(id_camion, mensaje_camion, historial_datos)

    # Paso 4: La diferencia de los valores no debe ser muy grande (por posibles redondeos)
    assert abs(media_temp - mu_temp) < 1
    assert abs(sigma_temp - std_temp) < 1
    assert abs(media_hum - mu_hum) < 1
    assert abs(sigma_hum - std_hum) < 1

async def test_umbral():
    """Comprobaremos que se notifica correctamente en caso de superar el umbral."""
    # Paso 1: Preparación
    verificador = VerificadorTemp(umbral=1.5)
    id_camion, mensaje_camion, historial_datos = get_datos_ejemplos()

    # Paso 2: Comprobar que devuelve True (temperatura actual = 2)
    superado = await verificador.procesar(id_camion, mensaje_camion, historial_datos)
    assert superado 

    # Paso 3: Cambiamos el umbral
    verificador = VerificadorTemp(umbral=2.01)

    # Paso 4: Comprobar que devuelve False
    superado = await verificador.procesar(id_camion, mensaje_camion, historial_datos)
    assert superado is False

async def test_variacion():
    """Comprobar que las variaciones se controlan de forma correcta."""
    # PREGUNTAR AL PROFESOR COMO HACER TEST DE UNA CORUTINA
    # Paso 1: Preparación
    variacion = VerificadorVariacion()
    id_camion, mensaje_camion, historial_datos = get_datos_ejemplos()

    # Paso 2: Procesar los datos
    vt, vh = await variacion.procesar(id_camion, mensaje_camion, historial_datos)

    # Paso 3: Comprobar que se ha detectado variación para temperatura y humedad
    assert vt is False
    assert vh

async def main():
    # Ejecutar los tests
    await test_estadisticos()
    await test_umbral()
    await test_variacion()


if __name__ == '__main__':
    asyncio.run(main())