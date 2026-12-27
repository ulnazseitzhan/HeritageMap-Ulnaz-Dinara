"""Command line: python -m heritagemap --district Burabay"""
import argparse

from .catalog import filter_sites, load_sites
from .routing import plan_route


def main(argv=None):
    p = argparse.ArgumentParser(prog="heritagemap")
    p.add_argument("--theme")
    p.add_argument("--district")
    p.add_argument("--start", help="id of the first site")
    args = p.parse_args(argv)
    sites = filter_sites(load_sites(), args.theme, args.district)
    try:
        route = plan_route(sites, args.start)
    except ValueError as e:
        p.error(str(e))
    for n, s in enumerate(route.sites, 1):
        print(f"{n}. {s.name} ({s.district}, {s.period})")
    print(f"Straight-line length: {route.line_km:.1f} km")
    print(f"Estimate: {route.road_km:.1f} km by road, {route.hours:.1f} h with visits")


if __name__ == "__main__":
    main()
