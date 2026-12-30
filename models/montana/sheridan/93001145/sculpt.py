#!/usr/bin/env python3
"""MANUAL bespoke: Rocky Valley Lutheran Church (93001145), Dooley.
Evidence read/viewed 2026-12-24: NPS Text+Photos (5 photos). Text: "building
faces west... rectangular structure, measuring approximately 28' by 40', with
an end-gable roof... wood-framed, with clapboard siding and a concrete
foundation. The roof is surfaced with wood shingles. The primary facade is
marked by a square, central vestibule/bell tower with an octagonal spire...
double entry doors beneath a pair of two-light transoms... round window
opening centered above the entry doors, and three Gothic window openings in
the lantern of the steeple. Both the north and south walls... four
evenly-spaced Gothic window openings"; exterior chimney east wall now gone;
"weathered and largely without paint". Photos confirm: tall narrow Gothic
lancets, tower projecting west of gable front, octagonal spire, louvered/
open belfry arches, weathered grey-brown boards, dark shingle roof, plain
east gable (photo4, chimney scar strip). Footprint 14.7x9.5m (text 12.2x8.5
+ tower) followed; no Overture height - eave 4.3/ridge 7.6/tower 9.2/spire
12.4 by photo proportion."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, os, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7cac015b-0bba-433f-9015-497d60c61476','version':4,
  'outline':[[-104.388737,48.881626],[-104.388536,48.881626],[-104.388536,48.881712],[-104.388737,48.881712],[-104.388737,48.881626]]},
]
footprints.use(FOOTPRINTS, name='Rocky Valley Lutheran Church')
REF="93001145"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.55,0.47,0.38), roof=(0.32,0.28,0.24), trim=(0.72,0.66,0.55), accent=(0.30,0.24,0.18))
EAVE,RIDGE=4.3,7.6
b.walls(EAVE)
# custom end-gable roof, ridge E-W at y=0.95 (builder infill covers facades)
for y0 in (-4.15,6.05):
    b.quad("roof",b.P([-6.25,y0],EAVE),b.P([9.15,y0],EAVE),b.P([9.15,0.95],RIDGE),b.P([-6.25,0.95],RIDGE))
for x in (-5.9,8.8):
    b.tri("wall",b.P([x,-3.8],EAVE),b.P([x,5.7],EAVE),b.P([x,0.95],RIDGE))
# edges:0 south,1 east,2 north,3 west. Four Gothic windows N+S (text+photos)
b.face_openings(0,4,1.15,3.7,w=0.8,arch=True)
b.face_openings(2,4,1.15,3.7,w=0.8,arch=True)
# square central vestibule/bell tower projecting west of front gable
TX,TY,TW=-5.4,0.95,2.9  # independent review: tower was wholly outside footprint; now projects ~1m west of gable front   # plan centre (west edge x=-5.9), width
b.box("wall",TX,TY,0,9.2,TW,TW)
b.box("trim",TX,TY,5.9,6.15,TW+0.35,TW+0.35)   # tower stage band (photo)
b.box("trim",TX,TY,8.85,9.2,TW+0.45,TW+0.45)   # belfry cornice
# belfry Gothic openings W/N/S (three lantern openings, text)
b.box("glass",TX-TW/2-0.04,TY,7.0,8.7,0.1,0.95)
b.box("glass",TX,TY+TW/2+0.04,7.0,8.7,0.95,0.1)
b.box("glass",TX,TY-TW/2-0.04,7.0,8.7,0.95,0.1)
# octagonal spire
apex=[TX,13.1,-TY]; ring=[]
for i in range(8):
    a=math.pi/8+i*math.pi/4
    ring.append([TX+1.42*math.cos(a),TY+1.42*math.sin(a)])
for i in range(8): b.tri("roof",b.P(ring[i],9.2),b.P(ring[(i+1)%8],9.2),apex)
b.box("accent",TX,TY,13.1,13.6,0.09,0.09)  # finial
# west entry: double doors + transom + round window above (photo3)
b.box("door",TX-TW/2-0.05,TY,0.05,2.5,0.12,1.7)
b.box("glass",TX-TW/2-0.05,TY,2.55,3.05,0.12,1.7)
b.box("glass",TX-TW/2-0.05,TY,4.55,5.35,0.12,0.8)  # round window (squared in low-poly)
# concrete foundation plinth
for a,c in b.edges():
    n,L=b.outward(a,c); a2=[a[0]+n[0]*0.08,a[1]+n[1]*0.08]; c2=[c[0]+n[0]*0.08,c[1]+n[1]*0.08]
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.55),b.P(a2,0.55))
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out)
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/sheridan/93001145/sculpt.py","iterations":4,"independentReview":"render3 (independent): tower pulled onto footprint, spire narrowed/heightened to photo, lancets lengthened; openings quad fix via shared builder",
  "gaps":["No Overture height; heights by photo proportion","Round tower window squared at this polygon count","East exterior chimney 'now gone' per text - omitted, scar strip not modelled","Weathered unpainted colour from text; photos B&W"],
  "footprintMismatch":"Footprint 14.7x9.5m vs text 40x28ft (12.2x8.5m): ML polygon likely includes tower projection; followed as-is, tower placed at west edge."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["square, central vestibule/bell tower with an octagonal spire","Both the north and south walls of the main building mass contain four evenly-spaced Gothic window openings","clapboard siding and a concrete foundation. The roof is surfaced with wood shingles"]},
 "heights":{"eaveM":EAVE,"totalM":13.15,"heightSource":"photo proportion; no Overture height"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
