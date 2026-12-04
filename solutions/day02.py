'''
Advent of Code 2026
Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2
'''

from collections import Counter

from aocd import get_data

EXAMPLE = """\
obbvb
"""
EXAMPLE2 = "rybryb"

def part1(data: str):
    waypoints = "roygbv"
    current_position = 0
    distance_traveled = 0

    for c in data:
        next_position = waypoints.find(c)

        if next_position is -1:
            continue

        if next_position > current_position:
            distance_traveled += next_position - current_position
        elif next_position < current_position:
            distance_traveled += len(waypoints) - current_position + next_position
        else:
            distance_traveled += len(waypoints)
        current_position = next_position

    return distance_traveled

def part2(data: str):
    waypoints = "roygbv"
    counter = Counter(data)

    curr = "r"
    next = "r"
    distance_traveled = 0
    while len(counter.keys()) > 0:
        farthest_idx = 5
        while next not in counter or farthest_idx == 0:
            next = (waypoints.find(curr) + farthest_idx) % 6
            farthest_idx -= 1

        counter.pop(curr)
    pass

def test_part1():
    assert part1(EXAMPLE) == 16

def test_part2():
    assert part2(EXAMPLE2) == 32

if __name__ == "__main__":
    data = get_data(day=2, year=2026)
    print(part1(data))
    print(part2(data))
