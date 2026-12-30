#!/usr/bin/env python3
"""MANUAL bespoke: Eureka Community Hall (85003236), Cliff St, Eureka, 1942 WPA.
Evidence read/viewed 2026-12-24: NPS Text+Photos (looking east/north/south
1983 + interiors). Text: "large, one story, log structure... expansive,
gently pitched, clipped gable roof is covered with cedar shingles...
Hand-peeled logs... lower portion of the walls were laid in typical
horizontal, cribbing, with log verticals set at the corners and at regular
intervals down the length of the walls. The center portion of the sides of
the building feature rows of vertically placed logs and the clipped gable
ends are finished with cedar shingles... concrete foundation and full
basement... 22'x42' stage... 64'x42' auditorium... 20'x42' meeting room...
three entrances... window openings have been boarded over". Photos: very
dark brown log walls, low clipped-gable (jerkinhead) shingle roof, double
doors centred in gable end with entry stairs, boarded rectangular windows,
lower side wing (meeting room) with own shallow roof, small chimney,
exposed basement at downhill end. Footprint 26.2x30.6m rotated/notched,
518m2, Overture heightM 7.12 taken as ridge; eave 4.6 by photo."""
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
 {'gersId':'a1fef2a0-1e05-4b2c-8176-256531cfb43f','version':2,
  'outline':[[-115.050728,48.879672],[-115.050811,48.879924],[-115.051004,48.879897],[-115.050984,48.879836],[-115.051086,48.879822],[-115.051044,48.879692],[-115.050929,48.879708],[-115.050909,48.879647],[-115.050728,48.879672]]},
]
footprints.use(FOOTPRINTS, name='Eureka Community Hall')
REF="85003236"; rec=record(REF); gers=rec["match"]["gers"]
b=B(REF, wall=(0.34,0.24,0.16), roof=(0.30,0.25,0.20), trim=(0.45,0.33,0.22), accent=(0.25,0.18,0.12))
EAVE,RIDGE=4.3,8.3  # independent review: render2 roof read as flat pyramid; photo clipped-gable ridge is high/long (heightM 7.12 rejected as ridge)
b.walls(EAVE)
# horizontal log banding (subtle, dark) + vertical log posts at intervals
for h in (0.8,1.6,2.4,3.2,4.0):
    for a,c in b.edges():
        n,L=b.outward(a,c); a2=[a[0]+n[0]*0.05,a[1]+n[1]*0.05]; c2=[c[0]+n[0]*0.05,c[1]+n[1]*0.05]
        b.quad("accent",b.P(a2,h),b.P(c2,h),b.P(c2,h+0.1),b.P(a2,h+0.1))
for a,c in b.edges():
    L=math.hypot(c[0]-a[0],c[1]-a[1]); n,_=b.outward(a,c)
    for t in [i/6 for i in range(7)]:
        px=a[0]+(c[0]-a[0])*t+n[0]*0.04; py=a[1]+(c[1]-a[1])*t+n[1]*0.04
        if L>6: b.box("trim",px,py,0,EAVE,0.22,0.22)
# clipped-gable roof: principal axis from footprint, hip=True gives clipped ends
# custom clipped-gable: long ridge along principal axis, each eave edge quad to
# its clamped ridge projection -> small clipped (jerkinhead) ends, not a pyramid
# footprint analysis: main block long axis NNW-SSE, ridge offset to main-block
# centre (perp -5.3 from centroid); side wing (west) gets its own lower roof.
_ax=[-0.21,0.98]; _perp=[-0.98,-0.21]; _rc=[b.cx+_perp[0]*-5.3,b.cy+_perp[1]*-5.3]
_r1=[_rc[0]-_ax[0]*11,_rc[1]-_ax[1]*11]; _r2=[_rc[0]+_ax[0]*11,_rc[1]+_ax[1]*11]
def _proj(p):
    _t=max(0.0,min(1.0,((p[0]-_r1[0])*(_r2[0]-_r1[0])+(p[1]-_r1[1])*(_r2[1]-_r1[1]))/484.0))
    return [_r1[0]+(_r2[0]-_r1[0])*_t,_r1[1]+(_r2[1]-_r1[1])*_t]
for _i in (0,1,6,7):  # main-block edges only
    _a,_c=b.edges()[_i]
    b.quad("roof",b.P(_a,EAVE),b.P(_c,EAVE),b.P(_proj(_c),RIDGE),b.P(_proj(_a),RIDGE))
# clipped-gable end walls (cedar shingle, text): truncated triangles N+S
for _sgn in (1,-1):
    _cen=[_rc[0]+_ax[0]*13.2*_sgn,_rc[1]+_ax[1]*13.2*_sgn]
    _top=[_rc[0]+_ax[0]*11.5*_sgn,_rc[1]+_ax[1]*11.5*_sgn]
    _l=[_cen[0]+_perp[0]*7,_cen[1]+_perp[1]*7]; _r=[_cen[0]-_perp[0]*7,_cen[1]-_perp[1]*7]
    _tl=[_top[0]+_perp[0]*2.6,_top[1]+_perp[1]*2.6]; _tr=[_top[0]-_perp[0]*2.6,_top[1]-_perp[1]*2.6]
    b.quad("trim",b.P(_l,EAVE),b.P(_r,EAVE),b.P(_tr,RIDGE-1.1),b.P(_tl,RIDGE-1.1))
# meeting-room wing lower roof slab, sloping down to west outer edge
_w=b.pts
b.quad("roof",b.P(_w[3],5.7),b.P(_w[6],5.7),b.P(_w[5],EAVE+0.15),b.P(_w[4],EAVE+0.15))
# main west roof slope down to wing junction line (perp=2 from centroid)
_wl=[b.cx+_perp[0]*2-_ax[0]*14.3,b.cy+_perp[1]*2-_ax[1]*14.3]
_wr=[b.cx+_perp[0]*2+_ax[0]*14.3,b.cy+_perp[1]*2+_ax[1]*14.3]
b.quad("roof",b.P(_wl,EAVE),b.P(_wr,EAVE),b.P(_r2,RIDGE),b.P(_r1,RIDGE))
# boarded windows + double-door entrances on long/gable edges
edges=sorted(range(len(b.edges())),key=lambda i:-math.hypot(b.edges()[i][1][0]-b.edges()[i][0][0],b.edges()[i][1][1]-b.edges()[i][0][1]))
for idx in edges[:4]:
    b.face_openings(idx,4,1.5,3.1,w=1.15,mat="accent")  # boarded over (text)
front=1  # north gable end: main double-door entrance (photos looking east/north)
b.face_openings(front,1,0.05,2.6,w=1.9,door_at=0)
b.porch(front,width_frac=0.16,h=3.0,depth=1.7)  # entry stair/landing suggestion
b.face_openings(7,1,0.05,2.6,w=1.9,door_at=0)  # south gable entrance
b.face_openings(4,1,0.05,2.4,w=1.1,door_at=0)  # meeting-room side entrance (text: three entrances)
# concrete foundation / exposed basement band
for a,c in b.edges():
    n,L=b.outward(a,c); a2=[a[0]+n[0]*0.07,a[1]+n[1]*0.07]; c2=[c[0]+n[0]*0.07,c[1]+n[1]*0.07]
    b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,0.7),b.P(a2,0.7))
# small chimney (photo looking south, on side wing roof)
b.box("stone",-8.0,3.0,4.6,7.0,0.75,0.75)  # meeting-room fireplace chimney, side wing (photo looking south)
out=ROOT/f"models/montana/by-gers/{gers}/model.gltf"; stats=b.write(out); Path(__file__).with_name("candidate.gltf").write_bytes(out.read_bytes())  # own model for county_package legacy lookup
meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"]},
 "match":{"evidence":rec["match"]["evidence"],"distanceM":rec["match"]["distanceM"],"road":rec["match"]["addr"],"sources":rec["match"]["sources"],"osmRecordIds":rec["match"]["osmRecordIds"],"heightM":rec["match"]["heightM"],"areaM2":rec["match"]["areaM2"]},
 "bestModel":{"manual":True,"method":"manual-bespoke-sculpted from nomination text+photos viewed","script":f"models/montana/lincoln/85003236/sculpt.py","iterations":3,"independentReview":"render3 (independent): clipped-gable roof rebuilt with long ridge (was flat pyramid), windows boarded, chimney to side wing; openings quad fix via shared builder",
  "gaps":["Meeting-room side wing merged in footprint; modelled as one mass with clipped-gable roof","Vertical-log centre wall sections suggested by posts/banding, not individual logs","Boarded windows shown as dark glass; entrance compass from longest edges, photo captions east/north/south not fully reconciled with rotated footprint"],
  "footprintMismatch":"Rotated notched footprint 26.2x30.6m followed; auditorium+stage+meeting room dims (86ft x 62ft) roughly consistent."},
 "materials":{"textUrl":rec["nominationTextUrl"],"photosUrl":rec["nominationPhotosUrl"],"assetUrl":rec["nrhpUrl"],
  "evidenceQuotes":["expansive, gently pitched, clipped gable roof is covered with cedar shingles","center portion of the sides of the building feature rows of vertically placed logs","window openings have been boarded over"]},
 "heights":{"eaveM":EAVE,"totalM":RIDGE+0.7,"heightSource":"Overture heightM as ridge; eave photo proportion"},**stats}
Path(str(out).replace("model.gltf","metadata.json")).write_text(json.dumps(meta,indent=1))
print(REF,stats)
