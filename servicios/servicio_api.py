import requests


# Este servicio consulta las APIs externas de divisas (USD) y clima para Chile y Estados Unidos
class ApiService:

  def __init__(self):
    self.__url_dolar_api = "https://cl.dolarapi.com/v1/cotizaciones"
    self.__url_weather = "https://api.boostr.cl/weather"

    # 3 destinos de Chile (estaciones OACI para API Boostr)
    self.__estaciones_chile = {
        "santiago": "SCEL",
        "calama": "SCCF",
        "punta arenas": "SCCI",
    }

    # 3 destinos de Estados Unidos (coordenadas para consulta internacional)
    self.__destinos_eeuu = {
        "miami": ("Miami, Estados Unidos", 25.7617, -80.1918),
        "nueva york": ("Nueva York, Estados Unidos", 40.7128, -74.0060),
        "orlando": ("Orlando, Estados Unidos", 28.5383, -81.3792),
    }

  def obtener_tipo_cambio(self, codigo_moneda="usd"):
    try:
      # Consulta el valor de venta de la moneda (por defecto dolar estadounidense)
      url = f"{self.__url_dolar_api}/{codigo_moneda.lower()}"
      response = requests.get(url, timeout=5)

      if response.status_code == 200:
        datos = response.json()
        return float(datos["venta"])
      return None
    except Exception:
      return None

  def obtener_clima_destino(self, nombre_destino):
    clave = nombre_destino.strip().lower()

    # 1. Si el destino es de Estados Unidos, consulta su clima internacional
    if clave in self.__destinos_eeuu:
      return self.__obtener_clima_eeuu(self.__destinos_eeuu[clave])

    # 2. Si es un destino de Chile (o codigo SC*), consulta api.boostr.cl
    try:
      if len(clave) == 4 and clave.startswith("sc"):
        codigo = clave.upper()
      else:
        codigo = self.__estaciones_chile.get(clave, "SCEL")

      headers = {"accept": "application/json"}
      url = f"{self.__url_weather}/{codigo}.json"
      response = requests.get(url, headers=headers, timeout=5)
      response.raise_for_status()

      diccionario = response.json()
      return {
          "ciudad": diccionario["data"]["city"],
          "condicion": diccionario["data"]["condition"],
          "temperatura": diccionario["data"]["temperature"],
          "humedad": diccionario["data"]["humidity"],
      }
    except Exception:
      return None

  def __obtener_clima_eeuu(self, info_ciudad):
    try:
      # Pide temperatura y humedad actual usando las coordenadas del destino en EE.UU.
      nombre_oficial, lat, lon = info_ciudad
      url = (
          "https://api.open-meteo.com/v1/forecast"
          f"?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
      )
      datos = requests.get(url, timeout=5).json()
      actual = datos["current"]
      return {
          "ciudad": nombre_oficial,
          "condicion": "Clima internacional",
          "temperatura": actual["temperature_2m"],
          "humedad": actual["relative_humidity_2m"],
      }
    except Exception:
      return None