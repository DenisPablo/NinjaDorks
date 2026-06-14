from dotenv import load_dotenv, set_key
import os
from fileDownloader import FileDownloader
from googlesearch import GoogleSearch
import argparse
import sys

from result_parser import ResultParser


def env_config():
    """
    Esta función permite configurar las variables de entorno necesarias para utilizar la API de Búsqueda Personalizada de Google.
    """
    print("Por favor, introduce las credenciales de la API de Google Custom Search.")
    api_key = input("API Key: ")
    search_engine_id = input("Search Engine ID: ")

    set_key(".env", "API_KEY", api_key)
    set_key(".env", "SEARCH_ENGINE_ID", search_engine_id)

    print("Las credenciales se han guardado correctamente en el archivo .env.")

def main (query, configure, start_page, pages, lang, output_json, download):
    
    env_exist = os.path.exists(".env")

    if not env_exist or configure:
        env_config()
        sys.exit(1)

    #Cargo las variables de entorno
    load_dotenv()

    #Leemos la clave de la API y el ID
    API_KEY = os.getenv("API_KEY")

    SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")

    
    if not query:
        print("Debes introducir una consulta de búsqueda.")
        sys.exit(1)

    gsearch = GoogleSearch(API_KEY, SEARCH_ENGINE_ID)

    results = gsearch.search(query,
                             start_page=start_page,
                             pages = pages,
                             lang = lang)

    rparser = ResultParser(results);

    rparser.mostrar_resultados();

    if output_json:
        rparser.exportar_json(output_json);

    if download:
        file_type = download.split(",")

        urls = [results["link"] for results in results]

        downloader = FileDownloader("downloads")
        downloader.filtrar_descargar_archivos(urls, file_type)

if __name__ == "__main__":
    #Configuramos los argumentos de la línea de comandos
    parser = argparse.ArgumentParser(description="Esta herramienta permite realizar búsquedas en Google utilizando la API de Búsqueda Personalizada de Google.")
    parser.add_argument("-q", "--query", type=str, help="La consulta de búsqueda que se desea realizar")
    parser.add_argument("-c", "--configure", action="store_true", help="Configurar las credenciales de la API de Google Custom Search")
    parser.add_argument("--start-page", type=int, default=1, help="El número de la página inicial desde donde comenzar la búsqueda")
    parser.add_argument("--pages", type=int, default=1, help="El número de páginas de resultados que se desean obtener")
    parser.add_argument("--lang", type=str, default="lang_es", help="El idioma de los resultados de búsqueda en formato de código de idioma")
    parser.add_argument("--json", type=str, help="Exportar los resultados de búsqueda a un archivo JSON")
    parser.add_argument("--download", type=str, help="Especificar el tipo de archivo a descargar")

    args = parser.parse_args()


    main(query=args.query, configure=args.configure, start_page=args.start_page, pages=args.pages, lang=args.lang, output_json=args.json, download=args.download)