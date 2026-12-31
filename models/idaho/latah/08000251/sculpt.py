#!/usr/bin/env python3
"""Soncarty, Edward and Ida, Barn (08000251), 1671 Deep Creek Rd., Potlatch, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 30x48ft board-and-batten barn facing east, painted red white trim, east facade four square lower windows, siding break at second-story floor, large hayloft door centered between two small rectangular windows with vertical mullions, triangular hay hood, Gothic-arch roof flaring slightly at gable ends with returns, asphalt shingles over shakes, south vertical plank sliding door centered between entry doors at each end, cupola centered ridgeline louvered all sides end-gabled roof, west four small square lower windows and two rectangular openings above, north horse shelter shed roof on poles along 80 percent of length. Photo 1 of 7 view west.
MATCH: top candidate score37.1 dist2.9m area132.4m2 matches documented 30x48ft=133.7m2 almost exactly. Candidate 8f1eba15-7774-40a4-b807-a7abe7dc3926 v4 score37.1 dist2.9m area132.4m2.
Anchor = footprint ring vertex-mean [-116.8868853857143, 47.028852642857146], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000251"; NAME="Soncarty, Edward and Ida, Barn"; GERS="8f1eba15-7774-40a4-b807-a7abe7dc3926"
ANG=0; EAVE=3.4; TOTAL=8.6
WALL=[0.62, 0.22, 0.16, 1]; ROOF=[0.48, 0.45, 0.42, 1]; ACCENT=[0.94, 0.94, 0.92, 1]; TEXTURE="clapboard"
ANCHOR=(-116.8868853857143,47.028852642857146)
FOOTPRINTS=[{'gersId': '8f1eba15-7774-40a4-b807-a7abe7dc3926', 'version': 4, 'outline': [[-116.8868568, 47.0288739], [-116.8870042, 47.0288709], [-116.8870007, 47.0287905], [-116.8868091, 47.0287944], [-116.8868129, 47.0288829], [-116.8868572, 47.028882], [-116.8868568, 47.0288739]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000000e0f0643c2385dc09f1ad423b28347408a9a43adc4385dc02ea7a90ab2834740dd81959ec4385dc0bef73768af834740e492f47ac1385dc06b27ef88af834740f0cae48ac1385dc0f274536fb2834740378eb344c2385dc0b7b8c667b28347400e0f0643c2385dc09f1ad423b2834740",-116.8868853857143,47.028852642857146)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9,5.8,-6.9,3.3,0,EAVE)
    prof=[(-5.1,3.4),(-4.9,4.6),(-4.3,5.9),(-3.4,7.0),(-2.2,7.8),(-1.0,8.3),(0,8.6),(1.0,8.3),(2.2,7.8),(3.4,7.0),(4.3,5.9),(4.9,4.6),(5.1,3.4)]
    for i in range(len(prof)-1):
     (a,ha),(b,hb)=prof[i],prof[i+1]
     s.B.roof_quad('roof',(s.T(-9.3,-1.8+a),ha),(s.T(6.1,-1.8+a),ha),(s.T(6.1,-1.8+b),hb),(s.T(-9.3,-1.8+b),hb))
    for u in (-9,5.8):
     for i in range(len(prof)-1):
      (a,ha),(b,hb)=prof[i],prof[i+1]
      s.B.g.triangle('wall',P(s.T(u,-1.8),3.4),P(s.T(u,-1.8+a),ha),P(s.T(u,-1.8+b),hb))
    for v in (-5.4,-3.2,-1.0,1.2): s.win(((5.8,v-0.45),(5.8,v+0.45)),0.5,0.75,1.2,2.1)
    s.win(((5.8,-2.9),(5.8,-0.7)),0.5,1.9,4.3,7.0,'door')
    for v in (-4.6,1.0): s.win(((5.8,v-0.4),(5.8,v+0.4)),0.5,0.65,4.8,5.9)
    for v in (-5.4,-3.2,-1.0,1.2): s.win(((-9,v+0.45),(-9,v-0.45)),0.5,0.75,1.2,2.1)
    s.win(((-3.2,-6.9),(-0.4,-6.9)),0.5,2.4,0.15,3.2,'door')
    for u in (-7.8,4.2): s.win(((u-0.55,-6.9),(u+0.55,-6.9)),0.5,0.95,0.15,2.7,'door')
    s.band(-9,5.8,-6.9,3.3,3.25,3.5,mat='trim',off=0.07)
    s.prism([(5.8,-3.3),(7.3,-1.8),(5.8,-0.3)],7.0,7.45,mat='roof',cap='roof')
    s.box(-2.4,-0.8,-2.6,-1.0,8.35,9.35,mat='wall')
    s.roof_gable(-2.4,-0.8,-2.6,-1.0,9.35,10.05,axis='u',over=0.25)
    s.roof_shed_v(-8,4,3.3,6.0,3.3,2.6,over=0.25)
    for u in (-7.5,-4,-0.5,3): s.column(u,5.8,0,2.65,r=0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
