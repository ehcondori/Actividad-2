# Registro de Uso Responsable de Inteligencia Artificial

## 1. Herramienta Utilizada
* **Asistente de IA:** Gemini (Google)
* **Herramienta de diagramación:** PlantUML Web Server (`https://www.plantuml.com/`)

## 2. Interacciones, Prompts y Correcciones Aplicadas

### Interacción 1: Diseno de Diagramas UML (`docs/clases.puml` y `docs/secuencia.puml`)
* **Qué le pedí:** Generar código PlantUML para un diagrama de clases y un diagrama de secuencia de un componente de validación y persistencia JSON para la CCP v3 Bolivia aplicando los patrones *Strategy* y *Repository*, sin incluir datos sensibles.
* **Qué corregí de su resultado:**
  1. La IA había incluido métodos de conexión a SQLite y Pandas en el diagrama inicial; los eliminé y ajusté `RepositorioJsonCCP` para reflejar únicamente almacenamiento ligero en JSON mediante librería estándar (`pathlib` y `json`).
  2. En el diagrama de secuencia, la IA omitió el flujo alternativo (`alt`) cuando la validación falla; añadí la rama `else registro inválido` mostrando el lanzamiento de `ValueError` para que coincidiera exactamente con `ProcesadorCatalogoCCP.registrar_producto()`.

### Interacción 2: Generación de Código Base (`src/componente_ccp.py`)
* **Qué le pedí:** A partir de los diagramas PlantUML validados, generar la implementación en Python 3.12 con tipado estático (`typing`) y un bloque de prueba ejecutable.
* **Qué corregí de su resultado:**
  1. La IA nombró los métodos y clases en inglés (`ProductRepository`, `save_product`), lo cual rompía la coherencia con los diagramas en español; los renombré a `RepositorioProductos` y `guardar` siguiendo PEP 8.
  2. La IA usó `os.path` y `open()` sin especificar `encoding="utf-8"`, lo que causaba problemas con tildes y caracteres en español de Bolivia; lo refactoricé usando `pathlib.Path` con `encoding="utf-8"` y `ensure_ascii=False`.

### Interacción 3: Auditoría de Olores de Código (`docs/olores.md`)
* **Qué le pedí:** Revisar la primera versión del código en busca de *code smells* relacionados con cohesión, manejo de errores y legibilidad.
* **Qué corregí de su resultado:** La IA sugirió introducir un patrón *Singleton* para el repositorio JSON; descarté esa sugerencia porque acoplaría el estado global y dificultaría las pruebas con distintas rutas de archivo.
