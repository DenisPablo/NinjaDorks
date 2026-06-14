import os
import re
import argparse

class SmartSeach:
    def __init__(self, dir_path):
        self.dir_path = dir_path
        self.files = self.read_files()

    def read_files(self):
        """ 
        Esta función permite leer el contenido de un archivo.
        """

        files = {}

        for archivo in os.listdir(self.dir_path):
            file_path = os.path.join(self.dir_path, archivo)
            
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    files[archivo] = file.read()
            except Exception as e:
                print(f"Error al leer el archivo {archivo}: {e}")
        
        return files
    
    def regex_search(self, regex):
        """
        Esta función permite buscar un patrón en el contenido de los archivos.
        """
        coincidencias = {}
        
        # Iteramos sobre los archivos
        for file, text in self.files.items():
            respuesta = ""

            while respuesta not in ["y", "yes" , "no", "n"]:
                respuesta = input(f"¿Deseas buscar el patrón en el archivo {file} tiene una longitud de {len(text)} ?")
                if respuesta in ("n", "no"):
                    continue
                else:
                    matches = re.findall(regex, text, re.IGNORECASE)

                    if not matches == []:
                        coincidencias[file] = matches
        
        return coincidencias

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Esta herramienta permite realizar búsquedas en archivos utilizando expresiones regulares.")
    parser.add_argument("--dir_path", help="Directorio con los archivos a buscar", required=True)
    parser.add_argument("-r", "--regex", help="Expresión regular a buscar", required=True)

    args = parser.parse_args()

    if args.regex:
        searcher = SmartSeach(args.dir_path)
        coincidencias = searcher.regex_search(args.regex)
        print(coincidencias)