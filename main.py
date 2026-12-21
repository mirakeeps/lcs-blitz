import os
import sys


def lcs_length(a, b):
    # a, b are bytes. Bit-parallel LCS (Hyyro / Allison-Dix family):
    # bits correspond to positions in the shorter string.
    if not a or not b:
        return 0
    if len(a) > len(b):
        a, b = b, a
    # Quick exact shortcuts
    if a == b:
        return len(a)
    masks = [0] * 256
    bit = 1
    for ch in a:
        masks[ch] |= bit
        bit <<= 1
    d = 0
    m = masks
    for ch in b:
        u = d | m[ch]
        d = u & ~(u - ((d << 1) | 1))
    return d.bit_count()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except FileNotFoundError:
        return
    if not names:
        return
    names.sort()
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if not lines:
        n = 0
        out_lines = []
    else:
        # First line is N; tolerate surrounding whitespace
        try:
            n = int(lines[0].strip() or b"0")
        except ValueError:
            n = 0
        out_lines = []
        idx = 1
        for _ in range(n):
            a = lines[idx].strip() if idx < len(lines) else b""
            b = lines[idx + 1].strip() if idx + 1 < len(lines) else b""
            idx += 2
            out_lines.append(str(lcs_length(a, b)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        if out_lines:
            f.write("\n".join(out_lines))
            f.write("\n")


if __name__ == "__main__":
    main()
