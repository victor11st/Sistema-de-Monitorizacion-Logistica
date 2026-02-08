from openlocationcode import openlocationcode as olc

class AdaptadorCoordenadas:
    def __init__(self):
        pass
    
    def gms_a_decimal(self, grados, minutos, segundos, direccion):
        """Convierte GMS (grados, minutos, segundos) a decimal."""
        decimal = grados + minutos / 60 + segundos / 3600
        if direccion in ['S', 'W']:
            decimal *= -1
        return decimal  # Convertir 40° 44' 30" N gms ---> 40 + 0.7333 + 0.0083 = 40.7416 a decimal

    def decimal_a_gms(self, decimal, es_latitud=True):
        """Convierte coordenadas decimales a GMS."""
        direccion = ''
        if es_latitud:
            direccion = 'N' if decimal >= 0 else 'S'
        else:
            direccion = 'E' if decimal >= 0 else 'W'
        decimal = abs(decimal)
        grados = int(decimal)
        minutos_float = (decimal - grados) * 60
        minutos = int(minutos_float)
        segundos = round((minutos_float - minutos) * 60, 2)
        return grados, minutos, segundos, direccion # Convertir 40 + 0.7333 + 0.0083 = 40.7416 decimal ---> 40° 44' 30" N a GMS

    def gms_a_olc(self, lat_gms, lon_gms):
        """Convierte coordenadas GMS a código OLC."""
        lat_decimal = self.gms_a_decimal(*lat_gms)
        lon_decimal = self.gms_a_decimal(*lon_gms)
        return olc.encode(lat_decimal, lon_decimal)
    
    def olc_a_gms(self, codigo_olc):
        """Convierte código OLC a coordenadas GMS (centro del área codificada)."""
        area = olc.decode(codigo_olc)
        lat_centro = (area.latitudeLo + area.latitudeHi) / 2
        lon_centro = (area.longitudeLo + area.longitudeHi) / 2
        lat_gms = self.decimal_a_gms(lat_centro, es_latitud=True)
        lon_gms = self.decimal_a_gms(lon_centro, es_latitud=False)
        return lat_gms, lon_gms

    # Lo que hemos hecho hasta ahora ha sido:
    # Primero convierte las coordenadas GMS a decimales y luego genera el código OLC para la ubicación.

    def imprimir_gms(self, label, gms):
        """Formato para imprimir coordenadas GMS."""
        grados, minutos, segundos, direccion = gms
        return f"{label}: {grados}° {minutos}′ {segundos}″ {direccion}"

    def obtener_codigo_olc(self, lat_gms, lon_gms):
        """Obtiene el código OLC para las coordenadas GMS proporcionadas."""
        return self.gms_a_olc(lat_gms, lon_gms)

    def obtener_coordenadas_gms(self, codigo_olc):
        """Obtiene las coordenadas GMS a partir de un código OLC."""
        return self.olc_a_gms(codigo_olc)
