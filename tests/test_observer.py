"""
Test para el patrón de diseño Observer
"""

import os
import sys
import time
import random
from typing import Any

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest 
from src.utils.generador_ids import generador_id
from src.observer import *
from src.singleton import SistemaLogistico


def test_agregar_observador():
    """Test para agregar un observador al camión."""
    # Paso 1: Preparación
    sistema = SistemaLogistico.obtener_instancia()
    sistema_observador = SistemaObservador(sistema)
    camion = Camion(sistema)
    camion.observadores = [] # Limpiamos la lista para agregar el sistema de forma manual
    
    # Paso 2: Agregamos el observador
    camion.agregar_observador(sistema_observador)

    # Paso 3: Verificar que el observador esté en la lista de observadores
    assert sistema_observador in camion.observadores, "El observador no está en la lista."


if __name__ == '__main__':
    test_agregar_observador()
