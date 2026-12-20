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

### Functions

- `random_shape()`: creates one shape of a random type
- `generate_shapes(count=10)`: returns a list of random shapes
- `print_shapes(shapes)`: prints the shapes to the console

Random integer dimensions: radius 1–10, height 5–20, side 1–10.

### `ShapeTableModel`

Inherits from `QAbstractTableModel`.

- `rowCount()`, `columnCount()`: table size
- `data()`: text and alignment of each cell
- `headerData()`: column names and row numbers
- `set_shapes(shapes)`: replaces the displayed shapes

### `MainWindow`

Contains the table and the **Generate new shapes** button.

- `generate()`: creates 10 new shapes, updates the table and prints them

## Sample input/output

**Input:** none, the shapes are generated randomly.

**Output:**

```
 #  Shape     Dimensions        Surface Area      Volume
 1  Cube      a = 1                     6.00        1.00
 2  Sphere    r = 7                   615.75     1436.76
 3  Sphere    r = 2                    50.27       33.51
 4  Sphere    r = 9                  1017.88     3053.63
 5  Sphere    r = 2                    50.27       33.51
 6  Cube      a = 3                    54.00       27.00
 7  Cylinder  r = 9, h = 18          1526.81     4580.44
 8  Cube      a = 10                  600.00     1000.00
 9  Cylinder  r = 8, h = 11           955.04     2211.68
10  Cube      a = 3                    54.00       27.00
```

## Screenshots

### Table

![Table](screenshots/table.png)
