import os

import requests


class FileDownloader:
    def __init__(self, directorio_destino):
        """
        Inicializa el objeto FileDownloader con el directorio de destino proporcionado.

        directorio_destino (str): La ruta del directorio donde se guardarán los archivos descargados.
        """
        self.directorio_destino = directorio_destino
        self.crear_directorio()

    def crear_directorio(self):
            """
            Crea el directorio de destino si no existe.
            """

            if not os.path.exists(self.directorio_destino):
                os.makedirs(self.directorio_destino)

    def descargar_archivo(self, url):
        """
        Descarga un archivo desde una URL y lo guarda en el directorio de destino con el nombre especificado.

        url (str): La URL del archivo que se desea descargar.
        nombre_archivo (str): El nombre del archivo que se guardará en el directorio de destino.
        """
        try:
            respuesta = requests.get(url)
            nombre_archivo = url.split("/")[-1]
            ruta_archivo = os.path.join(self.directorio_destino, nombre_archivo)

            with open(ruta_archivo, "wb") as archivo:
                archivo.write(respuesta.content)
            
            print(f"Archivo descargado: {nombre_archivo} en {self.directorio_destino}")
        except Exception as e:
            print(f"Error al descargar archivo: {e}")

    def filtrar_descargar_archivos(self, urls, tipos_archivos="all"):
        """
        Filtra y descarga archivos de una lista de URLs según su extensión.

        urls (list): Una lista de URLs de archivos que se desean descargar.
        tipos_archivos (str, opcional): El tipo de archivos que se desean descargar. 
            Puede ser "all" para descargar todos los archivos o una extensión específica (por ejemplo, "pdf").
            Por defecto es "all".
        """
        for url in urls:
            if tipos_archivos == ["all"]:
                self.descargar_archivo(url)
            else:
                for url in urls:
                    if any(url.endswith(f".{tipo}") for tipo in tipos_archivos):
                        self.descargar_archivo(url)
                    else:
                        print(f"El archivo {url} no es del tipo {tipos_archivos}. No se descargará.")
                        continue