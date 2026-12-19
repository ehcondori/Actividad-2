"""
Primer Componente OO: Validador y Repositorio de Productos CCP v3 Bolivia.
Aplica los patrones Strategy (reglas de validación extensibles) y Repository
(persistencia desacoplada en JSON).
"""

from abc import ABC, abstractmethod
import json
from pathlib import Path
from typing import Dict, List, Optional


class ProductoCCP:
    """Entidad de dominio que representa un registro de la CCP v3 Bolivia."""

    def __init__(self, codigo: str, descripcion: str, tipo_registro: str) -> None:
        self.codigo = codigo.strip()
        self.descripcion = descripcion.strip()
        self.tipo_registro = tipo_registro.strip().lower()

    def a_diccionario(self) -> Dict[str, str]:
        """Serializa la entidad a un diccionario estándar para persistencia JSON."""
        return {
            "codigo": self.codigo,
            "descripcion": self.descripcion,
            "tipo_registro": self.tipo_registro,
        }


class EstrategiaValidacion(ABC):
    """Interfaz base (Patrón Strategy) para reglas de validación de productos."""

    @abstractmethod
    def es_valido(self, producto: ProductoCCP) -> bool:
        """Evalúa si un ProductoCCP cumple con la regla específica."""


class ValidacionCodigoBase(EstrategiaValidacion):
    """Estrategia concreta: valida códigos numéricos de 8 dígitos y descripción."""

    LONGITUD_CODIGO_CCP = 8

    def es_valido(self, producto: ProductoCCP) -> bool:
        tiene_longitud_exacta = len(producto.codigo) == self.LONGITUD_CODIGO_CCP
        es_numerico = producto.codigo.isdigit()
        tiene_descripcion = len(producto.descripcion) >= 3
        return tiene_longitud_exacta and es_numerico and tiene_descripcion


class RepositorioProductos(ABC):
    """Contrato (Patrón Repository) para desacoplar el almacenamiento de datos."""

    @abstractmethod
    def guardar(self, producto: ProductoCCP) -> None:
        """Persiste un producto válido."""

    @abstractmethod
    def listar_todos(self) -> List[ProductoCCP]:
        """Recupera todos los productos almacenados."""


class RepositorioJsonCCP(RepositorioProductos):
    """Implementación concreta del repositorio sobre archivo JSON ligero."""

    def __init__(self, ruta_archivo: str) -> None:
        self._ruta = Path(ruta_archivo)
        self._asegurar_archivo()

    def _asegurar_archivo(self) -> None:
        if not self._ruta.exists():
            self._ruta.write_text("[]", encoding="utf-8")

    def guardar(self, producto: ProductoCCP) -> None:
        registros = self._leer_crudo()
        registros.append(producto.a_diccionario())
        self._ruta.write_text(
            json.dumps(registros, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def listar_todos(self) -> List[ProductoCCP]:
        registros = self._leer_crudo()
        return [
            ProductoCCP(
                codigo=item["codigo"],
                descripcion=item["descripcion"],
                tipo_registro=item["tipo_registro"],
            )
            for item in registros
        ]

    def _leer_crudo(self) -> List[Dict[str, str]]:
        contenido = self._ruta.read_text(encoding="utf-8")
        return json.loads(contenido)


class ProcesadorCatalogoCCP:
    """Orquestador del caso de uso: valida mediante Strategy y persiste con Repository."""

    def __init__(
        self,
        estrategia: EstrategiaValidacion,
        repositorio: RepositorioProductos,
    ) -> None:
        self._estrategia = estrategia
        self._repositorio = repositorio

    def cambiar_estrategia(self, nueva_estrategia: EstrategiaValidacion) -> None:
        """Permite intercambiar la regla de validación en tiempo de ejecución."""
        self._estrategia = nueva_estrategia

    def registrar_producto(self, producto: ProductoCCP) -> Optional[ProductoCCP]:
        """Valida el producto; si cumple la regla lo guarda y lo retorna."""
        if not self._estrategia.es_valido(producto):
            raise ValueError(
                f"Registro rechazado por validación: código='{producto.codigo}'"
            )
        self._repositorio.guardar(producto)
        return producto


if __name__ == "__main__":
    # Ejemplo mínimo de ejecución del componente
    ruta_salida = Path("catalogo_ccp_demo.json")
    if ruta_salida.exists():
        ruta_salida.unlink()

    estrategia_base = ValidacionCodigoBase()
    repositorio_json = RepositorioJsonCCP(str(ruta_salida))
    procesador = ProcesadorCatalogoCCP(estrategia_base, repositorio_json)

    muestras = [
        ProductoCCP("01316010", "Mandarina criolla fresca", "base"),
        ProductoCCP("01319020", "Palta variedad Hass", "acepcion"),
    ]

    for muestra in muestras:
        procesador.registrar_producto(muestra)

    guardados = repositorio_json.listar_todos()
    print(f"Total de productos registrados en JSON: {len(guardados)}")
    for item in guardados:
        print(f" -> [{item.codigo}] {item.descripcion} ({item.tipo_registro})")
