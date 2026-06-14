import json
from rich.console import Console
from rich.table import Table

class ResultParser:

    def __init__(self, result):
        self.result = result

    
    def exportar_html(self, archivo):
        """
        Exporta los resultados de búsqueda a un archivo HTML.
        Args:
            archivo (str): El nombre del archivo HTML donde se guardarán los resultados.
        """
        pass

    def exportar_json(self, archivo_salida):
        """
        Exporta los resultados de búsqueda a un archivo CSV.
        Args:
            archivo (str): El nombre del archivo CSV donde se guardarán los resultados.
        """
        with open(archivo_salida, "w") as f:
            json.dump(self.result, f, ensure_ascii=False, indent=4)

    def mostrar_resultados(self):
        """
        Muestra los resultados de búsqueda en la consola.
        """
        console = Console()
        table = Table(title="Resultados de la búsqueda", show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim", width=5)
        table.add_column("Título", style="dim", width=50)
        table.add_column("Descripción", style="dim", width=100)
        table.add_column("URL", style="dim", width=100)

        for indice, item in enumerate(self.result):
            table.add_row(str(indice),item["title"], item["snippet"], item["link"])
            table.add_row("","","","")
            
        console.print(table)
