"""Finds a short visiting order for a set of sites (open route, fixed start).

The functions work on a distance matrix, so straight-line distances can later
be replaced by road distances without changing the algorithm.
"""
from dataclasses import dataclass

from .geo import distance_matrix

EXACT_LIMIT = 12       # the exact method becomes too slow above this size
ROAD_FACTOR = 1.3      # planning assumption: roads are longer than a line
SPEED_KMH = 60         # planning assumption


def route_length(order, matrix):
    return sum(matrix[a][b] for a, b in zip(order, order[1:]))


def nearest_neighbour(matrix, start=0):
    """Baseline: always go to the closest site not visited yet."""
    order = [start]
    left = set(range(len(matrix))) - {start}
    while left:
        nxt = min(left, key=lambda j: (matrix[order[-1]][j], j))
        order.append(nxt)
        left.remove(nxt)
    return order


def two_opt(order, matrix):
    """Reverse parts of the route while this makes it shorter."""
    best, best_len = list(order), route_length(order, matrix)
    improved = True
    while improved:
        improved = False
        for i in range(1, len(best) - 1):          # index 0 = fixed start
            for j in range(i + 1, len(best)):
                cand = best[:i] + best[i:j + 1][::-1] + best[j + 1:]
                cand_len = route_length(cand, matrix)
                if cand_len < best_len - 1e-9:
                    best, best_len, improved = cand, cand_len, True
    return best


def exact(matrix, start=0):
    """Held-Karp dynamic programming. Used as the reference in tests."""
    n = len(matrix)
    if n > EXACT_LIMIT:
        raise ValueError(f"exact method supports at most {EXACT_LIMIT} sites")
    # table[(visited, last)] = (length, order)
    table = {(1 << start, start): (0.0, (start,))}
    for _ in range(n - 1):
        nxt = {}
        for (mask, last), (length, order) in table.items():
            for j in range(n):
                if mask & (1 << j):
                    continue
                key = (mask | (1 << j), j)
                cand = (length + matrix[last][j], order + (j,))
                if key not in nxt or cand[0] < nxt[key][0]:
                    nxt[key] = cand
        table = nxt
    return list(min(table.values())[1])


@dataclass(frozen=True)
class Route:
    sites: tuple
    line_km: float      # straight-line length
    road_km: float      # estimate, not a real road distance
    hours: float        # driving + visits, estimate


def plan_route(sites, start_id=None):
    """Return the improved route through all given sites."""
    if len(sites) < 2:
        raise ValueError("choose at least two sites")
    ids = [s.id for s in sites]
    if len(set(ids)) != len(ids):
        raise ValueError("each site can be chosen only once")
    if start_id is not None and start_id not in ids:
        raise ValueError(f"unknown start site: {start_id}")
    start = ids.index(start_id) if start_id else 0
    matrix = distance_matrix(sites)
    order = two_opt(nearest_neighbour(matrix, start), matrix)
    line = route_length(order, matrix)
    road = line * ROAD_FACTOR
    hours = road / SPEED_KMH + sum(s.visit_minutes for s in sites) / 60
    return Route(tuple(sites[i] for i in order), line, road, hours)
