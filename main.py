from os import environ, listdir, path


def encode_groupby(data, big):
    from itertools import groupby

    if big:
        # Many runs of length 10..99: precompute those encodings too.
        table = [bytes((c,)) + str(n).encode() for c in range(97, 123) for n in range(100)]
        return b"".join(
            [
                table[(letter - 97) * 100 + n]
                if n < 100
                else bytes((letter,)) + str(n).encode()
                for letter, grp in groupby(data)
                for n in (len(list(grp)),)
            ]
        )
    # Table indexed by letter * 10 + length, built only for a-z.
    table = [None] * 970
    table += [bytes((c, 48 + n)) for c in range(97, 123) for n in range(10)]
    return b"".join(
        [
            table[letter * 10 + n] if n < 10 else bytes((letter,)) + str(n).encode()
            for letter, grp in groupby(data)
            for n in (len(list(grp)),)
        ]
    )


def interleave(seg):
    # Every run in seg has length 1, so the output is seg with a 1 after
    # each letter, built with two C-speed slice assignments.
    out = bytearray(len(seg) * 2)
    out[0::2] = seg
    out[1::2] = b"1" * len(seg)
    return bytes(out)


def encode_interleave(data):
    import re

    parts = []
    append = parts.append
    pos = 0
    for m in re.finditer(rb"([a-z])\1+", data):
        start = m.start()
        if start > pos:
            append(interleave(data[pos:start]))
        run = m.group()
        append(run[:1] + str(len(run)).encode())
        pos = m.end()
    if pos < len(data):
        append(interleave(data[pos:]))
    return b"".join(parts)


def encode(data):
    n = len(data)
    if n < 4096:
        return encode_groupby(data, False)
    # Sample the head to pick the strategy: repeat fraction decides
    # between interleave (mostly length-1 runs) and groupby.
    prev = -1
    runlen = 0
    runs = 0
    repeats = 0
    big = 0
    for c in data[:2048]:
        if c == prev:
            runlen += 1
            if runlen == 2:
                repeats += 1
        else:
            if runlen >= 10:
                big += 1
            prev = c
            runlen = 1
            runs += 1
    if runs == 1:
        if data.count(data[:1]) == n:
            return data[:1] + str(n).encode()
        return encode_groupby(data, True)
    if repeats * 10 <= runs:
        return encode_interleave(data)
    return encode_groupby(data, big * 4 > runs)


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [n for n in listdir(in_dir) if n.endswith(".in")][0]
    with open(path.join(in_dir, name), "rb") as f:
        data = f.read().strip()
    with open(path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(encode(data))
        f.write(b"\n")


if __name__ == "__main__":
    main()
