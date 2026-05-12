"""
factory_transporte.py
Patron Factory Method: creacion centralizada de objetos
Practica Semana 4-5 - UNAP 2026-I
Curso: Lenguajes de Programacion Orientada a Objetos II
Docente: MG. Aldo Hernan Zanabria Galvez
"""

from abc import ABC, abstractmethod


# ── Interfaz abstracta ────────────────────────────────────────────────────────
class Transporte(ABC):
    """Contrato comun para todos los medios de transporte."""

    @abstractmethod
    def entregar(self) -> str:
        """Describe como se realiza la entrega."""
        ...

    @abstractmethod
    def costo_por_km(self) -> float:
        """Retorna el costo en soles por kilometro."""
        ...


# ── Implementaciones concretas ────────────────────────────────────────────────
class Camion(Transporte):
    def entregar(self):
        return "Entrega por carretera (24h)"

    def costo_por_km(self):
        return 2.5


class Barco(Transporte):
    def entregar(self):
        return "Entrega por mar (7 dias)"

    def costo_por_km(self):
        return 0.8


class Avion(Transporte):
    def entregar(self):
        return "Entrega aerea (12h)"

    def costo_por_km(self):
        return 8.0


class Drone(Transporte):
    def entregar(self):
        return "Entrega con dron (2h, <5km)"

    def costo_por_km(self):
        return 5.0


# ── Fabrica centralizada ──────────────────────────────────────────────────────
class TransporteFactory:
    """
    Factory Method: el cliente solicita un transporte por nombre
    sin conocer las clases concretas.
    """

    _tipos = {
        "camion": Camion,
        "barco":  Barco,
        "avion":  Avion,
        "drone":  Drone,
    }

    @classmethod
    def crear(cls, tipo: str) -> Transporte:
        clase = cls._tipos.get(tipo.lower())
        if not clase:
            raise ValueError(
                f"Tipo '{tipo}' desconocido. Opciones: {list(cls._tipos)}"
            )
        return clase()


# ── Demo ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    distancia_km = 500
    print(f"{'Medio':<30} {'Entrega':<35} {'Costo (S/)'}")
    print("-" * 75)
    for tipo in ["camion", "barco", "avion", "drone"]:
        t = TransporteFactory.crear(tipo)
        costo = t.costo_por_km() * distancia_km
        print(f"{tipo:<30} {t.entregar():<35} S/ {costo:.2f}")
