#!/usr/bin/env python3
"""Siddoway, William and Emily, House (1055 N. Vernal Ave., Vernal).
Evidence: Siddoway House (1898): two-story frame Queen Anne / Victorian Eclectic, drop-novelty siding now white aluminum, stone foundation, central block with projecting bays and two-story octagonal tower wing with pyramidal roof (east/south), hipped-roof wing north, square flat-roof dormer over entrance, wrap-around porch (c.1995) around octagonal wing and front with Eastlake fan brackets, scroll balustrade and lattice, south box bay with three narrow windows, shed dormer west. Granary/barn/sheds not modelled.
MATCH: Point-in-footprint, score 90, 168 m2, 12.4x14.3 m; unambiguous.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="06000231"; NAME='Siddoway, William and Emily, House'; GERS="3cf0c22a-7e9b-43e5-ae93-baa9b23e4913"
ANG=0; EAVE=6.2; TOTAL=10.2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.26, 0.3, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-109.529488025, 40.471143525)
FOOTPRINTS=[
 {'gersId': '3cf0c22a-7e9b-43e5-ae93-baa9b23e4913', 'version': 4, 'outline': [[-109.529419, 40.4712081], [-109.5295611, 40.4712054], [-109.529557, 40.471079], [-109.529415, 40.4710816], [-109.529419, 40.4712081]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000063b83a00e2615bc01e8e098c503c4440f66e3d54e4615bc06c596375503c44408b170b43e4615bc08c6a11514c3c4440c2c073efe1615bc0a9dfe0664c3c444063b83a00e2615bc01e8e098c503c4440",-109.529488025,40.471143525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.1883,6.1841,-7.1326,7.1381,0,0.6,mat='trim')  # stone foundation
    s.walls(-5.7883,2.5,-6.7326,6.7381,0.6,6.2)  # central block
    s.roof_hip(-5.7883,2.5,-6.7326,6.7381,6.2,8.6,2.8,over=0.45)
    s.cyl(3.6,-3.7326,2.7,0.6,6.2,seg=8)  # octagonal tower wing
    s.cone(3.6,-3.7326,3.25,6.2,10.2,seg=8)  # pyramidal tower roof, raised
    s.walls(2.5,5.7841,1.0,6.7381,0.6,5.4); s.roof_hip(2.5,5.7841,1.0,6.7381,5.4,7.6,2.0,over=0.4)  # north hipped wing
    s.roof_hip(1.2,6.7841,-7.5326,1.2,3.3,4.1,1.4,over=0.3)  # wrap porch roof east/south
    for v in (-6.0,-3.4,-0.8,0.8): s.column(6.4341,v,0.6,3.3,0.11)
    for u in (1.8,4.2): s.column(u,-7.2826,0.6,3.3,0.11)
    W((2.5,-6.7326),(2.5,6.7381),[0.5],1.2,0.6,3.0,'door')  # front door under dormer
    W((5.7841,1.0),(5.7841,6.7381),[0.5],1.1,1.1,3.1); W((5.7841,1.0),(5.7841,6.7381),[0.5],1.1,3.9,5.9)
    s.prism([(-4.6,-6.7326),(-0.6,-6.7326),(-1.1,-7.65),(-4.1,-7.65)],0.6,3.35,mat='wall',cap='roof')  # south box bay projecting
    W((-4.1,-7.65),(-1.1,-7.65),[0.22,0.5,0.78],0.72,1.05,3.1)  # three narrow bay windows
    W((-5.7883,6.7381),(2.5,6.7381),[0.35,0.7],1.0,1.1,3.1); W((-5.7883,6.7381),(2.5,6.7381),[0.35,0.7],1.0,3.9,5.9)
    W((5.9,-4.9326),(5.9,-2.5326),[0.5],0.95,1.1,3.1); W((5.9,-4.9326),(5.9,-2.5326),[0.5],0.95,3.9,5.9)  # tower windows
    s.box(1.4,3.4,-0.6,1.4,6.0,7.6); s.box(1.2,3.6,-0.8,1.6,7.6,7.85,mat='roof')  # square flat-roof dormer
    s.dormer(-4.9883,0,'W',5.2,w=3.2,h=1.4,depth=1.6)  # west shed dormer approx
    s.band(-5.7883,2.5,-6.7326,6.7381,3.35,3.6,mat='trim',off=0.07)  # string-course cornice
    s.rail(((6.4341,-7.2826),(6.4341,1.0)),0.6,1.55,n=12); s.rail(((1.4,-7.2826),(6.4341,-7.2826)),0.6,1.55,n=10); s.brackets(((6.5841,-7.5326),(6.5841,1.2)),3.25,n=8); s.brackets(((1.2,-7.55),(6.5841,-7.55)),3.25,n=8)  # continuous wrap balustrade/Eastlake brackets
    s.chimney(-2.5,2.5,7.4,9.0,0.8,mat='accent')
    s.band(0.95,6.25,-6.35,-1.1,3.32,3.58,mat='trim',off=0.08); s.band(0.95,6.25,-6.35,-1.1,5.92,6.22,mat='trim',off=0.1)  # tower floor/eave rings
    W((5.55,-5.6),(6.25,-3.73),[0.5],0.85,1.1,3.1); W((5.55,-5.6),(6.25,-3.73),[0.5],0.85,3.9,5.9); W((5.55,-1.87),(6.25,-3.73),[0.5],0.85,3.9,5.9)  # tower angled-face sash
    W((1.4,-0.6),(3.4,-0.6),[0.5],1.0,6.35,7.45)  # entrance dormer window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/tower cone 9.8 m from photo proportion; Overture 4.6 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
