"""
Clase: CalculosConcurrentes
Patrón de diseño: Strategy (R4)
"""

import asyncio

class CalculosConcurrents:
    
    async def calcular(self, datos: list):
        pass


class CalculoVariaciones(CalculosConcurrents):

    async def calcular(self, datos_temp: list[float], datos_hum: list[float]) -> tuple[float]:
        """Obtener la variación de humedad y temperatura de los últimos 30 segundos."""
        resultados = await asyncio.gather(
            self._calcula_variacion(datos_temp),
            self._calcula_variacion(datos_hum)
        )
        
        return tuple(resultados)
    
    async def _calcula_variacion(self, datos: list[float]) -> float:
        """Calcula la variación de los datos."""
        await asyncio.sleep(3)
        return abs(datos[0] - datos[-1])
    
