"""Entry point: shows 10 random 3D shapes in a PyQt5 table."""

import sys

from PyQt5.QtWidgets import (
    QApplication, QHeaderView, QMainWindow, QPushButton,
    QTableView, QVBoxLayout, QWidget,
)

from shapes import generate_shapes
from table_model import ShapeTableModel


def print_shapes(shapes):
    """Print the same information to the console."""
    print(f"{'#':>2}  {'Shape':<10}{'Dimensions':<16}"
          f"{'Surface Area':>14}{'Volume':>12}")
    for number, shape in enumerate(shapes, start=1):
        print(f"{number:>2}  {type(shape).__name__:<10}{str(shape):<16}"
              f"{shape.surface_area():>14.2f}{shape.volume():>12.2f}")
    print()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Abstraction: 3D Shapes")
        self.resize(620, 430)

        self.model = ShapeTableModel()
        self.table = QTableView()
        self.table.setModel(self.model)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.button = QPushButton("Generate new shapes")
        self.button.clicked.connect(self.generate)

        layout = QVBoxLayout()
        layout.addWidget(self.table)
        layout.addWidget(self.button)
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.generate()

    def generate(self):
        """Create 10 random shapes and show them in the table."""
        shapes = generate_shapes(10)
        self.model.set_shapes(shapes)
        print_shapes(shapes)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())