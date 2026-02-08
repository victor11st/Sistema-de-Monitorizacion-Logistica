"""
Clase: Procesador Datos
Patrón de Diseño: Chain of Responsility (R3)
"""

import os
import sys
import math
import asyncio
from functools import reduce
from itertools import starmap
from typing import Any
from datetime import timedelta

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.strategy import CalculoVariaciones

class ProcesadorDatos:

    def __init__(self):
        self.siguiente = None

    def elegir_siguiente(self, procesador) -> None:
        """Establece el siguiente procesador en la cadena."""
        self.siguiente = procesador
    
    async def procesar(self, id_camion: str, datos_acutales: tuple, historial_datos: dict) -> None:
        """Procesa los datos y pasa al siguiente procesador si existe."""
        pass

# Paso 1: Calcular los estadísticos
class Calculadora(ProcesadorDatos):
    
    async def procesar(self, id_camion: str, datos_actuales: tuple, historial_datos: dict) -> None | tuple[Any]:
        """Calcula las estadísticas para temperatura y humedad."""
        if not historial_datos: 
            if self.siguiente:
                await self.siguiente.procesar(id_camion, datos_actuales, historial_datos)
            return None
        
        # Paso 1: Convertimos el diccionario a una lista de tuplas (timestamp, valores)
        historial_array = []
        for timestamp, valores in historial_datos[id_camion].items():
            historial_array.append((timestamp, valores))

        # Paso 2: Ordenamos por timestamp (más reciente primero)
        try:
            historial_ordenado = sorted(historial_array, key=lambda x: x[0], reverse=True)
        except Exception as e:
            print('\n¡ERROR! No se pudo ordenar el historial por timestamp:', e)
            raise
    
        # Paso 3: Filtramos solo los datos de los últimos 60 segundos (12 muestras a 5 segundos cada una)
        timestamp_actual = datos_actuales[0]
        limite_tiempo = timestamp_actual - timedelta(seconds=60)
        
        # Filtramos los datos que están dentro de los últimos 60 segundos
        datos_ultimos_60s = [item for item in historial_ordenado if item[0] >= limite_tiempo]
        
        # Si no hay suficientes, usamos lo que tengamos
        if not datos_ultimos_60s:
            datos_ultimos_60s = historial_ordenado[:min(12, len(historial_ordenado))]
    
        # Paso 4: Extraemos los valores usando map
        try:
            temps = list(map(lambda x: x[0], historial_datos[id_camion].values()))
            hums  = list(map(lambda x: x[2], historial_datos[id_camion].values()))
        except TypeError:
            print('\n¡ERROR! El historial de datos no es un iterable...')
            raise
        except Exception as e:
            print('\n¡ERROR! No se ha podido realizar el map()...', e)
            raise

        # Paso 5: Calculamos la media y desvianza típica de los valores
        nt = len(temps)
        nh = len(hums)

        try:
            mu_temp = reduce(lambda x, y: x + y, temps) / nt
            mu_hum  = reduce(lambda x, y: x + y, hums) / nh
        except Exception as e:
            print('\n¡ERROR! No se pudo calcular la media para la temperatura y humedad...', e)

        std_temp = math.sqrt(reduce(lambda x, y: x + (y - mu_temp)**2, temps, 0) / nt)
        std_hum  = math.sqrt(reduce(lambda x, y: x + (y - mu_hum)**2, hums, 0) / nh)

        print('\n' + '-'*50)
        print(f'ESTADÍSTICAS DE LOS ÚLTIMOS 60 SEGUNDOS (Camión {id_camion})')
        print('·'*50)
        print('Temperatura:')
        print(f'    Media = {mu_temp:.2f}')
        print(f'    DesvT = {std_temp:.2f}')
        print('Humedad:')
        print(f'    Media = {mu_hum:.2f}')
        print(f'    DesvT = {std_hum:.2f}')
        print('-'*50)

        if self.siguiente:
            await self.siguiente.procesar(id_camion, datos_actuales, historial_datos)

        return mu_temp, std_temp, mu_hum, std_hum

# Paso 2: Verificar que la temperatura actual no supera el umbral
class VerificadorTemp(ProcesadorDatos):
    
    def __init__(self, umbral: float):
        super().__init__()
        self.umbral = umbral
    
    async def procesar(self, id_camion: str, datos_actuales: tuple, historial_datos: dict) -> bool:
        """Verifica si la temperatura actual supera el umbral."""
        temp_act = datos_actuales[1]
        supera = False

        if temp_act > self.umbral:
            print(f'\n¡ALERTA! Camión {id_camion}: Temperatura {temp_act:.2f}°C supera el umbral de {self.umbral}°C')
            supera = True
        
        if self.siguiente:
            await self.siguiente.procesar(id_camion, datos_actuales, historial_datos)

        return supera

# Paso 3: Verificar la variación de los últimos 30 segundos (5 segundos por muestra => 6 últimas muestras)
class VerificadorVariacion(ProcesadorDatos):

    def __init__(self):
        super().__init__()
        self.estrategia_calculo = CalculoVariaciones() 
    
    async def procesar(self, id_camion: str, datos_actuales: tuple, historial_datos: dict) -> None | bool:
        """Verifica si ha habido variaciones significativas en temperatura o humedad."""
        if len(historial_datos[id_camion]) < 6:  # Necesitamos tener al menos seis muestras (30s)
            print(f'\nTodavía no se tienen las suficientes muestras para comprobar la variación de temperatura y humedad en el camión {id_camion}.')
            return None
        
        # Paso 1: Ordenamos los timestamps del historial por orden descendente
        # el resultado es (timestamp, [valores])
        historial_array = []
        for timestamp, valores in historial_datos[id_camion].items():
            historial_array.append((timestamp, valores))

        try:
            historial_ordenado = sorted(historial_array, key=lambda x: x[0], reverse=True)
        except Exception as e:
            print('Se produjo un error al ordear los timestamps del historial:', e)
            raise
        
        historial_30s = historial_ordenado[:6]

        # Paso 2: Obtenemos datos de los últimos 30 segundos 
        temp_ult30s = list(map(lambda x: x[1][0], historial_30s))
        hum_ult30s  = list(map(lambda x: x[1][2], historial_30s))

        # Paso 3: Calculamos las variaciones
        # Por comprobar, no estoy del todo seguro que funcione (att. Germán)
        try:
            resultado = await self.estrategia_calculo.calcular(temp_ult30s, hum_ult30s)
        except Exception as e:
            print(f'Error en la función asíncrona.', e)
            return None
        
        variacion_temp, variacion_hum = resultado
        vt, vh = False, False

        if abs(variacion_temp) > 2:
            print(f'\n¡ALERTA! Camión {id_camion}: Variación de temperatura de {variacion_temp:.2f}°C en los últimos 30s')
            vt = True
        
        if abs(variacion_hum) > 2:
            print(f'\n¡ALERTA! Camión {id_camion}: Variación de humedad de {variacion_hum:.2f}% en los últimos 30s')
            vh = True

        if not vt and not vh:
            print(f'\nNo se han registrado variaciones significativas de humedad y temperatura en el camión {id_camion}.')
        
        if self.siguiente:
            await self.siguiente.procesar(id_camion, datos_actuales, historial_datos)

        return vt, vh
