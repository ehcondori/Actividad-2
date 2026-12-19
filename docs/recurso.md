# Recurso Complementario: Análisis Crítico de Videos (@jhondotdev)

> Nota metodológica: Conforme a la guía de estudio, los videos del canal @jhondotdev se emplean únicamente como apoyo introductorio y se contrastan con la bibliografía formal de la unidad (Clean Code de Robert C. Martin y Design Patterns de Gamma et al. - GoF).

---

### Video 1: YAGNI (You Aren't Gonna Need It)
- Enlace específico del video: https://www.tiktok.com/@jhondotdev/video/7709152039602982151
- Qué explica: Aborda el principio YAGNI, enfocado en no implementar funcionalidades, abstracciones o capas de código especulativas hasta que exista una necesidad real confirmada.
- Idea útil que me llevo: Evitar sobreingeniería en la primera versión del componente CCP v3 (por ejemplo, no crear adaptadores para SQLite o colas distribuidas antes de validar el flujo JSON).
- Matiz o duda contrastado con las lecturas: En el formato breve puede sonar a omitir cualquier diseño previo; contrastando con Design Patterns (GoF) y prácticas de arquitectura, YAGNI no justifica ignorar límites claros (como RepositorioProductos), sino posponer variantes no requeridas.

---

### Video 2: DRY (Don't Repeat Yourself)
- Enlace específico del video: https://www.tiktok.com/@jhondotdev/video/7709151893452311816
- Qué explica: Trata el principio DRY, centrado en evitar la duplicación de conocimiento, reglas de validación o lógica repetida en múltiples puntos del sistema.
- Idea útil que me llevo: Centralizar la serialización y las reglas de validación en ProductoCCP y EstrategiaValidacion para no repetir comprobaciones en cada llamada de registro.
- Matiz o duda contrastado con las lecturas: Confundir DRY con eliminar toda similitud textual puede llevar a acoplamientos forzados; según Clean Code y The Pragmatic Programmer, dos fragmentos que solo coinciden por casualidad no deben unificarse si evolucionan por motivos distintos.

---

### Video 3: KISS (Keep It Simple, Stupid)
- Enlace específico del video: https://www.tiktok.com/@jhondotdev/video/7709151708923874567
- Qué explica: Explica el principio KISS, promoviendo soluciones directas, legibles y fáciles de mantener frente a estructuras innecesariamente complejas.
- Idea útil que me llevo: Mantener RepositorioJsonCCP con librería estándar (pathlib, json) y métodos acotados en lugar de introducir frameworks pesados para un catálogo ligero.
- Matiz o duda contrastado con las lecturas: Simplificar en exceso no debe sacrificar contratos ni manejo explícito de errores; contrastando con Clean Code, la simplicidad efectiva conserva la separación de responsabilidades y excepciones claras.
