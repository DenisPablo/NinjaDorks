# NinjaDorks 🥷🔍

**NinjaDorks** es una potente herramienta en Python diseñada para automatizar e interactuar con la API de **Google Custom Search** para realizar búsquedas avanzadas (Google Dorking), estructurar los resultados en la terminal, exportar los datos a formato JSON y descargar archivos adjuntos de forma automática según su extensión.

Adicionalmente, cuenta con un módulo inteligente para realizar búsquedas locales interactivas dentro de los archivos descargados mediante expresiones regulares.

---

## 🚀 Características Principales

- **Integración con Google Custom Search**: Realiza consultas directas a la API de Google.
- **Configuración Interactiva**: Configura tus claves de API (`API_KEY` y `SEARCH_ENGINE_ID`) de manera sencilla desde la terminal.
- **Paginación e Idioma**: Controla la página inicial, el número de páginas de resultados y el idioma de búsqueda (`lang_es`, `lang_en`, etc.).
- **Visualización Elegante**: Los resultados se renderizan en una tabla estilizada de consola utilizando la biblioteca [rich](https://github.com/Textualize/rich).
- **Exportación en JSON**: Guarda los resultados de la búsqueda de forma local con la opción `--json`.
- **Descarga Automatizada de Archivos**: Filtra y descarga archivos (ej. `.pdf`, `.docx`, `.xlsx`) que se encuentren entre los enlaces de los resultados utilizando `--download`.
- **Módulo SmartSearch**: Permite buscar patrones con expresiones regulares dentro de cualquier directorio local de manera interactiva.

---

## 📁 Estructura del Proyecto

El proyecto está compuesto por los siguientes archivos principales:

- **[ninjadorks.py](file:///home/pablo/Documentos/Codigo/NinjaDorks/ninjadorks.py)**: El punto de entrada principal del script CLI. Configura argumentos, variables de entorno y orquesta las búsquedas y descargas.
- **[googlesearch.py](file:///home/pablo/Documentos/Codigo/NinjaDorks/googlesearch.py)**: Implementa la clase `GoogleSearch`, encargada de conectarse con la API de Google Custom Search y extraer títulos, enlaces y descripciones.
- **[result_parser.py](file:///home/pablo/Documentos/Codigo/NinjaDorks/result_parser.py)**: Procesa los resultados obtenidos para formatearlos como una tabla en la terminal o exportarlos a un archivo JSON.
- **[fileDownloader.py](file:///home/pablo/Documentos/Codigo/NinjaDorks/fileDownloader.py)**: Implementa la clase `FileDownloader` para gestionar la descarga selectiva de archivos.
- **[smartsearch.py](file:///home/pablo/Documentos/Codigo/NinjaDorks/smartsearch.py)**: Módulo independiente para buscar patrones de texto usando expresiones regulares (`regex`) en un directorio local.

---

## 🛠️ Instalación

1. Asegúrate de tener Python 3.8+ instalado.
2. Instala las dependencias necesarias ejecutando el siguiente comando:

```bash
pip install -r requirements.txt
```

> [!NOTE]
> Esto instalará dependencias clave como `requests` para las peticiones HTTP, `python-dotenv` para la gestión de las credenciales de entorno y `rich` para los gráficos y tablas en consola.

---

## ⚙️ Configuración Inicial

Antes de realizar búsquedas, necesitas configurar tus credenciales de Google Custom Search. Puedes hacerlo de manera interactiva ejecutando:

```bash
python ninjadorks.py -c
```

Este comando te solicitará tu **API Key** y **Search Engine ID (CX)** y las guardará en un archivo `.env` en la raíz del proyecto de forma automática.

---

## 📖 Guía de Uso

### 1. Búsquedas Básicas
Para realizar una búsqueda rápida y mostrar los resultados en la consola:
```bash
python ninjadorks.py -q "filetype:pdf 'manual de seguridad'"
```

### 2. Controlar la Paginación y el Idioma
Para buscar en páginas específicas y limitar la cantidad de resultados devueltos:
```bash
python ninjadorks.py -q "conceptos de hacking" --start-page 1 --pages 2 --lang lang_es
```

### 3. Exportar los Resultados a JSON
Para guardar los resultados formateados en un archivo de salida JSON:
```bash
python ninjadorks.py -q "hacking ético" --json resultados.json
```

### 4. Descargar Archivos Automáticamente
Puedes indicarle a NinjaDorks que descargue archivos adjuntos de extensiones específicas (separadas por comas) de los resultados encontrados:
```bash
python ninjadorks.py -q "intitle:index.of pdf" --download pdf
```
> Los archivos descargados se guardarán automáticamente en la carpeta `downloads/`.

### 5. SmartSearch (Búsquedas Locales por Expresiones Regulares)
Para buscar patrones dentro de archivos locales (por ejemplo, correos, IPs, o credenciales) de forma interactiva:
```bash
python smartsearch.py --dir_path ./downloads -r "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
```
*Este comando buscará correos electrónicos en todos los archivos del directorio `./downloads` tras confirmar interactivamente para cada archivo.*

---

## 🛡️ Licencia

Este proyecto está distribuido bajo la licencia MIT.