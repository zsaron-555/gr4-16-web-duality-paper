"""Recompute the exact pairings and octagon cancellations in arxiv.tex.

Run with Python 3.10+ and the path to the companion research repository.
Only the Python standard library and the catalogue JSONs/TSVs are needed.
"""
import argparse
import csv
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path


# W word, X word, value, side expanded, number of hourglasses,
# number of nonzero monomial coefficients, contributing terms, signed sums.
EXCEPTIONS = (
    ("1111222233334444", "1122113322443344", 2, "X", 12, 1508, 72, 62, -60),
    ("1111222233334444", "1213122413342434", 2, "W", 12, 1426, 35, 22, -20),
    ("1111222233343444", "1213122413324434", -2, "X", 9, 304, 1, 0, -2),
    ("1111222323343444", "1213122143324434", 2, "X", 10, 536, 1, 2, 0),
    ("1112122233343444", "1211322413324434", 2, "X", 10, 532, 1, 2, 0),
    ("1112122323343444", "1211322143324434", -2, "X", 11, 938, 1, 0, -2),
    ("1121223133424344", "1112221333244434", -2, "X", 12, 1652, 1, 0, -2),
)
CORRECTIONS = {
    "1111222233334444": ("1121323142324344", "1212341234123434"),
    "1111222233343444": ("1121323142342344",),
    "1111222323343444": ("1121323412342344",),
    "1112122233343444": ("1123123142342344",),
    "1112122323343444": ("1123123412342344",),
    "1121223133424344": ("1231234123412344",),
}
WITNESS = (
    (1, 4, 10, 15),
    (2, 5, 9, 14),
    (3, 6, 8, 13),
    (7, 11, 12, 16),
)
ISOLATED_WORD = "1111223223443344"
ISOLATED_PARTNERS = ("1213211432243434", "1231121432243434", "1234121342123434")
ORDINARY_MASKS = (1, 2, 4, 8)
HOURGLASS_MASKS = (3, 5, 6, 9, 10, 12)


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def inversion_sign(sequence):
    return (-1) ** sum(a > b for i, a in enumerate(sequence) for b in sequence[i + 1:])


def boundary_labels(graph):
    return {node["id"]: node["boundary_label"] for node in graph["nodes"]
            if node.get("boundary_label") is not None}


def ordinary_ports_after_hourglass(clockwise, vertex, hourglass):
    """An abstract edge may occupy two consecutive entries in the rotation."""
    order = clockwise[vertex]
    start = next(i for i, edge in enumerate(order) if edge != hourglass and order[i - 1] == hourglass)
    rooted = order[start:] + order[:start]
    return tuple((vertex, edge) for edge in rooted if edge != hourglass)


def permutation_connections(first_ports, second_ports, crossed):
    for index, first in enumerate(first_ports):
        second = second_ports[index ^ crossed]
        yield first, second
        yield second, first


def expansion(graph, word):
    """Collect increasing-column Pluecker products using the two port connections."""
    boundary = boundary_labels(graph)
    clockwise = {
        int(vertex): [entry["edge"] for entry in sorted(entries, key=lambda entry: entry["ccw_slot"], reverse=True)]
        for vertex, entries in graph["effective_rotation_system"].items()
    }
    hourglasses, ordinary_mates = [], {}
    for edge in graph["edges"]:
        a, b, edge_id = edge["src"], edge["dst"], edge["id"]
        if edge["kind"] == "hourglass":
            hourglasses.append((a, b, edge_id))
        else:
            ordinary_mates[a, edge_id] = (b, edge_id)
            ordinary_mates[b, edge_id] = (a, edge_id)

    endpoints = {vertex for a, b, _ in hourglasses for vertex in (a, b)}
    internal_black = {node["id"] for node in graph["nodes"]
                      if node["color"] == "black" and node["id"] not in boundary}
    require(len(endpoints) == 2 * len(hourglasses) and internal_black <= endpoints,
            f"{word} has no hourglass matching of the required type")
    claws = sorted(set(clockwise) - endpoints - boundary.keys())
    require(len(claws) == 4, f"{word} has an unexpected number of surviving white vertices")
    ports = [(ordinary_ports_after_hourglass(clockwise, a, h),
              ordinary_ports_after_hourglass(clockwise, b, h)) for a, b, h in hourglasses]

    coefficients = Counter()
    for choices in product((0, 1), repeat=len(ports)):
        splice = {
            dart: mate
            for (a_ports, b_ports), crossed in zip(ports, choices)
            for dart, mate in permutation_connections(a_ports, b_ports, crossed)
        }
        seen, blocks = set(), []
        coefficient = (-1) ** sum(choices)
        for claw in claws:
            labels = []
            for edge in clockwise[claw]:
                dart = (claw, edge)
                while True:
                    seen.add(dart)
                    dart = ordinary_mates[dart]
                    seen.add(dart)
                    if dart not in splice:
                        break
                    dart = splice[dart]
                labels.append(boundary[dart[0]])
            coefficient *= inversion_sign(labels)
            blocks.append(tuple(sorted(labels)))

        for start in ordinary_mates:
            if start in seen:
                continue
            coefficient *= 4
            dart = start
            while dart not in seen:
                seen.add(dart)
                opposite = ordinary_mates[dart]
                seen.add(opposite)
                dart = splice[opposite]
        coefficients[tuple(sorted(blocks))] += coefficient

    def evaluate_at_growth_word(partition):
        value = 1
        for block in partition:
            colors = tuple(word[label - 1] for label in block)
            if len(set(colors)) != 4:
                return 0
            value *= inversion_sign(colors)
        return value

    evaluation = sum(coefficient * evaluate_at_growth_word(partition)
                     for partition, coefficient in coefficients.items() if coefficient)
    require(abs(evaluation) == 1, f"Growth word of {word} evaluated to {evaluation}")
    normalization = inversion_sign(word) * evaluation
    return len(hourglasses), {partition: normalization * coefficient
                             for partition, coefficient in coefficients.items() if coefficient}


def count_colorings(graph, partition):
    boundary = boundary_labels(graph)
    colors = {label: ORDINARY_MASKS[i] for i, block in enumerate(partition) for label in block}
    used = dict.fromkeys((node["id"] for node in graph["nodes"]), 0)
    pending = []
    for edge in graph["edges"]:
        a, b = edge["src"], edge["dst"]
        if a in boundary or b in boundary:
            label = boundary[a] if a in boundary else boundary[b]
            mask = colors[label]
            if (used[a] | used[b]) & mask:
                return 0
            used[a] |= mask
            used[b] |= mask
        else:
            masks = HOURGLASS_MASKS if edge["kind"] == "hourglass" else ORDINARY_MASKS
            pending.append((a, b, masks))

    def complete(edges):
        if not edges:
            return 1
        best_index, best_options = 0, HOURGLASS_MASKS
        for index, (a, b, masks) in enumerate(edges):
            available = tuple(mask for mask in masks if not mask & (used[a] | used[b]))
            if not available:
                return 0
            if len(available) <= len(best_options):
                best_index, best_options = index, available
        a, b, _ = edges[best_index]
        remainder = edges[:best_index] + edges[best_index + 1:]
        total = 0
        for mask in best_options:
            used[a] |= mask
            used[b] |= mask
            total += complete(remainder)
            used[a] ^= mask
            used[b] ^= mask
        return total

    return complete(pending)


def transpose_word(word):
    return "".join(str(word[:i + 1].count(letter)) for i, letter in enumerate(word))


def verify(repository):
    paths = {path.stem.split("_", 1)[1]: path for path in (repository / "4x4_All_graph_data").glob("*.json")}

    @lru_cache(maxsize=None)
    def graph(word):
        return json.loads(paths[word].read_text(encoding="utf-8"))

    @lru_cache(maxsize=None)
    def expand_word(word):
        return expansion(graph(word), word)

    @lru_cache(maxsize=None)
    def evaluate(passive, active):
        hourglasses, monomials = expand_word(active)
        contributions = {}
        for partition, coefficient in monomials.items():
            count = count_colorings(graph(passive), partition)
            if count:
                contributions[partition] = (coefficient, count)
        return hourglasses, len(monomials), contributions

    def pairing(passive, active):
        return sum(c * n for c, n in evaluate(passive, active)[2].values())

    orbit_file = repository / "hourglass_disk_4x4_promotion_reps" / "promotion_orbits_4x4.tsv"
    with orbit_file.open(encoding="utf-8-sig", newline="") as handle:
        orbits = {}
        for row in csv.DictReader(handle, delimiter="\t"):
            words = tuple(row["orbit_words"].split(","))
            orbits.update(dict.fromkeys(words, words))

    def rotate(word, shift):
        orbit = orbits[word]
        return orbit[(orbit.index(word) + shift) % len(orbit)]

    corrections = {}
    for representative, summands in CORRECTIONS.items():
        orbit = orbits[representative]
        require(all(rotate(word, len(orbit)) == word for word in summands),
                f"Correction does not descend to the promotion orbit of {representative}")
        for word in orbit:
            shift = (orbit.index(word) - orbit.index(representative)) % len(orbit)
            corrections[word] = tuple(rotate(term, shift) for term in summands)
    correction_words = {term for summands in corrections.values() for term in summands}
    require(correction_words.isdisjoint(corrections), "Correction and affected orbits intersect")
    require({transpose_word(word) for word in correction_words} == set(corrections),
            "The correction orbits do not transpose to precisely the affected ones")

    rotated_pairs = set()
    for number, (w, x, value, side, h, products, terms, positive, negative) in enumerate(EXCEPTIONS, 1):
        require(transpose_word(w) != x, f"Row {number} is a transpose pair")
        passive, active = (w, x) if side == "X" else (x, w)
        found_h, found_products, contributions = evaluate(passive, active)
        values = [c * count for c, count in contributions.values()]
        found = (found_h, found_products, len(values),
                 sum(v for v in values if v > 0), sum(v for v in values if v < 0))
        require(found == (h, products, terms, positive, negative) and sum(values) == value,
                f"Row {number} gives {found} and {sum(values)}")
        if number == len(EXCEPTIONS):
            require(contributions == {WITNESS: (-1, 2)}, "The displayed witness does not match")
        left = sum(pairing(x, u) for u in corrections[w])
        right = sum(pairing(w, v) for v in corrections[x])
        both = sum(pairing(u, v) for u in corrections[w] for v in corrections[x])
        require((left, right, both) == (value // 2, value // 2, 0),
                f"Row {number} gives incorrect correction pairings {(left, right, both)}")
        rotated_pairs.update((rotate(w, j), rotate(x, j)) for j in range(16))
        print(f"Row {number}: {value:+d}   mixed {left:+d}, {right:+d}   corrected {value - left - right + both}")

    require(len(rotated_pairs) == 68, f"Expected 68 rotated pairs, found {len(rotated_pairs)}")
    require(len({w for w, _ in rotated_pairs}) == 64, "Expected 64 affected first-side tableaux")
    for word in ISOLATED_PARTNERS:
        require(pairing(ISOLATED_WORD, word) == 1, f"Unexpected isolated-benzene value for {word}")
    print("Verified 7 benzene-free entries, their octagon corrections, and 3 isolated-benzene pairings.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="Path to the companion research repository")
    verify(parser.parse_args().repository)
