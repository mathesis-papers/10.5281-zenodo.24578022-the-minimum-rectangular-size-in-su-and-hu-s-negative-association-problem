from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import re


def leq(left, right):
    return all(a <= b for a, b in zip(left, right))


@cache
def upper_sets(dimension):
    if dimension == 0:
        return (frozenset(), frozenset({()}))
    return tuple(
        frozenset(point + (level,) for level, section in enumerate(sections) for point in section)
        for sections in product(upper_sets(dimension - 1), repeat=3)
        if sections[0] <= sections[1] <= sections[2]
    )


def project(point, block):
    return tuple(point[index] for index in block)


def verify(label, weights, positive_atoms, total, expected):
    assert len(weights) == 81 and min(weights.values()) >= 0
    assert sum(weight > 0 for weight in weights.values()) == positive_atoms
    assert sum(weights.values()) == total
    for coordinate in range(4):
        assert {point[coordinate] for point, weight in weights.items() if weight > 0} == {0, 1, 2}
    count = Counter()
    minimum = None
    for response_size in (1, 2, 3):
        for response in combinations(range(4), response_size):
            complement = tuple(index for index in range(4) if index not in response)
            for given_size in range(1, len(complement) + 1):
                values = tuple(product(range(3), repeat=given_size))
                comparable = [(a, b) for a in values for b in values if a != b and leq(a, b)]
                for given in combinations(complement, given_size):
                    mass = Counter()
                    joint = {value: Counter() for value in values}
                    for point, weight in weights.items():
                        value = project(point, given)
                        mass[value] += weight
                        joint[value][project(point, response)] += weight
                    assert all(mass[value] > 0 for value in values)
                    for upper in upper_sets(response_size):
                        if len(upper) in (0, 3 ** response_size):
                            continue
                        numerator = {value: sum(joint[value][point] for point in upper) for value in values}
                        for lower, higher in comparable:
                            slack = numerator[lower] * mass[higher] - numerator[higher] * mass[lower]
                            assert slack > 0, (response, given, lower, higher, sorted(upper), slack)
                            count[response_size, given_size] += 1
                            minimum = slack if minimum is None else min(slack, minimum)
    assert count == {(1, 1): 72, (1, 2): 648, (1, 3): 1512, (2, 1): 648, (2, 2): 2916, (3, 1): 11736}
    assert sum(count.values()) == 17532 and minimum == 3958
    left = sum(weight for point, weight in weights.items() if min(point[:2]) >= 1)
    right = sum(weight for point, weight in weights.items() if min(point[2:]) >= 1)
    both = sum(weight for point, weight in weights.items() if min(point) >= 1)
    numerator, denominator = total * both - left * right, total ** 2
    assert (left, right, both, numerator, denominator) == expected
    print(f'{label}: {positive_atoms} positive atoms, rectangular size 81, total weight {total}.')
    for (response_size, given_size), amount in sorted(count.items()):
        print(f'Block sizes ({response_size}, {given_size}): {amount} strict inequalities.')
    print(f'Full NRD: {sum(count.values())} positive slacks; minimum {minimum}.')
    print(f'Witness weights: {left}, {right}, {both}; indicator covariance: {numerator}/{denominator}.')


def main():
    tex = Path(__file__).with_name('note.tex').read_text(encoding='utf-8')
    rows = re.findall(r'^([0-2]{2})\s*&\s*([\d &]+)\s*\\\\$', tex, re.MULTILINE)
    pairs = tuple(product(range(3), repeat=2))
    assert [label for label, _ in rows] == [''.join(map(str, pair)) for pair in pairs]
    columns = [tuple(map(int, row.split('&'))) for _, row in rows]
    assert all(len(row) == 9 for row in columns)
    weights = {row + col: columns[i][j] for i, row in enumerate(pairs) for j, col in enumerate(pairs)}
    upper_counts = [len(upper_sets(dimension)) for dimension in (1, 2, 3)]
    assert upper_counts == [4, 20, 980]
    print('Upper sets in dimensions 1, 2, 3, including empty and full:', *upper_counts)
    verify('Su and Hu Table 4.1', weights, 81, 99999, (39649, 39649, 15732, 1141067, 9999800001))
    assert weights[(0, 0, 0, 0)] == weights[(2, 2, 2, 2)] == 1
    trimmed = weights | {(0, 0, 0, 0): 0, (2, 2, 2, 2): 0}
    verify('Corner-deleted table', trimmed, 79, 99997, (39648, 39648, 15731, 1088903, 9999400009))


if __name__ == '__main__':
    main()
