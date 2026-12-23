import os
from _operator import mul


class _IntCache(dict):
    def __missing__(self, k):
        v = int(k)
        self[k] = v
        return v


_COUNTS = _IntCache({
    b"1": 1, b"2": 2, b"3": 3, b"4": 4, b"5": 5,
    b"6": 6, b"7": 7, b"8": 8, b"9": 9, b"10": 10,
    b"11": 11, b"12": 12, b"13": 13,
})
_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
_DIGITS_AND_LF = b"0123456789\n"

name = os.listdir("/input")[0]
fd = os.open("/input/" + name, os.O_RDONLY)
raw = os.read(fd, os.fstat(fd).st_size)
os.close(fd)

it = iter(raw.translate(_TO_SPACE).split(b" "))
next(it)
out = "".join(
    list(map(mul, raw.translate(None, _DIGITS_AND_LF).decode("latin-1"), map(_COUNTS.__getitem__, it)))
).encode("latin-1")

ofd = os.open("/output/" + name[:-3] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(ofd, out)
os.write(ofd, b"\n")
os.close(ofd)
