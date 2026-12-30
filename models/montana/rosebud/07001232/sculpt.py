#!/usr/bin/env python3
"""MANUAL bespoke St Philip's Episcopal Church 07001232. TEXT ONLY: Photos PDF is NPS not-digitized placeholder (viewed p.1).
S7: faces south, 1-story rectangular square-notched log, concrete foundation, steep front-gable metal roof, square hip-roofed bell tower at south end of ridge, tall stovepipe low south side west slope, white shingled south gable (straight/scalloped tiers), clapboard north gable, white trim, dark brown logs/daubing, centered gabled log entry, sidelights+2 transoms, 2 double-hung windows each E/W with white stained glass + gothic arch/red surround, north no openings.
Footprint OSM 7.3x13.5m rotated NNE + entry protrusion offset east in polygon vs text centered entry (flagged; centered per text). Eave3.6 ridge7.0 tower9.62 (manifest total retained; no Overture height)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))

import math,sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from manual_lib import Builder,footprint,write_model,P
import footprints
FOOTPRINTS=[
 {'gersId':'3be83b52-0116-4e78-a061-ad43e01cd220','version':1,
  'outline':[[-106.4404226,46.2757978],[-106.4404816,46.2759135],[-106.4405713,46.2758917],[-106.4405125,46.2757762],[-106.4404867,46.2757825],[-106.4404776,46.2757647],[-106.4404346,46.2757751],[-106.4404436,46.2757927],[-106.4404226,46.2757978]]},
]
footprints.use(FOOTPRINTS)

REF,GERS="07001232","3be83b52-0116-4e78-a061-ad43e01cd220"
EU=(0.946,0.325);EV=(-0.325,0.946);O=(2.07,-5.89)
def T(u,v):return [O[0]+u*EU[0]+v*EV[0],O[1]+u*EU[1]+v*EV[1]]
def S(a,b,c,d):return T(a,b),T(c,d)
def build():
 pts,_=footprint(GERS);B=Builder(pts);g=B.g;E,R=3.6,7.0
 faces={"south":S(-3.65,0,3.65,0),"east":S(3.65,0,3.65,13.5),"north":S(3.65,13.5,-3.65,13.5),"west":S(-3.65,13.5,-3.65,0)}
 for seg in faces.values():
  B.wall(seg[0],seg[1],E,"wall");B.strip(seg[0],seg[1],0,0.42,"roof",0.08)
  for h in [0.75,1.15,1.55,1.95,2.35,2.75,3.15]:B.strip(seg[0],seg[1],h,h+0.07,"roof",0.03)  # log courses/daubing shadow
 # steep front-gable roof, ridge N-S (v), white gable triangles
 B.roof_quad("roof",(T(3.95,-0.3),E),(T(3.95,13.8),E),(T(0,13.8),R),(T(0,-0.3),R))
 B.roof_quad("roof",(T(-3.95,13.8),E),(T(-3.95,-0.3),E),(T(0,-0.3),R),(T(0,13.8),R))
 for v in (0,13.5):g.triangle("trim",P(T(-3.65,v),E),P(T(3.65,v),E),P(T(0,v),R))
 # shingle tiers south gable: horizontal white strips narrowing
 for i,h in enumerate([4.0,4.55,5.1,5.65,6.2]):
  w=3.65*(R-h)/(R-E);seg=S(-w,-0.06,w,-0.06);B.strip(seg[0],seg[1],h,h+0.07,"roof",0.02)
 # centered gabled log entry
 ef={"front":S(-1.6,-1.9,1.6,-1.9),"east":S(1.6,-1.9,1.6,0),"west":S(-1.6,0,-1.6,-1.9)}
 for seg in ef.values():
  B.wall(seg[0],seg[1],2.6,"wall");B.strip(seg[0],seg[1],0,0.35,"roof",0.06)
 B.roof_quad("roof",(T(1.85,-2.15),2.6),(T(1.85,0.1),2.6),(T(0,0.1),3.85),(T(0,-2.15),3.85))
 B.roof_quad("roof",(T(-1.85,0.1),2.6),(T(-1.85,-2.15),2.6),(T(0,-2.15),3.85),(T(0,0.1),3.85))
 g.triangle("trim",P(T(-1.6,-1.9),2.6),P(T(1.6,-1.9),2.6),P(T(0,-1.9),3.85))
 f=ef["front"]
 B.rect(f[0],f[1],0.5,1.0,0.15,2.25,mat="roof",mullions=0)  # wood door
 for t in (0.22,0.78):B.rect(f[0],f[1],t,0.55,0.35,2.25,mat="trim",mullions=0) # plywood sidelights
 for t in (0.35,0.65):B.rect(f[0],f[1],t,0.7,2.32,2.58,mat="accent",mullions=0) # transoms
 B.steps(f[0],f[1],0.5,w=2.0,top=0.3,n=2)
 # side windows 2 each, gothic-arch stained glass
 for name in ("east","west"):
  seg=faces[name]
  for t in (0.33,0.67):B.gothic(seg[0],seg[1],t,0.95,1.15,3.05)
 # bell tower square at south ridge, hip/pyramid roof
 tu,tv,w=0,1.35,0.85
 for seg in [S(-w,tv-w,w,tv-w),S(w,tv-w,w,tv+w),S(w,tv+w,-w,tv+w),S(-w,tv+w,-w,tv-w)]:
  B.wall(seg[0],seg[1],8.35,"trim",5.9,0);B.gothic(seg[0],seg[1],0.5,0.8,6.9,8.15,mat="roof")
  B.strip(seg[0],seg[1],8.3,8.5,"wall",0.12)
 apex=T(0,tv)
 for a,b in [((-w,tv-w),(w,tv-w)),((w,tv-w),(w,tv+w)),((w,tv+w),(-w,tv+w)),((-w,tv+w),(-w,tv-w))]:
  g.triangle("roof",P(T(*a),8.5),P(T(*b),8.5),P(apex,9.62))
 # stovepipe low south west slope
 c=T(-2.3,2.6);g.cylinder("roof",[c[0],4.6,-c[1]],0.14,3.0,segments=10)
 return B
if __name__=="__main__":
 write_model(REF,"St. Philip's Episcopal Church",GERS,build(),[0.23,0.14,0.09,1],[0.38,0.40,0.42,1],[0.82,0.88,0.86,1],3.6,9.62,"Manual bespoke TEXT ONLY (Photos PDF NPS not-digitized placeholder). Dark-brown square-notched log, steep front gable, white shingled south gable, centered gabled log entry, hip-roofed bell tower south ridge 9.62m, 2 gothic stained windows each side, north blank. Footprint entry offset vs text centered flagged. No generator/photo textures.",texture="clapboard")
