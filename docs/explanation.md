# Pumping Lemma Demonstration

**ICSI 409 Mini-Project (Bonus) | James Corino**

## Overview

This program demonstrates the Pumping Lemma proof that L = {0ⁿ1ⁿ | n ≥ 0} is not regular and prints every step. It runs the proof for p = 3 and p = 5.

## Proof Steps

**Assumption.** Assume L is regular. Then there is a pumping length p, and every string in L of length at least p can be split into xyz with |y| > 0 and |xy| ≤ p, where xyʲz is in L for every j ≥ 0.

**Witness.** The program uses w = 0ᵖ1ᵖ. It checks that w is in L and that |w| ≥ p.

**Decomposition.** The program shows an example split w = xyz and checks |y| > 0 and |xy| ≤ p. Since |xy| ≤ p and the first p symbols of w are 0s, y must be 0ᵏ for some k ≥ 1. The program checks this for every valid split, not just the example.

**Pumping.** With j = 2, xy²z has p + k 0s and p 1s. Since k ≥ 1, the counts do not match, so xy²z is not in L. The `in_language` function confirms this for every valid split.

## Conclusion

No valid split of w can be pumped, which contradicts the Pumping Lemma. The argument works for any p, so L is not regular.
