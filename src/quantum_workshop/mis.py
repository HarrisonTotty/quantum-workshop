"""
Maximum Independent Set
"""

from __future__ import annotations

import pickle
from math import sqrt
from typing import Optional
from bloqade.analog.atom_arrangement import ListOfLocations
from bloqade.analog import piecewise_linear
from bloqade.analog import RB_C6
from bloqade.analog.task.base import Report
from networkx import Graph
from networkx.algorithms.approximation import maximum_independent_set
from ipysigma import Sigma
from quantum_workshop import utils


__all__ = ["DELTA", "KingsGraph", "OMEGA", "parse_mis_report"]

BLOCKADE_RADIUS: float = sqrt(2 * sqrt(2)) * 5

_DURATIONS: list[float] = [0.3, 1.6, 0.3]

DELTA_MAX: float = RB_C6 / (BLOCKADE_RADIUS**6)

DELTA = piecewise_linear(_DURATIONS, [-30, -30, 40, 40])  # type: ignore
OMEGA = piecewise_linear(_DURATIONS, [0.0, 15.0, 15.0, 0.0])  # type: ignore


def parse_mis_report(report: Report, threshold: float = 1.0) -> set[str]:
    """
    Parses a quantum report into a list of node names.
    """
    um = 1000000
    coordinates = [(int(x * um), int(y * um)) for x, y in report.geos[0].sites]
    densities = report.rydberg_densities().iloc[0].to_list()
    mis = []
    for i, c in enumerate(coordinates):
        if densities[i] >= threshold:
            mis.append(str(c))
    return set(mis)


class KingsGraph:
    """
    Represents a King's Graph generated from a list of atomic locations.

    Attributes:
      atoms: A copy of the atom locations used to create the graph.
      graph: The underlying networkx graph.
    """

    atoms: ListOfLocations
    graph: Graph

    def __init__(self, atom_locations: ListOfLocations, spacing: int = 5) -> None:
        """
        Creates a new King's Graph from the specified atom locatons.

        Args:
          atom_locations: The list of atomic locations to convert into the King's Graph.
          spacing: The spacing associated with the graph.
        """
        self.atoms = atom_locations
        locations = utils.lol_to_int_tuples(atom_locations)
        edges = []
        for location in locations:
            location_str = str(location)
            for neighbor in utils.get_neighbors(location, locations, spacing):
                neighbor_str = str(neighbor)
                if (location_str, neighbor_str) not in edges and (
                    neighbor_str,
                    location_str,
                ) not in edges:
                    edges.append((location_str, neighbor_str))
        self.graph = Graph()
        self.graph.add_edges_from(edges)

    def save_graph(self, path: str) -> None:
        """
        Saves the graph to the specified file path.
        """
        with open(path, "wb") as f:
            pickle.dump(self, f)

    @staticmethod
    def load_graph(path: str) -> KingsGraph:
        """
        Loads a kings graph from the specified path.
        """
        with open(path, "rb") as f:
            return pickle.load(f)

    def compute_approximate_maximum_independent_set(self) -> set[str]:
        """
        Approximates the Maxmimum Independent Set of the graph.
        """
        return maximum_independent_set(self.graph)

    def show(
        self,
        classical: Optional[set[str]] = None,
        quantum: Optional[Report] = None,
        rydberg_probability_threshold: float = 0.5,
    ) -> Sigma:
        """
        Dispays the King's Graph. If a MIS is provided, highlights those nodes.

        Args:
          mis: The Maximum Independent Set of the graph.

        Returns:
          The graph display object.
        """
        quantum_set = (
            parse_mis_report(quantum, threshold=rydberg_probability_threshold)
            if quantum
            else set([])
        )

        def node_color(node: str) -> str:
            solved_classical = classical and node in classical
            solved_quantum = quantum and node in quantum_set
            if solved_classical and solved_quantum:
                return "purple"
            if solved_classical:
                return "red"
            if solved_quantum:
                return "blue"
            return "gray"

        def node_size(node: str) -> int:
            solved_classical = classical and node in classical
            solved_quantum = quantum and node in quantum_set
            if solved_classical or solved_quantum:
                return 6
            return 4

        if classical or quantum:
            name = "Maximum Independent Set of King's Graph"
        else:
            name = "Kings Graph from Atom Locations"
        return Sigma(
            self.graph,
            name=name,
            raw_node_color=node_color,
            raw_node_size=node_size,
            start_layout=2.0,
            hide_info_panel=True,
            hide_search=True,
        )
