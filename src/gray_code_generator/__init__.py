"""Reflected binary Gray code generation and conversion, built from scratch."""

from .gray_code import GrayCodeError, from_gray, generate_sequence, to_gray

__version__ = "0.1.0"

__all__ = ["GrayCodeError", "to_gray", "from_gray", "generate_sequence"]
