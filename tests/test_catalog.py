from dataclasses import replace

import pytest

from heritagemap.catalog import filter_sites, load_sites, nearby, validate
from heritagemap.geo import haversine_km


@pytest.fixture
def sites():
    return load_sites()


def test_dataset_loads_with_sources(sites):
    assert len(sites) >= 20
    assert all(s.source for s in sites)


def test_one_degree_of_latitude_is_about_111_km():
    assert haversine_km(51, 70, 52, 70) == pytest.approx(111.2, abs=0.1)


def test_distance_is_symmetric_and_zero_to_itself():
    assert haversine_km(51, 70, 53, 69) == pytest.approx(haversine_km(53, 69, 51, 70))
    assert haversine_km(51, 70, 51, 70) == 0


def test_filter_by_theme_and_district(sites):
    found = filter_sites(sites, theme="nature-legend", district="Burabay")
    assert {s.id for s in found} == {"kenesary-cave", "okzhetpes"}


def test_filter_without_match_is_empty(sites):
    assert filter_sites(sites, theme="castle") == []


def test_nearby_returns_nearest_first(sites):
    found = nearby(sites, 53.086861, 70.247056, 5)
    assert [s.id for s in found] == ["okzhetpes", "abylai-glade", "kenesary-cave"]


def test_swapped_coordinates_are_rejected(sites):
    bad = replace(sites[0], lat=sites[0].lon, lon=sites[0].lat)
    with pytest.raises(ValueError, match="outside"):
        validate([bad])


def test_duplicate_ids_are_rejected(sites):
    with pytest.raises(ValueError, match="duplicate"):
        validate([sites[0], sites[0]])


def test_missing_source_is_rejected(sites):
    with pytest.raises(ValueError, match="source"):
        validate([replace(sites[0], source="")])
