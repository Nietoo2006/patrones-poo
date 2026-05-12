"""
builder_fastfood.py
Patron Builder: construccion paso a paso de objetos complejos
Practica Semana 4-5 - UNAP 2026-I
Curso: Lenguajes de Programacion Orientada a Objetos II
Docente: MG. Aldo Hernan Zanabria Galvez
"""

from dataclasses import dataclass, field
from typing import List


# ── Producto final ────────────────────────────────────────────────────────────
@dataclass
class ComboFastFood:
    """Representa el combo armado con sus componentes y precio."""

    hamburguesa: str       = "Sin hamburguesa"
    bebida:      str       = "Sin bebida"
    papas:       str       = "Sin papas"
    extras:      List[str] = field(default_factory=list)
    tamanio:     str       = "Mediano"
    precio:      float     = 0.0

    def mostrar(self):
        print("\n+--------------------------------+")
        print("|       COMBO FAST FOOD          |")
        print("+--------------------------------+")
        print(f"| Tamanio:     {self.tamanio:<19}|")
        print(f"| Hamburguesa: {self.hamburguesa:<19}|")
        print(f"| Bebida:      {self.bebida:<19}|")
        print(f"| Papas:       {self.papas:<19}|")
        if self.extras:
            print("| Extras:                        |")
            for e in self.extras:
                print(f"|   + {e:<27}|")
        print(f"| Precio:      S/ {self.precio:<16.2f}|")
        print("+--------------------------------+")


# ── Builder ───────────────────────────────────────────────────────────────────
class ComboBuilder:
    """
    Construye un ComboFastFood paso a paso usando method chaining.
    Cada metodo retorna self para encadenar llamadas.
    """

    def __init__(self):
        self._combo = ComboFastFood()

    def tamanio(self, t: str):
        precios_base = {"pequeno": 18.0, "mediano": 24.0, "grande": 30.0}
        self._combo.tamanio = t.capitalize()
        self._combo.precio = precios_base.get(t.lower(), 24.0)
        return self

    def hamburguesa(self, tipo: str, precio_extra: float = 0):
        self._combo.hamburguesa = tipo
        self._combo.precio += precio_extra
        return self

    def bebida(self, tipo: str, precio_extra: float = 0):
        self._combo.bebida = tipo
        self._combo.precio += precio_extra
        return self

    def papas(self, tipo: str, precio_extra: float = 0):
        self._combo.papas = tipo
        self._combo.precio += precio_extra
        return self

    def agregar_extra(self, extra: str, precio: float = 3.0):
        self._combo.extras.append(extra)
        self._combo.precio += precio
        return self

    def build(self) -> ComboFastFood:
        """Retorna el objeto ComboFastFood construido."""
        return self._combo


# ── Director ──────────────────────────────────────────────────────────────────
class Director:
    """
    Define recetas predefinidas usando el Builder.
    Separa la logica de construccion de la representacion.
    """

    @staticmethod
    def combo_clasico() -> ComboFastFood:
        return (ComboBuilder()
                .tamanio("mediano")
                .hamburguesa("Clasica")
                .bebida("Coca-Cola")
                .papas("Normales")
                .build())

    @staticmethod
    def combo_premium() -> ComboFastFood:
        return (ComboBuilder()
                .tamanio("grande")
                .hamburguesa("BBQ Doble", 5.0)
                .bebida("Limonada", 2.0)
                .papas("con Queso", 3.0)
                .agregar_extra("Helado", 4.0)
                .build())

    @staticmethod
    def combo_vegano() -> ComboFastFood:
        return (ComboBuilder()
                .tamanio("pequeno")
                .hamburguesa("Vegana", 2.0)
                .bebida("Agua mineral")
                .papas("al horno")
                .build())


# ── Demo ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== COMBO CLASICO ===")
    Director.combo_clasico().mostrar()

    print("\n=== COMBO PREMIUM ===")
    Director.combo_premium().mostrar()

    print("\n=== COMBO VEGANO ===")
    Director.combo_vegano().mostrar()

    print("\n=== COMBO PERSONALIZADO ===")
    (ComboBuilder()
     .tamanio("grande")
     .hamburguesa("Triple Carne", 8.0)
     .bebida("Milkshake", 4.0)
     .papas("Fritas grandes", 2.0)
     .agregar_extra("Nuggets x6", 5.0)
     .agregar_extra("Salsa BBQ", 1.0)
     .build()
     ).mostrar()
