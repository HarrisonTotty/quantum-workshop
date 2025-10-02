"""
A helpful module that sets up everything for the workshop.
"""

import os
from bloqade.analog import load, piecewise_constant, piecewise_linear, rydberg_h, save
from bloqade.analog.atom_arrangement import (
    ListOfLocations,
    Square,
)
from bokeh.io import output_notebook

from quantum_workshop.atoms import AtomCanvas
from quantum_workshop.aws import get_device_properties
from quantum_workshop.mis import KingsGraph, DELTA, OMEGA, parse_mis_report

__all__ = [
    "AtomCanvas",
    "DELTA",
    "DEVICE_PROPERTIES",
    "KingsGraph",
    "ListOfLocations",
    "OMEGA",
    "Square",
    "load",
    "parse_mis_report",
    "piecewise_constant",
    "piecewise_linear",
    "rydberg_h",
    "save",
]

output_notebook(hide_banner=True)

if os.getenv("AWS_PROFILE", "") != "workshop":
    raise RuntimeError(
        "Your AWS_PROFILE envionment variable doesn't seem to be set correctly. Did you make sure to run the notebook with `uv run poe ...`?"
    )

DEVICE_PROPERTIES = get_device_properties()
print("Connected to Amazon Braket!")

print(f"Imported: {', '.join(__all__)}")
