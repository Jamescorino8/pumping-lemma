P_VALUES = [3, 5]


def in_language(s):
    if len(s) % 2 != 0:
        return False
    k = len(s) // 2
    return s == "0" * k + "1" * k


def split(w, i, j):
    return w[:i], w[i:j], w[j:]


def is_valid_split(x, y, p):
    return len(y) > 0 and len(x + y) <= p


def demonstrate(p):
    print(f"===== Pumping Lemma demo, p = {p} =====")
    print("L = {0^n 1^n | n >= 0}")
    print(f"Assume L is regular. Then there is a pumping length p = {p}.")

    w = "0" * p + "1" * p
    print(f"\nWitness: w = 0^{p} 1^{p} = {w}")
    print(f"  w in L? {in_language(w)}")
    print(f"  |w| = {len(w)} >= p = {p}? {len(w) >= p}")

    x, y, z = split(w, 1, p)
    print(f"\nDecomposition: w = xyz")
    print(f"  x = '{x}', y = '{y}', z = '{z}'")
    print(f"  |y| = {len(y)} > 0? {len(y) > 0}")
    print(f"  |xy| = {len(x + y)} <= p = {p}? {len(x + y) <= p}")
    print(f"  Valid split? {is_valid_split(x, y, p)}")
    print()


def main():
    for p in P_VALUES:
        demonstrate(p)


if __name__ == "__main__":
    main()
