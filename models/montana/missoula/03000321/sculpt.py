#!/usr/bin/env python3
"""MANUAL bespoke: Evaro School (03000321), 6688 Grooms Rd, Evaro.
Evidence read/viewed 2026-12-24: NPS Text+Photos (south/north/east/west
elevations 2001 + interiors). Text: "one-story, frame school has a side-gable
roof and historic, shed roof additions on the north and south elevations.
Cedar shakes cover the roof, and the rafter ends are exposed. A belfry, now
empty, straddles the ridgeline at the east end... narrow horizontal
clapboard siding. Rough textured stucco covers the concrete foundation...
facade (south elevation) contains six, large nine-over-nine double-hung
windows in a ribbon pattern... entry was enclosed... twelve-light wood door
with a four-light transom... east elevation... pair of six-over-six windows
centered... small louvered vent high in the gable end... north elevation...
shed-roofed teacherage... smaller shed... west end". Photos: white/cream
clapboard, dark shake roof, tall ribbon windows south, small open belfry
with pyramidal cap at east ridge, brick chimney north slope, stucco base,
entrance enclosure SE with sign. Footprint 17.7x14.8m rotated hexagon
(includes additions), area 128m2; Overture heightM 3.14 too low for eave+
roof, eave 3.7/ridge 6.1/belfry 7.6 by photo, flagged."""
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
 {'gersId':'90c46912-4856-4e36-9361-5a9e99294fe5','version':4,
  'outline':[[-114.0904811,47.0339706],[-114.0903885,47.0340485],[-114.0904484,47.0340816],[-114.0904746,47.0340595],[-114.0905556,47.0341042],[-114.0906219,47.0340484],[-114.0904811,47.0339706]]},
]
footprints.use(FOOTPRINTS, name='Evaro School')
REF="03000321"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.90,0.87,0.79), roof=(0.34,0.30,0.26), trim=(0.95,0.93,0.88), accent=(0.42,0.30,0.20))
b.colors["brick"]=(0.50,0.30,0.22)
EAVE,RIDGE=3.7,6.5  # independent review: photo roof pitch steeper
b.walls(EAVE)
# stucco foundation band
for a,c in b.edges():
    n,L=b.outward(a,c); a2=[a[0]+n[0]*0.07,a[1]+n[1]*0.07]; c2=[c[0]+n[0]*0.07,c[1]+n[1]*0.07]
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.85),b.P(a2,0.85))
# side-gable roof along principal (long) axis; hip=False, custom-ish via builder
# axis from west gable (-9.8,0.9) to east gable (7.9,0.9): ridge E-W in plan
# custom side-gable roof: ridge west-gable-mid to east-gable-mid
P=b.pts; WR=[(P[5][0]+P[4][0])/2,(P[5][1]+P[4][1])/2]; ER=[(P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2]
b.quad("roof",b.P(P[5],EAVE),b.P(P[0],EAVE),b.P(ER,RIDGE),b.P(WR,RIDGE))
b.quad("roof",b.P(P[4],EAVE),b.P(P[1],EAVE),b.P(ER,RIDGE),b.P(WR,RIDGE))
b.tri("wall",b.P(P[5],EAVE),b.P(P[4],EAVE),b.P(WR,RIDGE))
b.tri("wall",b.P(P[0],EAVE),b.P(P[1],EAVE),b.P(ER,RIDGE))
# south facade = SW long edge idx5: six ribbon windows (text)
b.face_openings(5,6,1.15,3.15,w=1.05)
# east gable edge idx0: pair of windows; north edges: teacherage windows
b.face_openings(0,2,1.3,2.9,w=0.95)
b.face_openings(1,2,1.3,2.7,w=0.9)
b.face_openings(4,2,1.3,2.7,w=0.9)
# entrance enclosure at SE (south edge east end): door + shed cap
# entrance enclosure at east end of south facade (text+photo1): protruding clad box + shed cap + door
_ea,_ec=b.edges()[5]; _en,_el=b.outward(_ea,_ec); _et=1.0  # east of the six ribbon windows, at SE corner (photo1)
_ex=_ea[0]+(_ec[0]-_ea[0])*_et+_en[0]*0.9; _ey=_ea[1]+(_ec[1]-_ea[1])*_et+_en[1]*0.9
_yaw=math.atan2(_ec[1]-_ea[1],_ec[0]-_ea[0])
b.box("wall",_ex,_ey,0,2.65,2.3,1.8,yaw=_yaw)
b.box("roof",_ex,_ey,2.65,2.85,2.6,2.1,yaw=_yaw)
b.box("door",_ex+_en[0]*0.95,_ey+_en[1]*0.95,0.05,2.35,1.0,0.14,yaw=_yaw)
# belfry straddling ridge at east end: open posts + pyramidal cap (photo1)
BX,BY=3.1,-2.4
b.box("trim",BX,BY,RIDGE-0.25,RIDGE+0.05,1.1,1.1)
for dx,dy in [(-0.42,-0.42),(0.42,-0.42),(0.42,0.42),(-0.42,0.42)]:
    b.box("trim",BX+dx,BY+dy,RIDGE,RIDGE+0.95,0.16,0.16)
b.box("accent",BX,BY,RIDGE+0.2,RIDGE+0.75,0.5,0.5)  # empty belfry core/shadow
apex=[BX,RIDGE+1.85,-BY]
cs=[[BX-0.72,BY-0.72],[BX+0.72,BY-0.72],[BX+0.72,BY+0.72],[BX-0.72,BY+0.72]]  # independent review: cap was oversized flat pyramid
for i in range(4): b.tri("roof",b.P(cs[i],RIDGE+0.95),b.P(cs[(i+1)%4],RIDGE+0.95),apex)
b.box("accent",BX,BY,RIDGE+1.85,RIDGE+2.2,0.07,0.07)
# brick chimney on north slope (photo north elevation)
b.box("brick",0.2,2.2,RIDGE-1.3,RIDGE+0.85,0.45,0.45)
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out)
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/missoula/03000321/sculpt.py","iterations":3,"independentReview":"render3 (independent): entrance enclosure massed at SE (was floating door slab), belfry cap slimmed/heightened, chimney slimmed, ridge steepened; openings quad fix via shared builder",
  "gaps":["Overture heightM 3.14 rejected as eave-only/too low; heights photo proportion","Teacherage/shed additions merged in footprint polygon; shed roofs not separately massed","Ribbon windows plain glass, 9/9 muntins not modelled"],
  "footprintMismatch":"Rotated hexagon footprint includes north additions; followed as-is, roof ridge along long axis."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["facade (south elevation) contains six, large nine-over-nine double-hung windows in a ribbon pattern","belfry, now empty, straddles the ridgeline at the east end of the building","narrow horizontal clapboard siding"]},
 "heights":{"eaveM":EAVE,"totalM":RIDGE+2.2,"heightSource":"photo proportion; Overture heightM rejected, see gaps"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/90c46912-4856-4e36-9361-5a9e99294fe5/model.gltf",
        _here.parent / "models-by-gers/90c46912-4856-4e36-9361-5a9e99294fe5.gltf",
        _repo / "public/models/montana/03000321.gltf",
        _here / "model.gltf",
        _here / "03000321.gltf",
        _here / "90c46912-4856-4e36-9361-5a9e99294fe5.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 03000321 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 03000321 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
