import pytest

from gray_code_generator import GrayCodeError, from_gray, generate_sequence, to_gray


def _hamming_distance(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


class TestToGray:
    def test_a_known_sequence(self):
        assert [to_gray(n) for n in range(8)] == [0, 1, 3, 2, 6, 7, 5, 4]

    def test_a_negative_n_is_rejected(self):
        with pytest.raises(GrayCodeError):
            to_gray(-1)


class TestFromGray:
    def test_round_trips_with_to_gray_for_many_values(self):
        for n in range(2000):
            assert from_gray(to_gray(n)) == n

    def test_a_negative_value_is_rejected(self):
        with pytest.raises(GrayCodeError):
            from_gray(-1)


class TestGenerateSequence:
    def test_the_sequence_has_every_value_exactly_once(self):
        sequence = generate_sequence(5)
        assert len(sequence) == 32
        assert set(sequence) == set(range(32))

    def test_a_known_small_sequence(self):
        assert generate_sequence(3) == [0, 1, 3, 2, 6, 7, 5, 4]

    def test_bits_zero_produces_a_single_value(self):
        assert generate_sequence(0) == [0]

    def test_a_negative_bits_is_rejected(self):
        with pytest.raises(GrayCodeError):
            generate_sequence(-1)


class TestSingleBitTransitionProperty:
    def test_every_consecutive_pair_differs_in_exactly_one_bit_including_wraparound(self):
        """The core correctness property that makes this a Gray
        code at all: every pair of values that are adjacent in the
        generated sequence - including the wrap-around pair from
        the last entry back to the first - must differ in exactly
        one bit. This is checked directly via the Hamming distance
        between consecutive entries, for several bit widths, rather
        than trusting the to_gray formula's derivation alone."""
        for bits in range(1, 11):
            sequence = generate_sequence(bits)
            for i in range(len(sequence)):
                a = sequence[i]
                b = sequence[(i + 1) % len(sequence)]
                assert _hamming_distance(a, b) == 1
