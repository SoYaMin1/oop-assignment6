"""3D shapes built on top of the abstract base class Shape3D."""

import math
import random
from abc import ABC, abstractmethod


class Shape3D(ABC):
    """Common interface of every 3D shape. Cannot be instantiated."""

    @abstractmethod
    def surface_area(self):
        """Return the surface area of the shape."""

    @abstractmethod
    def volume(self):
        """Return the volume of the shape."""


class Sphere(Shape3D):
    def __init__(self, radius):
        self.radius = radius

    def __str__(self):
        return f"r = {self.radius}"

    def surface_area(self):
        return 4 * math.pi * self.radius ** 2

    def volume(self):
        return 4 / 3 * math.pi * self.radius ** 3


class Cylinder(Shape3D):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def __str__(self):
        return f"r = {self.radius}, h = {self.height}"

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def volume(self):
        return math.pi * self.radius ** 2 * self.height


class Cube(Shape3D):
    def __init__(self, side):
        self.side = side

    def __str__(self):
        return f"a = {self.side}"

    def surface_area(self):
        return 6 * self.side ** 2

    def volume(self):
        return self.side ** 3


def random_shape():
    """Create one shape of a random type with random dimensions."""
    shape_class = random.choice([Sphere, Cylinder, Cube])
    if shape_class is Sphere:
        return Sphere(random.randint(1, 10))
    if shape_class is Cylinder:
        return Cylinder(random.randint(1, 10), random.randint(5, 20))
    return Cube(random.randint(1, 10))


def generate_shapes(count=10):
    """Return a list of `count` random Shape3D objects."""
    return [random_shape() for _ in range(count)]