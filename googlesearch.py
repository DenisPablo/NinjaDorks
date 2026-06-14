import requests

class GoogleSearch:
    def __init__(self, API_KEY, SEARCH_ENGINE_ID):
        """
            Inicializa el objeto GoogleSearch con la clave de API y el ID del motor de búsqueda proporcionados.

            API_KEY (str): La clave de API para acceder a la API de Búsqueda Personalizada de Google.
            SEARCH_ENGINE_ID (str): El identificador único para el motor de búsqueda personalizado.
        """

        self.API_KEY = API_KEY
        self.SEARCH_ENGINE_ID = SEARCH_ENGINE_ID


    def search(self, query, start_page=1, pages=1, lang="lang_es"):
        """
        Realiza una búsqueda en Google utilizando la API de búsqueda personalizada.
        Args:
            query (str): La consulta de búsqueda que se desea realizar.
            start_page (int, opcional): El número de la página inicial desde donde comenzar la búsqueda. 
                Por defecto es 1.
            pages (int, opcional): El número de páginas de resultados que se desean obtener. 
                Por defecto es 1.
            lang (str, opcional): El idioma de los resultados de búsqueda en formato de código de idioma 
                (por ejemplo, "lang_es" para español). Por defecto es "lang_es".
        Returns:
            list: Una lista con los resultados personalizados obtenidos de la búsqueda.
        Raises:
            Exception: Si ocurre un error en la petición HTTP o en el procesamiento de los resultados.
        Nota:
            Este método utiliza la API de Google Custom Search, por lo que es necesario configurar 
            `self.API_KEY` y `self.SEARCH_ENGINE_ID` con las credenciales correspondientes.
        """
        
        final_results = []
        result_per_page = 10
        
        for page in range(pages):

            start_index = (start_page - 1) * result_per_page + 1 + (page * result_per_page)

            url = f"https://www.googleapis.com/customsearch/v1?key={self.API_KEY}&cx={self.SEARCH_ENGINE_ID}&q={query}&start={start_index}&lr={lang}"

            response = requests.get(url)

            if response.status_code == 200:

                if response is None:  # Verifica si hay resultados
                    print(f"Advertencia: No se encontraron resultados en la página {page + 1}. Deteniendo búsqueda.")
                    break  # Detiene la búsqueda si ya no hay más resultados

                response = requests.get(url).json()
                results = response.get("items")
                cresult = self.custom_results(results)
                final_results.extend(cresult)
            else:    
                print("Error en la petición")
                break           

        return final_results

    def custom_results(self, results):
        """
        Procesa una lista de resultados y devuelve una lista personalizada con 
        información específica de cada resultado.

        Args:
            results (list): Una lista de diccionarios, donde cada diccionario 
            representa un resultado con posibles claves como "title", "link" y "snippet".

        Returns:
            list: Una lista de diccionarios personalizados, donde cada diccionario 
            contiene las claves "title", "link" y "snippet" extraídas de los resultados originales.
        """
        custom_results = []
        for r in results:
            custom_result = {
                "title": r.get("title"),
                "link": r.get("link"),
                "snippet": r.get("snippet")
            }
            custom_results.append(custom_result)
        return custom_results