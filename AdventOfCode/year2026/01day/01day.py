from pathlib import Path


ROOT = Path().absolute()
path = ROOT / '01day'
filename = 'day1.txt'


def read_text(filepath: Path):
    with open(filepath, 'r') as f:
        result = f.readlines()
    return result



def part_one():
    d = {}
    res : list = read_text(path / filename)
    for strr in res:
        s = strr.strip()
        if s in d:
            d[s] += 1
        else:
            d[s] = 1
    dres = dict(sorted(d.items(), key=lambda x:x[1], reverse=True)[:3])
    product = 1

    for k, v in dres.items():
        product *= int(k)






    return product 



print(part_one())


def part_two():
    d  : dict = {}
    res : list = read_text(path / filename)
    for strr in res:
        s = strr.strip()
        if s in d:
            d[s] += 1
        else:
            d[s] = 1
    dres = dict(sorted(d.items(), key=lambda x:x[1])[:3])
    product = 1
    for k, v in dres.items():
        product *= int(k)






    return product 

print(part_two())


