"""
This file defines colores as a module.
"""

from .core import (
    BLUE,
    CYAN,
    MAGENTA,
    RED,
    YELLOW,
    colorized_input,
    colorized_print,
    error_no_traceback,
    setup_colorama,
)

__all__ = [
    "BLUE",
    "CYAN",
    "MAGENTA",
    "RED",
    "YELLOW",
    "colorized_input",
    "colorized_print",
    "error_no_traceback",
    "setup_colorama",
]

# Package Meta Data
__version__ = "0.1.3"
__authors__ = ["Eliaz Bobadilla <eliaz.bobadilladev@gmail.com>"]
__author_email__ = "eliaz.bobadilladev@gmail.com"
__url__ = "https://github.com/UltiRequiem/colores"
__package_name__ = "colores"
