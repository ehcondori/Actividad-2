# Glosario de Diseño Orientado a Objetos y Código Limpio

## 1. Principios de Diseño
* **Cohesión:** Grado en que los elementos internos de una clase o módulo pertenecen juntos y trabajan hacia un mismo propósito.
* **Acoplamiento:** Nivel de dependencia directa entre dos módulos; mientras menor sea, más fácil resulta modificar uno sin romper el otro.
* **Responsabilidad Única (SRP):** Principio que indica que una clase debe encargarse de una sola tarea y tener un único motivo para cambiar.
* **Abierto/Cerrado (OCP):** El software debe permitir agregar nuevas funcionalidades extendiendo el código, sin necesidad de modificar el código que ya funciona.
* **Sustitución de Liskov (LSP):** Cualquier clase hija debe poder reemplazar a su clase padre sin alterar el comportamiento esperado del programa.
* **Segregación de Interfaces (ISP):** Es mejor tener varias interfaces pequeñas y específicas que una interfaz gigante que obligue a implementar métodos innecesarios.
* **Inversión de Dependencias (DIP):** Las clases de alto nivel no deben depender de detalles concretos de bajo nivel, sino de abstracciones o contratos.

## 2. Patrones de Diseño
* **Strategy:** Permite encapsular una familia de algoritmos o reglas intercambiables para elegir cuál usar en tiempo de ejecución sin llenar el código de condicionales.
* **Observer:** Define un mecanismo de suscripción para que varios objetos reciban notificaciones automáticas cuando otro objeto cambia de estado.
* **Factory Method:** Delega la creación de objetos a un método o subclase especializada para no acoplar el código al constructor concreto.
* **Adapter:** Actúa como un traductor entre dos interfaces incompatibles para que puedan trabajar juntas sin modificar su código original.
* **Decorator:** Añade responsabilidades o comportamientos extra a un objeto de forma dinámica envolviéndolo, sin usar herencia rígida.
* **Repository:** Crea una capa intermedia que oculta cómo se guardan o leen los datos (JSON, SQL, API) entregando objetos limpios al dominio.

## 3. Hábitos de Código Limpio
* **Nombres que revelan la intención:** Elegir identificadores claros que expliquen qué hace una variable, función o clase sin necesidad de leer toda su implementación.
* **Funciones pequeñas:** Escribir funciones cortas que hagan una sola cosa bien hecha y mantengan un único nivel de abstracción.
* **Manejo claro de errores:** Lanzar y capturar excepciones específicas con mensajes útiles en lugar de devolver códigos ambiguos o silenciar fallos.
* **Comentarios que explican el porqué:** Evitar comentarios obvios sobre qué hace el código y usarlos solo para justificar decisiones de negocio o restricciones técnicas.
* **Convenciones de nomenclatura:**
  * `camelCase`: Primera palabra en minúscula y siguientes capitalizadas (`calcularTotal`).
  * `PascalCase`: Todas las palabras comienzan con mayúscula (`ProductoCCP`).
  * `snake_case`: Palabras en minúscula separadas por guion bajo (`registrar_producto`).
  * `UPPER_SNAKE_CASE`: Todo en mayúsculas con guion bajo para constantes (`LONGITUD_CODIGO_CCP`).
  * `kebab-case`: Palabras en minúscula separadas por guion medio (`cpc-v3-orquestador-ia`).

## 4. Programación Orientada a Objetos (POO)
* **POO:** Paradigma de programación que organiza el software alrededor de objetos que combinan datos y comportamiento.
* **Clase:** Molde o plantilla que define las propiedades y acciones que tendrán sus objetos.
* **Atributo:** Variable interna que almacena el estado o las características de un objeto.
* **Método:** Función definida dentro de una clase que describe una acción o comportamiento del objeto.
* **Constructor:** Método especial que se ejecuta automáticamente al crear un objeto para inicializar sus atributos (`__init__` en Python).
* **Destructor:** Método invocado cuando un objeto va a ser eliminado de memoria para liberar recursos (`__del__` en Python).
* **Objeto (instancia de una clase):** Ejemplar concreto creado en memoria a partir de una clase con valores propios.
* **Abstracción:** Simplificar un problema complejo modelando solo los atributos y comportamientos esenciales e ignorando detalles irrelevantes.
* **Encapsulamiento:** Proteger los datos internos de un objeto restringiendo el acceso directo y exponiendo solo métodos controlados.
* **Herencia:** Mecanismo mediante el cual una clase adquiere atributos y métodos de otra clase base para reutilizar o especializar comportamiento.
* **Polimorfismo:** Capacidad de distintos objetos de responder de manera propia a un mismo mensaje o método común.

---

## 5. Convenciones de Nomenclatura en Python (Lenguaje del Proyecto)
Siguiendo el estándar oficial **PEP 8** utilizado en `src/componente_ccp.py`:
* **Clases:** `PascalCase` (ejemplo: `ProductoCCP`, `RepositorioJsonCCP`).
* **Funciones y métodos:** `snake_case` (ejemplo: `registrar_producto`, `listar_todos`).
* **Variables y atributos:** `snake_case` (ejemplo: `ruta_salida`, `tipo_registro`).
* **Constantes:** `UPPER_SNAKE_CASE` (ejemplo: `LONGITUD_CODIGO_CCP`).

## 6. Vínculos Directos con el Proyecto (`cpc-v3-orquestador-ia`)
1. **Patrón Strategy (`EstrategiaValidacion`):** Aparece en la validación de productos de la CCP v3 Bolivia para separar la validación estándar de 8 dígitos de futuras reglas específicas para productos agropecuarios (CPAB) o servicios.
2. **Patrón Repository (`RepositorioJsonCCP`):** Aparece al aislar la lectura y escritura del archivo JSON ligero, evitando que el procesador del catálogo dependa de rutas o librerías de archivos.
3. **Principio Abierto/Cerrado (OCP):** Se aplica en `ProcesadorCatalogoCCP`, ya que incorporar una nueva regla de auditoría de códigos residuales (`999`) solo exige crear una nueva subclase de `EstrategiaValidacion` sin editar el orquestador.
4. **Patrón Observer (no aplicado en este componente):** No aparece en esta primera etapa porque el procesamiento del catálogo es secuencial por lotes y no requiere notificar eventos en tiempo real a múltiples vistas simultáneas.
