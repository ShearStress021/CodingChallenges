from pathlib import Path



ROOT = Path().absolute()
path = ROOT / "02day"

filename = "day2.txt"


def readText(filepath: Path) -> str:
    with open(filepath) as f:
        line = f.read().strip()
    return line



def partOne() -> int:
    cmd : str = "roygbv"
    line: str = readText(path / filename)
    curr = total = 0
    for c in line:
        nxt: int = cmd.index(c)
        print(nxt, curr)
        if nxt <= curr:
            nxt += 6
        total += nxt - curr
        curr = nxt % 6



    print(line)
    return total;


print(f"path one {partOne()}")
