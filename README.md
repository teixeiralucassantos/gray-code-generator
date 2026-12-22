# gray-code-generator

Reflected binary Gray code, built entirely from scratch: an
ordering of the integers `0..2^n-1` such that consecutive values -
including the wrap-around from the last back to the first - differ
in exactly one bit.

## Decisions worth knowing

- **`to_gray(n)` is just `n XOR (n >> 1)`.** XORing each bit of `n`
  with the bit one position higher cancels out everywhere two
  adjacent bits of `n` agree, leaving exactly the bit positions
  where incrementing `n` by one actually changed something - which
  is exactly where consecutive Gray codes need to differ.
- **`from_gray` undoes that cumulative XOR bit by bit**, from the
  most significant bit down, since Gray decoding has to reconstruct
  what `to_gray`'s single XOR folded together - there's no single
  inverse XOR the way encoding has; it's inherently an iterative
  unfolding.
- **The rotary-encoder motivation is the real reason this ordering
  exists**: with an ordinary binary counter, real-world timing skew
  between sensor bits being read can make a transition like
  `0111 -> 1000` briefly report something unrelated to either
  position, since all four bits are changing near-simultaneously.
  Gray code's one-bit-at-a-time guarantee means a misread can only
  ever be off by one position, never wildly wrong - demonstrated
  directly in the demo with a 16-position encoder sequence.

## Usage

```python
from gray_code_generator import to_gray, from_gray, generate_sequence

to_gray(5)             # 7
from_gray(7)            # 5
generate_sequence(3)    # [0, 1, 3, 2, 6, 7, 5, 4]
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a 16-position rotary-
encoder scenario (with the single-bit-transition property checked
including wrap-around), round-tripping several positions through
encode/decode, the classic 3-bit textbook example, and error
handling for negative inputs.

- `test_every_consecutive_pair_differs_in_exactly_one_bit_including_wraparound`
  is the strongest available correctness check - it verifies the
  actual defining property of a Gray code (via direct Hamming-
  distance measurement between consecutive entries) across several
  bit widths, rather than trusting the `to_gray` formula's
  derivation alone.

## Known limitations

- Only the standard reflected binary Gray code is implemented;
  other Gray code variants (balanced Gray code, non-binary Gray
  codes) are out of scope.
- `generate_sequence` materializes the full `2^bits`-length list,
  so it is only practical for modest bit widths (tested up to 10
  bits here); for very large bit counts, `to_gray` alone (without
  materializing the sequence) still works in O(1) per value.
