# Abstraction in 3D Shape Modeling

A PyQt5 application that generates 10 random 3D shapes and shows their surface
area and volume in a table. It demonstrates **abstraction** (the abstract base
class `Shape3D`) and **polymorphism** (the table works with any shape through
the same two methods).

## How to run

```
py -m venv venv
venv\Scripts\activate
py -m pip install -r requirements.txt
py main.py
```

## Project structure

| File | Purpose |
|---|---|
| `shapes.py` | Abstract class, shape classes, random generation |
| `table_model.py` | Table model for `QTableView` |
| `main.py` | Main window and console output |

## Classes and methods

### `Shape3D` (abstract)

Inherits from `ABC` and cannot be instantiated. Every subclass must implement:

- `surface_area()`: returns the surface area
- `volume()`: returns the volume

### Subclasses

| Class | Constructor | Surface area | Volume |
|---|---|---|---|
| `Sphere` | `Sphere(radius)` | 4πr² | (4/3)πr³ |
| `Cylinder` | `Cylinder(radius, height)` | 2πr(r + h) |