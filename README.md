# Primer Componente OO: Orquestador y Validador CCP v3 Bolivia

Componente desarrollado para la **Actividad 2: Diseño Orientado a Objetos y Buenas Prácticas** (Maestría en Ingeniería de Software con Inteligencia Artificial - Posgrado UPEA).

## Descripción
Este módulo implementa el núcleo de validación y persistencia de registros de la **Clasificación Central de Productos (CCP Versión 3.0 - Bolivia)**. Permite validar códigos de 8 dígitos y descripciones comerciales mediante reglas intercambiables (Patrón **Strategy**) y almacenar los resultados de forma desacoplada en archivos JSON ligeros (Patrón **Repository**).

## Estructura del Repositorio
```text
cpc-v3-orquestador-ia/
├── src/
│   └── componente_ccp.py      # Código fuente (4 clases, patrones Strategy y Repository)
├── docs/
│   ├── glosario.md            # Glosario técnico en palabras propias y vínculos al proyecto
│   ├── recurso.md             # Análisis crítico de 3 videos de @jhondotdev
│   ├── clases.puml            # Diagrama de clases en PlantUML
│   ├── clases.png             # Imagen exportada desde PlantUML Web
│   ├── secuencia.puml         # Diagrama de secuencia en PlantUML
│   ├── secuencia.png          # Imagen exportada desde PlantUML Web
│   ├── justificacion.md       # Justificación arquitectónica de patrones aplicados
│   ├── olores.md              # Revisión de code smells y refactorizaciones
│   └── ia.md                  # Bitácora de uso responsable de IA y correcciones
└── README.md                  # Guía de ejecución y estructura
```

## Requisitos y Ejecución
* **Lenguaje:** Python 3.12+ (sin dependencias externas, solo librería estándar `abc`, `json`, `pathlib`, `typing`).
* **Ejecución del ejemplo mínimo:**
```bash
python src/componente_ccp.py
```

## Flujo Git Aplicado
1. Creación de rama propia: `git checkout -b feature/diseno-oo-componente-1`
2. Commits atómicos y descriptivos (mínimo 5 commits documentando diseño, código, refactorización y documentación).
3. Apertura de **Pull Request** hacia `main` para revisión e integración.
