#!/usr/bin/env python3
"""Indian Mission School (Rt. 24 between CR 312A and 313A, Millsboro).
Evidence: Text Sec.7 (item 6): 'one-story educational facility... exterior load-bearing walls are constructed with masonry units covered with stucco, surmounted by a gable roof with composition shingles and a simple cornice with returns. The main facade features a concrete block covered entrance. The windows are both 6/6 and 9/9 double hung sashes.' Fronts south side of Rt.24 (facade NW). Photos PDF not digitized; photo embedded in Text PDF p.6 (view to southeast) viewed: stucco block, broad dark gable slope to NW facade, small pedimented entrance portico at centre with 'Nanticoke Indian Center' sign (lettering not modelled), large sash windows flanking.
MATCH: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 221.1 m2, Overture name 'Nanticoke Indian Association' (the school's later use per text). Near-square footprint 15.5x14.8 m in frame u NE 25deg; small shed candidates nearby rejected by size/use.
Frame u at 25 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003312"; NAME="Indian Mission School"; GERS="9f2b8acc-bee5-472e-829b-10b5ae29199a"
ANG=25; EAVE=3.7; TOTAL=6.4
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-75.21169677500001, 38.606056425)
FOOTPRINTS=[
 {'gersId': '9f2b8acc-bee5-472e-829b-10b5ae29199a', 'version': 2, 'outline': [[-75.2118104, 38.6060874], [-75.2117434, 38.6059689], [-75.2115793, 38.6060248], [-75.211654, 38.6061446], [-75.2118104, 38.6060874]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f93c354d8ecd52c043c29c45944d4340358930348dcd52c051f28f63904d4340ad80e7838acd52c050487c38924d4340530438bd8bcd52c0d1d27025964d4340f93c354d8ecd52c043c29c45944d4340",-75.21169677500001,38.606056425)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.9,7.9,-7.7,7.5,0,0.35,mat='trim')
    s.walls(-7.6,7.6,-7.4,7.3,0,3.7)  # one-story stucco masonry block
    s.roof_gable(-7.6,7.6,-7.4,7.3,3.7,6.4,axis="u",over=0.45)
    s.walls(-1.6,1.6,7.3,8.6,0,3.0)  # concrete-block covered entrance (portico block)
    s.roof_gable(-1.6,1.6,7.3,8.6,3.0,4.1,axis="v",over=0.3)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-1.6,8.6),(1.6,8.6),[0.5],1.5,0.1,2.6,"door")
    for cu in (-5.6,-3.4,3.4,5.6): s.win(((cu-0.75,7.3),(cu+0.75,7.3)),0.5,1.25,1.0,3.0)  # 9/9 facade sash
    for cv in (-4.5,0,4.5):
        s.win(((7.6,cv-0.6),(7.6,cv+0.6)),0.5,1.0,1.1,2.9)  # NE side 6/6 inferred
        s.win(((-7.6,cv+0.6),(-7.6,cv-0.6)),0.5,1.0,1.1,2.9)  # SW side inferred
    for cu in (-5,-1.7,1.7,5): s.win(((cu+0.6,-7.4),(cu-0.6,-7.4)),0.5,1.0,1.1,2.9)  # rear inferred
def refine(s):
    s.band(-7.6,7.6,-7.4,7.3,3.45,3.72,mat='trim',off=0.1)  # simple cornice with returns
    s.column(-1.35,8.85,0.35,3.0,0.1); s.column(1.35,8.85,0.35,3.0,0.1)
    s.steps(((-1.6,8.6),(1.6,8.6)),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7/ridge 6.4 m from Text p.6 photo proportions (one story, broad gable); Overture height 3.62 m consistent with eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
