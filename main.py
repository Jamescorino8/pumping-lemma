P_VALUES = [3, 5]


def in_language(s):
    if len(s) % 2 != 0:
        return False
    k = len(s) // 2
    return s == "0" * k + "1" * k


def demonstrate(p):
    print(f"===== Pumping Lemma demo, p = {p} =====")
    print("L = {0^n 1^n | n >= 0}")
    print(f"Assume L is regular. Then there is a pumping length p = {p}.")

    w = "0" * p + "1" * p
    print(f"\nWitness: w = 0^{p} 1^{p} = {w}")
    print(f"  w in L? {in_language(w)}")
    print(f"  |w| = {len(w)} >= p = {p}? {len(w) >= p}")
    print()


def main():
    for p in P_VALUES:
        demonstrate(p)


if __name__ == "__main__":
    main()
