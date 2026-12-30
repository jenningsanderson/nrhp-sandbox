#!/usr/bin/env python3
"""Armour Cold Storage, Billings (04000670) — manual bespoke model.
Evidence (nomination Text continuation): "Measuring 64 feet by 80 feet ... two-story,
red brick warehouse resting on a raised basement"; "flat roof is covered with a new
single-ply rubber membrane and contains a matching brick penthouse and chimney";
"simple brick corbelling at the cornice and cast stone fenestration trim";
SW elevation "seventeen window openings ... flat brick headers and cast stone sills...
eight basement windows"; SE facade "ten in all with four additional basement windows"
and former loading dock "rehabilitated into an aluminum and glass storefront grid";
NW "shed roof runs the entire length ... to shelter the original loading dock";
NE party wall "did not contain any door or window openings. It now contains one window".
Photos #1 (SW) and #2 (SE) viewed: dark red brick, 8 upper / 7 lower + stone-trimmed
entry on SW, 5 upper + glass storefront grid on SE, raised basement window row,
flat parapet roof, small chimney/penthouse at rear."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, json
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'fe66489a-c413-4e9c-9057-c35f1ff566f8','version':2,
  'outline':[[-108.503829,45.7807045],[-108.5039919,45.7808682],[-108.504241,45.7807476],[-108.5040782,45.780584],[-108.503829,45.7807045]]},
]
footprints.use(FOOTPRINTS, name='Armour Cold Storage')
ROOT = _REPO
REF = "04000670"; rec = record(REF)
b = B(REF, wall=(0.48,0.24,0.18), roof=(0.30,0.29,0.28), trim=(0.82,0.78,0.70), accent=(0.2,0.2,0.2))
NE, NW, SW, SE = 0, 1, 2, 3
b.walls(1.2, 0, "stone")            # raised basement / concrete foundation
b.walls(10.4, 1.0)                  # two brick stories
b.walls(10.55, 9.9, "trim", b._offset(0.14))  # corbelled cornice band
b.flat_roof(10.55)                  # flat rubber roof + parapet
b.box("brick", b.cx-3, b.cy+3, 10.5, 12.2, 3.4, 2.8)   # brick penthouse (elevator/stair)
b.chimney(2.5, 4.5, h=12.9)

def opening_at(edge,t,w,h0,h1,mat="glass"):
    a,c=b.edges()[edge]; n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    for scale,mm,off in [(1.22,"trim",0.045),(1.0,mat,0.07)]:
        cx=a[0]+(c[0]-a[0])*t+n[0]*off; cy=a[1]+(c[1]-a[1])*t+n[1]*off
        pts=[(cx+d[0]*u*scale,cy+d[1]*u*scale,h) for u,h in [(-w/2,h0),(w/2,h0),(w/2,h1),(-w/2,h1)]]
        b.quad(mm,b.P(pts[0][:2],pts[0][2]),b.P(pts[1][:2],pts[1][2]),b.P(pts[2][:2],pts[2][2]),b.P(pts[3][:2],pts[3][2]))
# SW facade (photo #1): 9 upper, 8 lower + entry 4th from left (=17 windows, text), basement row
b.face_openings(SW, 9, 7.0, 9.2, w=1.1)
for i,t in enumerate([0.07,0.16,0.25,0.43,0.54,0.65,0.76,0.88]): opening_at(SW,t,1.1,3.2,5.6)
opening_at(SW,0.34,1.25,0.9,5.0,"door")
b.face_openings(SW, 8, 0.4, 1.05, w=0.9)
# SE facade (photo #2): 6 upper, 2+2 lower windows flanking central glass storefront (=10 windows, text)
b.face_openings(SE, 6, 7.0, 9.2, w=1.1)
for t in (0.10,0.24,0.76,0.90): opening_at(SE,t,1.1,3.0,5.4)
opening_at(SE,0.50,5.2,1.25,4.7,"glass")  # former loading dock, aluminum/glass grid
b.face_openings(SE, 4, 0.4, 1.05, w=0.9)
# NW railroad elevation: loading-dock shed roof + windows
b.porch(NW, width_frac=0.95, h=4.4, depth=2.2)
b.face_openings(NW, 6, 7.0, 9.2, w=1.1)
b.face_openings(NW, 5, 2.6, 4.9, w=1.1, door_at=2)
# NE former party wall: single window
b.face_openings(NE, 1, 6.5, 8.7, w=1.1)
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/yellowstone/04000670/sculpt.py", "iterations": 3,
   "gaps": ["footprint sides 22.1/23.5m vs nomination 64x80ft (19.5x24.4m): long side matches, short side ~2.6m wide",
            "corbelling simplified to trim band", "loading-dock brackets not modeled"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["two-story, red brick warehouse resting on a raised basement", "flat roof ... contains a matching brick penthouse and chimney",
     "seventeen window openings are regularly spaced throughout the southwest elevation",
     "shed roof runs the entire length of this elevation to shelter the original loading dock area"]},
 "form": {"stories": 2, "roof": "flat with parapet, rubber membrane", "material": "red brick, cast stone trim"},
 "heights": {"eaveM": 10.55, "totalM": 12.9, "overtureHeightM": rec["match"]["heightM"], "heightSource": "Overture heightM 11.58 (parapet), penthouse/chimney above per nomination"},
 **stats}
meta["independentReview"] = {"verdict": "fixed", "held": False, "footprintMismatch": True, "footprintAssessment": "Honest minor mismatch, same building: address 1 S Broadway + OSM source, polygon 22.1x23.5m vs nomination 64x80ft (19.5x24.4m); short side ~2.6m wide, not wrong building.", "fixes": ["SE facade corrected to photo/text: 6 upper + 2+2 lower windows flanking central glass storefront (was 5 upper + 3 huge glass slabs)", "SW corrected to 9 upper + 8 lower + entry 4th (17 windows, text; was 8+8)", "penthouse shrunk", "basement windows enlarged"], "remaining": ["footprint short side oversized", "corbelling simplified", "NW loading-dock shed posts approx"]}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)

# 2026-12-29 county-package redo (04000670 — Armour Cold Storage): the write above puts this
# building at a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
