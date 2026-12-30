#!/usr/bin/env python3
"""MANUAL bespoke: W. C. Child Ranch (77000819) - MATCHED BUILDING ONLY.
Evidence read/viewed 2026-12-24: NPS Text+Photos (octagonal house, cook
house, granary, main barn & 'L' shaped shed, ice house). The accepted
Overture footprint is a long bent L strip (43.6x76.0m bbox, 570m2, 0m from
NRHP point, 'complex 4 bldgs'), which matches the L-SHAPED SHED, not the
octagonal house (20ft/side) or 100ft-square barn. Text: "Running north of
the cook house/dining hall is a unique 'L' shaped shed. A native field stone
wall, eight feet tall, runs north for 230 feet and from there runs east for
70 feet. A lean-to roof extends east and south of these walls respectively,
and thus provides the protection for cattle from prevailing winter winds."
230ft=70m north leg + 70ft=21m east leg matches footprint legs. Photo4
shows barn centre with north end of shed at right, low lean-to roof.
Model: field-stone walls (8ft=2.44m outer wall, lean-to rising to ~3.6m at
stone wall, sloping down east/south to ~2.2m open side), dark standing-seam/
tin roof (text: buildings originally tin plate standing seam), stone grey-
brown with brick-red mortar accent band, sparse openings on inner faces
(undocumented - kept minimal, flagged). Other ranch buildings NOT modelled."""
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
 {'gersId':'ac67d3c9-d6ca-46a4-b1e6-2682474693b3','version':4,
  'outline':[[-111.9128665,46.5677817],[-111.9127918,46.5677713],[-111.9126077,46.5684005],[-111.9123112,46.5683595],[-111.9122972,46.5684073],[-111.9126684,46.5684587],[-111.9128665,46.5677817]]},
]
footprints.use(FOOTPRINTS, name='Child, W. C., Ranch')
REF="77000819"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.52,0.47,0.40), roof=(0.36,0.34,0.32), trim=(0.55,0.30,0.22), accent=(0.30,0.24,0.18))
b.colors["brick"]=(0.52,0.30,0.22)
WALL,LEAN=2.44,3.6
# independent review: lean-to shed is OPEN on inner (east/south) side - stone wall only on outer edges 4,5 + ends 0,3; posts carry low inner edge
for _i in (0,3,4,5):
    _a,_c=b.edges()[_i]; b.quad("wall",b.P(_a,0),b.P(_c,0),b.P(_c,WALL),b.P(_a,WALL))
for _i in (1,2):
    _a,_c=b.edges()[_i]; _L=((_c[0]-_a[0])**2+(_c[1]-_a[1])**2)**0.5; _n=max(2,int(_L//6))
    for _k in range(_n+1):
        _t=_k/_n; b.box("accent",_a[0]+(_c[0]-_a[0])*_t,_a[1]+(_c[1]-_a[1])*_t,0,2.2,0.28,0.28)
# lean-to roof slabs: north leg high at west stone wall (edge5) sloping
# down east to inner edge1; east leg high at north wall (edge4) down south
# to inner edge2. (Fan-to-centroid in render1 read as a flat cap - replaced.)
P=b.pts
b.quad("roof",b.P(P[5],LEAN),b.P(P[0],LEAN),b.P(P[1],2.2),b.P(P[2],2.2))
b.quad("roof",b.P(P[4],LEAN),b.P(P[5],LEAN),b.P(P[2],2.2),b.P(P[3],2.2))
for a,bb,h in [(P[5],P[0],LEAN),(P[4],P[5],LEAN),(P[1],P[2],2.2),(P[2],P[3],2.2)]:
    b.quad("roof",b.P(a,WALL),b.P(bb,WALL),b.P(bb,h),b.P(a,h))
# stone-wall cap / red mortar accent line along outer wall top
for a,bb in b.edges():
    n,L=b.outward(a,bb); a2=[a[0]+n[0]*0.06,a[1]+n[1]*0.06]; c2=[bb[0]+n[0]*0.06,bb[1]+n[1]*0.06]
    b.quad("trim",b.P(a2,WALL-0.25),b.P(c2,WALL-0.25),b.P(c2,WALL),b.P(a2,WALL))
# independent review: invented inner doors/windows removed - nomination documents no shed openings; inner side is open lean-to
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out); Path(__file__).with_name("candidate.gltf").write_bytes(out.read_bytes())  # own model for county_package legacy lookup
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed; matched building only","script":f"models/montana/jefferson/77000819/sculpt.py","iterations":3,"independentReview":"render3 (independent): SHED-ONLY flag retained; inner walls/invented openings removed, open lean-to on posts per text; openings quad fix via shared builder","verdict":"flagged shed-only - not the octagonal house/barn complex",
  "gaps":["COMPLEX: octagonal house/barn/cook house/granary/ice house NOT modelled - matched footprint is L-shaped shed only","Lean-to roof slope approximated by vertex heights; inner openings undocumented in nomination, kept sparse","No Overture height; 8ft stone wall from text, lean-to top estimated"],
  "footprintMismatch":"SEVERE for ranch as a whole, good for shed: L-strip footprint 70m+21m legs matches text 230ft north + 70ft east stone walls. Parent should not present this as the octagonal house."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["native field stone wall, eight feet tall, runs north for 230 feet and from there runs east for 70 feet","lean-to roof extends east and south of these walls respectively","originally had tin plate, standing seam roofing"]},
 "heights":{"eaveM":WALL,"totalM":LEAN,"heightSource":"nomination 8ft wall; lean-to top estimated"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)
