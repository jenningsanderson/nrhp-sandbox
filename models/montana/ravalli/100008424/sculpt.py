#!/usr/bin/env python3
"""MANUAL bespoke: Como School (100008424), Darby vicinity, listed 2022-11-22.
NPS Text/Photos PDFs return 'Unknown Asset' PNG (not digitized) - verified
2026-12-17. Evidence instead: Montana Historical Society Historic Montana
item 3450 sign text + 4 nomination-sourced photos viewed (Mar 2022, Janene
Caywood; undated original-construction photo). Evidence: 1902 school, white
clapboard, steep gable roof (now tan standing-seam metal), gabled cloakroom
added to east front 1910-11 with square louvered bell tower, separate
entrances; single band of windows on north wall (6 tall 6/6 in photo),
south wall blank (blackboards), east front centre door flanked by 2 windows,
external brick chimney on west gable. Footprint ML rectangle 12.4x8.7m used
for main block; cloakroom inset narrower than footprint east edge (photo),
flagged. Heights by photo proportion: eave 3.8, main ridge 7.0, tower 9.6;
Overture ML height 3.23 rejected as below eave (flagged). Teacherage/
outhouses in text not in footprint, not modeled.
Local: x east (front), y north. Main x[-6.2,2.8] y[-4.35,4.35];
cloakroom x[2.8,6.2] y[-3.0,3.0]."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'0236ca5d-649b-4900-a9f3-667070ee7a83','version':4,
  'outline':[[-114.1761181,46.090631],[-114.1759572,46.0906332],[-114.1759595,46.0907123],[-114.1761204,46.09071],[-114.1761181,46.090631]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100008424", "0236ca5d-649b-4900-a9f3-667070ee7a83"
EAVE, RIDGE, TOWER = 3.8, 7.0, 9.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block walls
    B.wall([-6.2,-4.35],[2.8,-4.35],EAVE)          # south (blank)
    B.wall([2.8,4.35],[-6.2,4.35],EAVE)            # north (window band)
    B.wall([-6.2,4.35],[-6.2,-4.35],EAVE)          # west gable end
    B.wall([2.8,-4.35],[2.8,-3.0],EAVE); B.wall([2.8,3.0],[2.8,4.35],EAVE)
    for seg in [([-6.2,-4.35],[2.8,-4.35]),([2.8,4.35],[-6.2,4.35]),([-6.2,4.35],[-6.2,-4.35])]:
        B.strip(seg[0],seg[1],0,0.35,"trim",0.05)   # foundation/skirt
        B.strip(seg[0],seg[1],EAVE-0.22,EAVE,"trim",0.07)  # eave frieze
    B.gable(-6.2,2.8,-4.35,4.35,EAVE,RIDGE,axis="x",over=0.35)
    # cloakroom (east front, narrower, lower)
    CE, CR = 3.2, 5.5
    B.wall([2.8,-3.0],[6.2,-3.0],CE); B.wall([6.2,3.0],[2.8,3.0],CE)
    B.wall([6.2,-3.0],[6.2,3.0],CE)
    for seg in [([2.8,-3.0],[6.2,-3.0]),([6.2,3.0],[2.8,3.0]),([6.2,-3.0],[6.2,3.0])]:
        B.strip(seg[0],seg[1],0,0.35,"trim",0.05)
        B.strip(seg[0],seg[1],CE-0.2,CE,"trim",0.07)
    B.gable(2.8,6.2,-3.0,3.0,CE,CR,axis="x",over=0.3)
    # north window band: 6 tall windows
    for i in range(6):
        x = -5.2 + i*1.45
        B.rect([2.8,4.35],[-6.2,4.35],(2.8-x)/9.0,0.85,1.05,2.95,mullions=0)
    # east front: centre door + 2 windows, sign panel in gable
    f = ([6.2,-3.0],[6.2,3.0])
    B.door(f[0],f[1],0.5,w=1.0,h0=0.18,h1=2.35,transom=True)
    B.steps(f[0],f[1],0.5,w=1.6,top=0.18,n=1)
    for t in (0.2,0.8):
        B.rect(f[0],f[1],t,0.8,1.0,2.7,mullions=0)
    B.poly(f[0],f[1],0.5,0.9,[(-.5,4.15),(.5,4.15),(.5,4.55),(-.5,4.55)],"accent",0.06)  # COMO sign board
    # cloakroom side windows (photo: 1 each side near front)
    B.rect([2.8,-3.0],[6.2,-3.0],0.78,0.75,1.05,2.6,mullions=0)
    B.rect([6.2,3.0],[2.8,3.0],0.22,0.75,1.05,2.6,mullions=0)
    # south wall: single small high window toward rear (inferred, flagged in review)
    B.rect([-6.2,-4.35],[2.8,-4.35],0.12,0.7,1.6,2.6,mullions=0)
    # west gable: small attic window + external brick chimney
    B.rect([-6.2,4.35],[-6.2,-4.35],0.5,0.65,4.6,5.6,mullions=0)
    B.box("accent",-6.75,-6.2,-0.45,0.45,0,7.6)     # brick chimney (accent=brown)
    B.box("trim",-6.82,-6.13,-0.52,0.52,7.45,7.65)
    # bell tower over cloakroom/main junction
    tx, ty, tw = 3.6, 0.0, 0.85
    for seg in [([tx-tw,ty-tw],[tx+tw,ty-tw]),([tx+tw,ty-tw],[tx+tw,ty+tw]),
                ([tx+tw,ty+tw],[tx-tw,ty+tw]),([tx-tw,ty+tw],[tx-tw,ty-tw])]:
        B.wall(seg[0],seg[1],8.15,"wall",5.0,0)
        B.strip(seg[0],seg[1],7.95,8.15,"trim",0.09)  # tower cornice
        B.rect(seg[0],seg[1],0.5,0.95,6.55,7.75,mat="accent",trim=True,mullions=0)  # louver
        for k in range(3):  # louver slats
            B.strip(seg[0],seg[1],6.7+k*0.26,6.78+k*0.26,"trim",0.1)
    # pyramidal tower cap (gabled in photo, approximated pyramid + finial)
    corners=[(tx-tw-0.18,ty-tw-0.18),(tx+tw+0.18,ty-tw-0.18),(tx+tw+0.18,ty+tw+0.18),(tx-tw-0.18,ty+tw+0.18)]
    for i in range(4):
        a=corners[i]; c=corners[(i+1)%4]
        g.triangle("roof",P(list(a),8.15),P(list(c),8.15),P([tx,ty],TOWER-0.25))
    B.column(tx,ty,TOWER-0.3,TOWER,r=0.05,mat="accent")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Como School",GERS,B,
      [0.93,0.92,0.88,1],[0.72,0.64,0.48,1],[0.32,0.24,0.20,1],EAVE,TOWER,
      "Manual bespoke. NPS PDFs Unknown Asset (not digitized); Historic Montana sign text + nomination photos viewed. White clapboard 1902 school, east gabled cloakroom + louvered bell tower 9.6m, north 6-window band, south blank, west brick chimney, tan metal gable roof ridge 7.0m eave 3.8m by photo proportion (ML 3.23m rejected). Cloakroom inset vs ML rectangle flagged. No generator, no photo textures.",
      texture="clapboard")
