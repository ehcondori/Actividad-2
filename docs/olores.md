# Revisión de Olores de Código (Code Smells) y Refactorización

A continuación se documentan tres olores de código detectados con apoyo de IA sobre la primera versión generada del componente y las refactorizaciones aplicadas antes de consolidar `src/componente_ccp.py`.

---

### Olor 1: Números Mágicos y Nombres Crípticos (*Magic Numbers & Unclear Naming*)
* **Identificación:** En la versión inicial, la validación verificaba `len(p.c) == 8` usando identificadores abreviados (`p`, `c`, `d`) y el número `8` incrustado sin contexto normativo.
* **Commit:** `refactor: reemplazar magic numbers y abreviaturas por constantes y nombres claros` *(reemplazar con el hash real de tu commit, ej. `a1b2c3d`)*

**Antes:**
```python
class Validador:
    def check(self, p):
        return len(p.c) == 8 and p.c.isdigit() and len(p.d) >= 3
```

**Después:**
```python
class ValidacionCodigoBase(EstrategiaValidacion):
    LONGITUD_CODIGO_CCP = 8

    def es_valido(self, producto: ProductoCCP) -> bool:
        tiene_longitud_exacta = len(producto.codigo) == self.LONGITUD_CODIGO_CCP
        es_numerico = producto.codigo.isdigit()
        tiene_descripcion = len(producto.descripcion) >= 3
        return tiene_longitud_exacta and es_numerico and tiene_descripcion
```
* **Por qué mejora la lectura:** Cualquier desarrollador entiende de inmediato que `8` corresponde a la longitud oficial de un código CCP y qué significa cada condición booleana sin tener que adivinar qué eran `p.c` o `p.d`.

---

### Olor 2: Método Largo con Responsabilidades Mezcladas (*Long Method / Feature Envy*)
* **Identificación:** El método `guardar` del repositorio hacía en un solo bloque la verificación de existencia del archivo, la lectura del JSON, la conversión manual de atributos del producto a diccionario y la escritura en disco.
* **Commit:** `refactor: extraer serializacion en ProductoCCP y metodos privados en RepositorioJsonCCP` *(reemplazar con el hash real de tu commit)*

**Antes:**
```python
def guardar(self, producto):
    if not os.path.exists(self.ruta):
        with open(self.ruta, "w") as f:
            f.write("[]")
    with open(self.ruta, "r") as f:
        data = json.load(f)
    data.append({"codigo": producto.codigo, "descripcion": producto.descripcion, "tipo": producto.tipo_registro})
    with open(self.ruta, "w") as f:
        json.dump(data, f)
```

**Después:**
```python
def guardar(self, producto: ProductoCCP) -> None:
    registros = self._leer_crudo()
    registros.append(producto.a_diccionario())
    self._ruta.write_text(
        json.dumps(registros, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
```
* **Por qué mejora la lectura:** Cada clase asume su responsabilidad (`ProductoCCP` sabe cómo serializarse con `a_diccionario()` y `RepositorioJsonCCP` delega la lectura en `_leer_crudo()`), reduciendo el método `guardar` a cuatro líneas limpias y legibles.

---

### Olor 3: Manejo Silencioso de Errores (*Silent Failure / Return None on Error*)
* **Identificación:** Cuando un producto no pasaba la validación, la primera versión simplemente retornaba `False` o `None` sin informar el motivo, haciendo imposible distinguir si el fallo fue por longitud de código o por descripción vacía.
* **Commit:** `refactor: lanzar ValueError explicito al rechazar productos invalidos` *(reemplazar con el hash real de tu commit)*

**Antes:**
```python
def registrar_producto(self, producto):
    if self._estrategia.es_valido(producto):
        self._repositorio.guardar(producto)
        return producto
    return None
```

**Después:**
```python
def registrar_producto(self, producto: ProductoCCP) -> Optional[ProductoCCP]:
    if not self._estrategia.es_valido(producto):
        raise ValueError(
            f"Registro rechazado por validación: código='{producto.codigo}'"
        )
    self._repositorio.guardar(producto)
    return producto
```
* **Por qué mejora la lectura:** Hace explícito el contrato del método: o bien persiste y devuelve un `ProductoCCP` válido, o bien interrumpe el flujo con una excepción clara que facilita la depuración.
