"""
Utility Functions
"""

from bloqade.analog.atom_arrangement import ListOfLocations


def lol_to_int_tuples(
    locations: ListOfLocations, exclude_vacant: bool = True
) -> list[tuple[int, int]]:
    """
    Given a list of locations, return associated list of position tuples of floats.

    Args:
      locations: The list of locations to convert.
      exclude_vacant: Whether to exclude vacant sites from the list.

    Returns:
      The list of tuples corresponding to atom locations.
    """
    result = []
    for location in locations.location_list:
        (x, y) = (
            int(location.position[0].value),  # type: ignore
            int(location.position[1].value),  # type: ignore
        )
        if not exclude_vacant or location.filling.value == 1:
            result.append((x, y))
    return result


def get_neighbors(
    location: tuple[int, int], locations: list[tuple[int, int]], spacing: int
) -> list[tuple[int, int]]:
    """
    Gets the neighbors of the specific location.

    Args:
      location: The atomic location.
      locations: The list of all atomic locations.
      spacing: The defined spacing between atoms.

    Returns:
      A subset of the list of locations corresponding to the neighbors of this
      atom.
    """
    neighbors = []
    for other in locations:
        dx = other[0] - location[0]
        dy = other[1] - location[1]
        if dx == 0 and dy == 0:
            continue
        if abs(dx) <= spacing and abs(dy) <= spacing:
            neighbors.append(other)
    return neighbors
