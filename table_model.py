"""Qt table model that displays a list of Shape3D objects."""

from PyQt5.QtCore import QAbstractTableModel, QModelIndex, Qt


class ShapeTableModel(QAbstractTableModel):
    HEADERS = ["Shape", "Dimensions", "Surface Area", "Volume"]

    def __init__(self, shapes=None):
        super().__init__()
        self.shapes = shapes or []

    def rowCount(self, parent=QModelIndex()):
        return len(self.shapes)

    def columnCount(self, parent=QModelIndex()):
        return len(self.HEADERS)

    def data(self, index, role=Qt.DisplayRole):
        column = index.column()

        if role == Qt.DisplayRole:
            shape = self.shapes[index.row()]
            # Polymorphism: the same calls work for any Shape3D subclass.
            if column == 0:
                return type(shape).__name__
            if column == 1:
                return str(shape)
            if column == 2:
                return f"{shape.surface_area():.2f}"
            if column == 3:
                return f"{shape.volume():.2f}"

        if role == Qt.TextAlignmentRole and column >= 2:
            return int(Qt.AlignRight | Qt.AlignVCenter)

        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                return self.HEADERS[section]
            return section + 1
        return None

    def set_shapes(self, shapes):
        """Replace all rows and tell the view to redraw itself."""
        self.beginResetModel()
        self.shapes = shapes
        self.endResetModel()