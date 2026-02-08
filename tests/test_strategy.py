"""
Test para el patrón de diseño Strategy
"""

import os
import sys
import time
import random
from typing import Any

import pytest 
import asyncio

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utils.generador_ids import generador_id
from src.strategy import *


def get_datos_ejemplo() -> tuple[list]: 
    """Generamos datos de ejemplo."""
    datos_temp = [0.5, 0.6, 0.4, 0.5, 1.]
    datos_hum = [80, 81, 90, 85, 83, 84]
    
    return datos_temp, datos_hum

async def test_variacion():
    """Comprobamos si los cálculos se realizan correctamente."""
    # Paso 1: Preparación
    calculadora = CalculoVariaciones()
    datos_temp, datos_hum = get_datos_ejemplo()

    # Paso 2: Definimos el resultado teórico
    var_temp = 0.5
    var_hum = 4

    # Paso 3: Probamos la calculadora
    res_temp, res_hum = await calculadora.calcular(datos_temp, datos_hum)

    # Paso 4: Comprobación
    assert var_temp == res_temp
    assert var_hum == res_hum

async def main():
    # Ejecutamos los tests asíncronos
    await test_variacion()


if __name__ == '__main__':
    asyncio.run(main())