def in_language(s):
    if len(s) % 2 != 0:
        return False
    k = len(s) // 2
    return s == "0" * k + "1" * k


def main():
    for s in ["", "01", "0011", "0101", "001", "10"]:
        print(s, in_language(s))


if __name__ == "__main__":
    main()
