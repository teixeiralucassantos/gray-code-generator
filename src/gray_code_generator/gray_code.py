"""Reflected binary Gray code, built from scratch: an ordering of
the integers 0..2^n-1 such that consecutive values (including the
wrap-around from the last back to the first) differ in exactly one
bit - useful anywhere a physical or logical transition must never
briefly pass through a wildly different intermediate state (rotary
encoders being the classic example, where an ordinary binary
counter could misread a transitional multi-bit flip as a
completely different position)."""

from __future__ import annotations

__all__ = ["GrayCodeError", "to_gray", "from_gray", "generate_sequence"]


class GrayCodeError(ValueError):
    pass


def to_gray(n: int) -> int:
    """Converts a binary (ordinary) integer to its Gray code
    equivalent: `n XOR (n >> 1)`. XORing each bit with the bit one
    position higher cancels out everywhere two adjacent bits of `n`
    agree, leaving exactly the bit positions where `n`'s binary
    representation changes - which is exactly where consecutive
    Gray codes need to differ."""
    if n < 0:
        raise GrayCodeError("n must be non-negative")
    return n ^ (n >> 1)


def from_gray(gray: int) -> int:
    """Converts a Gray code value back to its ordinary binary
    integer, by XORing in each progressively-shifted copy of
    itself - the inverse of `to_gray`'s single XOR, since Gray
    decoding has to undo the cumulative effect bit by bit from the
    most significant bit down."""
    if gray < 0:
        raise GrayCodeError("gray must be non-negative")
    n = gray
    shift = 1
    while (gray >> shift) > 0:
        n ^= gray >> shift
        shift += 1
    return n


def generate_sequence(bits: int) -> list[int]:
    """The full reflected-binary Gray code sequence for `bits`-bit
    numbers: every integer from 0 to 2^bits - 1, in Gray-code
    order, such that consecutive entries (the wrap-around included)
    differ in exactly one bit."""
    if bits < 0:
        raise GrayCodeError("bits must be non-negative")
    return [to_gray(i) for i in range(1 << bits)]
