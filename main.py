"""Demonstrate the Pumping Lemma proof that 0^n 1^n is not regular."""

P_VALUES = [3, 5]
J = 2


def in_language(s):
    """Return True if s is in L = {0^n 1^n | n >= 0}."""
    if len(s) % 2 != 0:
        return False
    k = len(s) // 2
    return s == "0" * k + "1" * k


def split(w, i, j):
    """Split w at positions i and j into (x, y, z)."""
    return w[:i], w[i:j], w[j:]


def is_valid_split(x, y, p):
    """Check |y| > 0 and |xy| <= p."""
    return len(y) > 0 and len(x + y) <= p


def all_valid_splits(w, p):
    """Return every split of w with |y| > 0 and |xy| <= p."""
    splits = []
    for i in range(p + 1):
        for j in range(i + 1, p + 1):
            splits.append(split(w, i, j))
    return splits


def pump(x, y, z, j):
    """Return xy^jz."""
    return x + y * j + z


def demonstrate(p):
    """Print the Pumping Lemma argument for one value of p."""
    print(f"===== Pumping Lemma demo, p = {p} =====")
    print("L = {0^n 1^n | n >= 0}")
    print(f"Assume L is regular. Then there is a pumping length p = {p}.")

    w = "0" * p + "1" * p
    print(f"\nWitness: w = 0^{p} 1^{p} = {w}")
    print(f"  w in L? {in_language(w)}")
    print(f"  |w| = {len(w)} >= p = {p}? {len(w) >= p}")

    x, y, z = split(w, 1, p)
    print("\nExample decomposition: w = xyz")
    print(f"  x = '{x}', y = '{y}', z = '{z}'")
    print(f"  |y| = {len(y)} > 0? {len(y) > 0}")
    print(f"  |xy| = {len(x + y)} <= p = {p}? {len(x + y) <= p}")
    print(f"  Valid split? {is_valid_split(x, y, p)}")

    print("\nWhy y contains only 0s:")
    print(f"  |xy| <= p and the first {p} symbols of w are all 0s,")
    print("  so xy lies inside the 0s and y = 0^k for some k >= 1.")
    splits = all_valid_splits(w, p)
    only_zeros = all(set(y) == {"0"} for x, y, z in splits)
    print(f"  Checked all {len(splits)} valid splits: y is all 0s in every one? {only_zeros}")

    pumped = pump(x, y, z, J)
    parts = " + ".join(f"'{s}'" for s in [x] + [y] * J + [z])
    print(f"\nPump with j = {J}: xy^{J}z = {parts}")
    print(f"  xy^{J}z = {pumped}")

    zeros, ones = pumped.count("0"), pumped.count("1")
    print(f"\nWhy xy^{J}z is not in L:")
    print(f"  It has {zeros} 0s and {ones} 1s. Pumping y = 0^{len(y)} added 0s but no 1s,")
    print("  so the counts no longer match.")
    print(f"  xy^{J}z in L? {in_language(pumped)}")
    all_fail = all(not in_language(pump(a, b, c, J)) for a, b, c in splits)
    print(f"  Pumped string leaves L for all {len(splits)} valid splits? {all_fail}")

    print("\nConclusion:")
    print("  Every valid split of w can be pumped out of L, which contradicts")
    print("  the Pumping Lemma. The same argument works for any p, so the")
    print("  assumption is false: L = {0^n 1^n | n >= 0} is not regular.")
    print()


def main():
    """Run the demonstration for each p in P_VALUES."""
    for p in P_VALUES:
        demonstrate(p)


if __name__ == "__main__":
    main()
