# Semana 4 y 5 – Patrones Creacionales

**Universidad Nacional del Altiplano – Ingeniería de Sistemas**  
**Curso:** Lenguajes de Programación Orientada a Objetos II  
**Docente:** MG. Aldo Hernán Zanabria Gálvez  
**Periodo:** 2026-I

---

## Patrones implementados

| Archivo | Patrón | Lenguaje |
|---|---|---|
| `singleton.cpp` | Singleton | C++ |
| `factory_transporte.py` | Factory Method | Python |
| `builder_fastfood.py` | Builder | Python |

---

## Cómo ejecutar

### Singleton (C++)
```bash
g++ -std=c++11 -o singleton singleton.cpp
./singleton
```

### Factory (Python)
```bash
python factory_transporte.py
```

### Builder (Python)
```bash
python builder_fastfood.py
```

---

## Descripción de cada patrón

### Singleton
Garantiza que la clase `Config` tenga una única instancia en todo el programa.
Se comprueba que `cfg1 == cfg2` apuntan al mismo objeto.

### Factory Method
La clase `TransporteFactory` centraliza la creación de objetos (`Camion`, `Barco`, `Avion`, `Drone`) sin que el cliente conozca las clases concretas.

### Builder
`ComboBuilder` construye un `ComboFastFood` paso a paso con method chaining.
El `Director` define combos predefinidos (clásico, premium, vegano).

---

## Trabajo de Investigación

- **Django ORM y Factory:** `load_backend()` y `QuerySet.create()` actúan como fábricas.
- **Spring Boot y Singleton:** Los `@Bean` son Singleton por defecto en el contenedor IoC.
- **Builder en UI:** Tkinter usa construcción imperativa; Qt usa Layout Managers como Builders formales.
