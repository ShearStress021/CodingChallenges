from pathlib import Path

ROOT = Path().absolute()

path = ROOT / "01day"

filename = "real.txt" 


def readtext(file : Path):
    with open(file, 'r') as f:
        result = f.readlines()
    return result




def part_one() -> int:
    res: list = readtext(path / filename)
    #print(len(res))
    count : int = 0
    start: int = 50

    for strr in res:
        s = strr.strip()

        start += int(s[1:]) if s[0] == "R" else -1 * int(s[1:])
        start %= 100

        
        if start == 0:
            count += 1
#        print(start)
    return count


print("part one: ", part_one())


def part_two() -> int:
    res: list = readtext(path/ filename)
    count : int  = 0
    start : int = 50 

    for strr in res:
        s = strr.strip()
        start += int(s[1:]) if s[0] == "R" else -1 * int(s[1:])
        print(start)

        if start > 99 or start < 0:
            count += 1

        start %= 100
    return count

print("part two: ", part_two())






