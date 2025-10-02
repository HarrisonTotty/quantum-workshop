"""
Functions used in defining atom placements.
"""

from bloqade.analog.atom_arrangement import ListOfLocations
import matplotlib
from matplotlib import pyplot


STICK_FIGURE = ListOfLocations(
    [
        (0, 0),
        (0, 40),
        (4, 36),
        (4, 4),
        (8, 8),
        (8, 32),
        (8, 44),
        (8, 48),
        (8, 52),
        (12, 12),
        (12, 28),
        (12, 40),
        (12, 56),
        (16, 16),
        (16, 20),
        (16, 24),
        (16, 28),
        (16, 32),
        (16, 36),
        (16, 40),
        (16, 56),
        (20, 12),
        (20, 28),
        (20, 40),
        (20, 56),
        (24, 8),
        (24, 32),
        (24, 44),
        (24, 48),
        (24, 52),
        (28, 36),
        (28, 4),
        (32, 0),
        (32, 40),
    ]
)


class AtomCanvas:
    """
    An interative canvas for drawing atom configurations.
    """

    coordinates: list = []
    show_radii: bool

    def __init__(self, show_radii: bool = False) -> None:
        """
        Creates a new `AtomCanvas`.
        """
        self.show_radii = show_radii
        matplotlib.use("ipympl")
        self.figure = pyplot.figure("Atom Canvas", figsize=(5, 5))
        self._ax = self.figure.add_subplot(111)
        self._ax.set_xlabel("x (µm)")
        self._ax.set_ylabel("y (µm)")
        self._ax.set_title("Atom Positions")
        self._ax.set_xlim(0, 75)
        self._ax.set_ylim(0, 76)
        self._ax.set_aspect("equal")
        self.figure.canvas.mpl_connect("button_press_event", self._handle_mouse_press)
        self.figure.show()

    def clear(self) -> None:
        self.coordinates = []
        self.redraw()

    def show(self) -> None:
        """
        Shows the canvas.
        """
        self.figure.show()

    def _handle_mouse_press(self, event) -> None:
        """
        Handles the mouse press event.
        """
        if len(self.coordinates) >= 256:
            return
        x = round(event.xdata)
        if x % 4 <= 2:
            x = int((x // 4) * 4)
        else:
            x = int((x // 4) * 4) + 4
        y = round(event.ydata)
        if y % 4 <= 2:
            y = int((y // 4) * 4)
        else:
            y = int((y // 4) * 4) + 4
        if (x, y) in self.coordinates:
            return
        self.coordinates.append((x, y))
        if self.show_radii:
            self._ax.scatter([x], [y], c="b", s=800, lw=0)
            self._ax.scatter([x], [y], s=1600, facecolors="none", edgecolors="purple")
            self._ax.scatter([x], [y], s=3200, facecolors="none", edgecolors="red")
        else:
            self._ax.scatter([x], [y], c="b", s=16, lw=0)
        self._ax.set_title(f"Atom Positions ({len(self.coordinates)}/256)")
        pyplot.draw()

    def redraw(self) -> None:
        """
        Redraws the coordinates in the drawing.
        """
        self._ax.clear()
        self._ax.set_xlabel("x (µm)")
        self._ax.set_ylabel("y (µm)")
        self._ax.set_title(f"Atom Positions ({len(self.coordinates)}/256)")
        self._ax.set_xlim(0, 75)
        self._ax.set_ylim(0, 76)
        self._ax.set_aspect("equal")
        for x, y in self.coordinates:
            if self.show_radii:
                self._ax.scatter([x], [y], c="b", s=800, lw=0)
                self._ax.scatter(
                    [x], [y], s=1600, facecolors="none", edgecolors="purple"
                )
                self._ax.scatter([x], [y], s=3200, facecolors="none", edgecolors="red")
            else:
                self._ax.scatter([x], [y], c="b", s=16, lw=0)
        pyplot.draw()

    def adjust_coordinates(self) -> None:
        """
        Adjusts the coordinates of the drawing so that it can be run on Aquila.
        """
        if len(self.coordinates) <= 1:
            return
        new_coordinates = []
        for y in range(0, 77, 4):
            xs = sorted([cx for cx, cy in self.coordinates if cy == y])
            if len(xs) == 0:
                continue
            new_coordinates.append((xs[0], y))
            if len(xs) == 1:
                continue
            cumadd = 0
            for i, x in enumerate(xs, 1):
                dx = x - xs[i - 1]
                if dx < 4:
                    cumadd += 4 - dx
                nx = x + cumadd
                if nx > 75:
                    raise RuntimeError(
                        "Your atoms go beyond the maximum x value when adjusted!"
                    )
                new_coordinates.append((x + cumadd, y))
        self.coordinates = new_coordinates
        self.redraw()

    def export(self) -> ListOfLocations:
        """
        Exports the current canvas coordinates as a list of atomic coordinates.
        """
        return ListOfLocations(self.coordinates)
