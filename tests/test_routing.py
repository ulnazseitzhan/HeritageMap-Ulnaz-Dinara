import random
import time
from itertools import permutations

import pytest

from heritagemap.__main__ import main
from heritagemap.catalog import load_sites
from heritagemap.geo import distance_matrix
from heritagemap.routing import (exact, nearest_neighbour, plan_route,
                                 route_length, two_opt)


@pytest.fixture
def sites():
    return load_sites()


def test_every_site_is_visited_once(sites):
    route = plan_route(sites)
    assert sorted(s.id for s in route.sites) == sorted(s.id for s in sites)


def test_start_site_is_kept(sites):
    assert plan_route(sites, "botagai").sites[0].id == "botagai"


def test_exact_matches_brute_force(sites):
    m = distance_matrix(sites[:7])
    brute = min(route_length((0, *p), m) for p in permutations(range(1, 7)))
    assert route_length(exact(m), m) == pytest.approx(brute)


def test_two_opt_is_never_worse_than_baseline(sites):
    rng = random.Random(1)
    for _ in range(50):
        m = distance_matrix(rng.sample(sites, 10))
        base = nearest_neighbour(m)
        assert route_length(two_opt(base, m), m) <= route_length(base, m) + 1e-9


def test_two_opt_removes_a_crossing():
    # corners of a square: 0-(0,0) 1-(1,1) 2-(1,0) 3-(0,1)
    pts = [(0, 0), (1, 1), (1, 0), (0, 1)]
    m = [[((a - c) ** 2 + (b - d) ** 2) ** .5 for c, d in pts] for a, b in pts]
    assert route_length(two_opt([0, 1, 2, 3], m), m) == pytest.approx(3)


def test_full_catalogue_is_planned_under_two_seconds(sites):
    t = time.perf_counter()
    plan_route(sites)
    assert time.perf_counter() - t < 2


@pytest.mark.parametrize("count", [0, 1])
def test_too_few_sites_is_an_error(sites, count):
    with pytest.raises(ValueError, match="at least two"):
        plan_route(sites[:count])


def test_unknown_start_is_an_error(sites):
    with pytest.raises(ValueError, match="unknown start"):
        plan_route(sites, "nowhere")


def test_repeated_site_is_an_error(sites):
    with pytest.raises(ValueError, match="only once"):
        plan_route([sites[0], sites[0]])


def test_command_line_prints_route(capsys):
    main(["--district", "Burabay", "--start", "okzhetpes"])
    out = capsys.readouterr().out
    assert out.startswith("1. Mount Okzhetpes") and "km by road" in out
