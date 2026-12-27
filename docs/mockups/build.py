"""Draws the three screens from the real data set. Needs: pip install playwright"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from math import cos, radians
from playwright.sync_api import sync_playwright
from heritagemap.catalog import filter_sites, load_sites
from heritagemap.routing import plan_route

S = load_sites(); OUT = Path(__file__).resolve().parent
CSS = """*{box-sizing:border-box}body{margin:0;font:15px 'Liberation Sans',Arial;color:#111;width:1100px;height:640px;display:flex;flex-direction:column;border:2px solid #333}
header{height:54px;border-bottom:1px solid #999;display:flex;align-items:center;padding:0 20px;gap:26px}header b{font-size:20px}header span:last-child{margin-left:auto}
main{flex:1;display:flex;min-height:0}aside{width:350px;padding:18px 20px;border-right:1px solid #999}h2{font-size:18px;margin:0 0 12px}label{display:block;margin:12px 0 5px;font-size:13px}
.i{border:1px solid #777;border-radius:4px;padding:8px 10px;background:#fff}.c{padding:5px 0}.b{background:#222;color:#fff;border-radius:4px;padding:10px;text-align:center;margin-top:16px}.b2{background:#fff;color:#111;border:1px solid #333}
.p{height:120px;background:#e4e4e4;display:flex;align-items:center;justify-content:center;margin-bottom:14px}svg{flex:1;background:#eef0ec}li{margin:7px 0}p{margin:8px 0;line-height:1.4}ol{padding-left:22px;margin:10px 0}"""

def draw(sites, line=False, hot=None, labels=False):
    W, H, pad = 746, 582, 80
    la = [s.lat for s in sites]; lo = [s.lon for s in sites]
    cy, cx = (min(la)+max(la))/2, (min(lo)+max(lo))/2; k = cos(radians(cy))
    z = min((W-2*pad)/((max(lo)-min(lo))*k), (H-2*pad)/(max(la)-min(la)))
    pt = [(W/2+(s.lon-cx)*k*z, H/2-(s.lat-cy)*z) for s in sites]
    o = "".join(f"<path d='M{x} 0V{H}' stroke='#dcdfd8'/>" for x in range(60, W, 95)) + "".join(f"<path d='M0 {y}H{W}' stroke='#dcdfd8'/>" for y in range(50, H, 95))
    if line: o += "<polyline fill='none' stroke='#111' stroke-width='3' points='" + " ".join(f"{x:.0f},{y:.0f}" for x, y in pt) + "'/>"
    for n, (s, (x, y)) in enumerate(zip(sites, pt), 1):
        r = 14 if line or s.id == hot else 8
        o += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r}' fill='{'#111' if line or s.id==hot else '#777'}' stroke='#fff' stroke-width='2'/>"
        if line: o += f"<text x='{x:.0f}' y='{y+5:.0f}' fill='#fff' text-anchor='middle' font-size='14'>{n}</text>"
        if labels:
            e = x > W*.62
            o += f"<text x='{x+(-20 if e else 20):.0f}' y='{y-12:.0f}' text-anchor='{'end' if e else 'start'}' font-size='14'>{s.name}</text>"
    return f"<svg viewBox='0 0 {W} {H}'>{o}<text x='12' y='{H-12}' font-size='12'>Schematic map, positions from data/sites.json</text></svg>"

def page(aside, svg):
    return f"<style>{CSS}</style><header><b>HeritageMap</b><span>Map</span><span>Thematic routes</span><span>About the data</span><span>KZ / RU / EN</span></header><main><aside>{aside}</aside>{svg}</main>"

themes = {"mausoleum": "Mausoleums", "history": "Historical figures", "nature-legend": "Nature and legends", "archaeology": "Archaeology"}
s1 = "<h2>Find heritage sites</h2><label>Search by name</label><div class=i>Name in KZ, RU or EN</div><label>Theme</label>" + "".join(f"<div class=c>&#9745; {v} ({len(filter_sites(S,k))})</div>" for k, v in themes.items()) + f"<label>District</label><div class=i>All districts &#9662;</div><p><b>{len(S)} sites found</b></p><div class=b>Build a route</div>"
b = next(s for s in S if s.id == "botagai")
s2 = f"<div class=p>Photo</div><h2>{b.name}</h2><p>{b.name_ru}</p><p><b>District:</b> {b.district}<br><b>Period:</b> {b.period}<br><b>Status:</b> source checked</p><p>{b.description}</p><p><u>Source: history-akmola.kz</u></p><div class=b>Add to route</div><div class='b b2'>Sites nearby</div>"
r = plan_route(filter_sites(S, district="Korgalzhyn"), "niyaz-bi")
s3 = "<h2>Your route</h2><ol>" + "".join(f"<li>{s.name}</li>" for s in r.sites) + f"</ol><p><b>About {r.road_km:.0f} km, {r.hours:.1f} h with visits</b></p><p>Estimate based on straight-line distances.</p><div class=b>Optimise order</div><div class='b b2'>Copy route link</div>"
korg = filter_sites(S, district="Korgalzhyn")
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1100, "height": 640}, device_scale_factor=1.6)
    for n, h in (("1_map", page(s1, draw(S))), ("2_site_card", page(s2, draw(korg, hot="botagai"))), ("3_route", page(s3, draw(r.sites, True)))):
        (OUT/f"{n}.html").write_text("<!DOCTYPE html><meta charset=utf-8>"+h, encoding="utf-8"); pg.set_content(h); pg.screenshot(path=OUT/f"{n}.png")
