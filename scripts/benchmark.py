"""Compares baseline, improved and exact routes. Run: python -m scripts.benchmark"""
import random
import statistics as st
import time

from heritagemap.catalog import load_sites
from heritagemap.geo import distance_matrix
from heritagemap.routing import exact, nearest_neighbour, route_length, two_opt

SAMPLES, SIZE, SEED = 200, 10, 42


def main():
    rng, sites = random.Random(SEED), load_sites()
    gaps = {"nearest neighbour": [], "with 2-opt": []}
    ms = []
    for _ in range(SAMPLES):
        m = distance_matrix(rng.sample(sites, SIZE))
        best = route_length(exact(m), m)
        t = time.perf_counter()
        base = nearest_neighbour(m)
        improved = two_opt(base, m)
        ms.append((time.perf_counter() - t) * 1000)
        for key, order in zip(gaps, (base, improved)):
            gaps[key].append((route_length(order, m) / best - 1) * 100)
    print(f"{SAMPLES} random selections of {SIZE} sites, seed {SEED}")
    for key, g in gaps.items():
        hit = sum(x < 1e-6 for x in g) / len(g) * 100
        print(f"{key}: mean gap {st.mean(g):.2f}%, max gap {max(g):.2f}%, optimal in {hit:.1f}%")
    print(f"median planning time {st.median(ms):.2f} ms")


if __name__ == "__main__":
    main()
