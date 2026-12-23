import os

# Translation tables mapping one letter to b"1" and every other byte to
# b"0", so int(translated, 2) builds that letter's position mask in C.
_TABLES = [None] * 256
for _c in range(97, 123):
    _t = bytearray(b"0" * 256)
    _t[_c] = 49
    _TABLES[_c] = bytes(_t)


def lcs_length(a, b):
    # a, b are bytes of lowercase letters. Exact LCS length.
    la, lb = len(a), len(b)
    if a == b:
        return la
    # Bits track positions in the longer string; iterate the shorter one,
    # so the Python-level loop runs min(len(a), len(b)) times.
    if la < lb:
        a, b = b, a
        la, lb = lb, la
    if lb == 0:
        return 0
    if lb == 1:
        return 1 if b in a else 0
    if lb < 128:
        letters = set(b)
    else:
        letters = set(a) & set(b)
        if not letters:
            return 0
        if len(letters) == 1:
            # Only one shared letter: take as many copies as both hold.
            c = next(iter(letters))
            return min(a.count(c), b.count(c))
        if lb < la and len(letters) >= 6:
            # Exact shortcut: b a subsequence of a means LCS is len(b).
            # Gated so the find loop stays cheap when it fails.
            pos = 0
            find = a.find
            for ch in b:
                pos = find(ch, pos)
                if pos < 0:
                    break
                pos += 1
            else:
                return lb
    masks = [0] * 256
    translate = a[::-1].translate
    tables = _TABLES
    for c in letters:
        masks[c] = int(translate(tables[c]), 2)
    # Allison-Dix / Hyyro bit-parallel recurrence. v holds one bit per
    # position of a; the answer is len(a) minus the set bits left in v.
    # Overflow bits above len(a) never affect the low bits, so masking
    # v back to width once per chunk is exact and keeps the big
    # integers from growing.
    full = (1 << la) - 1
    v = full
    for i in range(0, lb, 128):
        for ch in b[i:i + 128]:
            u = v & masks[ch]
            v = (v + u) | (v - u)
        v &= full
    return la - v.bit_count()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    except (FileNotFoundError, StopIteration):
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        lines = f.read().split(b"\n")
    n = int(lines[0])
    out = []
    append = out.append
    idx = 1
    for _ in range(n):
        append(str(lcs_length(lines[idx], lines[idx + 1])))
        idx += 2
    try:
        f = open(os.path.join(out_dir, name[:-3] + ".out"), "w")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        f = open(os.path.join(out_dir, name[:-3] + ".out"), "w")
    with f:
        if out:
            f.write("\n".join(out))
            f.write("\n")


if __name__ == "__main__":
    main()
