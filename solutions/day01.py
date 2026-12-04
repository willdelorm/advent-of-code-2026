'''
Advent of Code 2026
Day 1: Dusty Shed
https://adventofcode.com/2026/day/1
'''

from aocd import get_data

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def id_counts(data: str):
    id_freq: dict[str, int] = {}
    for item in data.splitlines():
        if id_freq.get(item) is None:
            id_freq[item] = 1
        else:
            id_freq[item] = id_freq[item] + 1
    return id_freq

def get_answer(data: list[str]):
    answer = 1
    for item in data:
        answer = answer * int(item)
    return answer

def part1(data: str):
    id_freq = id_counts(data)
    sorted_ids = list(dict(sorted(id_freq.items(), key=lambda item: item[1], reverse=True)).keys())

    return get_answer(sorted_ids[0:3])

def part2(data: str):
    id_freq = id_counts(data)
    sorted_ids = list(dict(sorted(id_freq.items(), key=lambda item: item[1])).keys())

    return get_answer(sorted_ids[0:3])

def test_part1():
    assert part1(EXAMPLE) == 186276

def test_part2():
    assert part2(EXAMPLE) == 193050

if __name__ == "__main__":
    data = get_data(day=1, year=2026)
    print(part1(data))
    print(part2(data))
