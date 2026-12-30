#!/usr/bin/env python3
"""Leroy and Carrie Christensen House (500 W. Van Buren Street, Las Vegas).
Evidence: Leroy and Carrie Christensen House (1938), 500 W Van Buren St. NPS Text/Photos PDFs not yet digitized (placeholder PDFs in cache); substitute source: City of Las Vegas nomination form summary + Nevada SHPO release (URLs in README) and Mapillary panorama search (no coverage within 300 m). Two-story French Eclectic wood-frame, concrete foundation/basement, steep cross-gabled roof, front gable extension on western portion of south facade making modest L, rock-face concrete block/stone/stucco walls, distinctive round stone-rubble tower on south facade near entrance with conical roof, substantial stone chimney. Labelled substitute-source, NOT photo-reviewed from NPS photos.
MATCH: ACCEPT top: score 120.0, point-in-footprint + polygon overlap, 159 m2, margin 90.6. Footprint 13.4x13.0 m fits two-story L house.
Frame u at 2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009944"; NAME='Leroy and Carrie Christensen House'; GERS="b57b48ae-0efb-4216-8581-f68dcb59853e"
ANG=2; EAVE=5.6; TOTAL=8.4
WALL=[0.85, 0.72, 0.45, 1]; ROOF=[0.45, 0.25, 0.18, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-115.14866876666667, 36.187288716666664)
FOOTPRINTS=[
 {'gersId': 'b57b48ae-0efb-4216-8581-f68dcb59853e', 'version': 2, 'outline': [[-115.1487463, 36.1873582], [-115.1487421, 36.1872406], [-115.1486658, 36.1872423], [-115.1486666, 36.187264], [-115.1485942, 36.1872656], [-115.1485976, 36.1873616], [-115.1487463, 36.1873582]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000aa79330f85c95cc097d17e5afb17424075c295fd84c95cc0e1bdfe7ff717424028428fbd83c95cc0c376418ef71742407b40eac083c95cc0ecdb4944f817424005583f9182c95cc03ad5b551f8174240e710829f82c95cc05c430477fb174240aa79330f85c95cc097d17e5afb174240",-115.14866876666667,36.187288716666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.6,6.6,-5.0,7.6,0,0.5,mat='trim')
    s.walls(-6.4,6.4,-4.8,4.6,0.5,5.6)
    s.walls(-6.4,-1.2,-4.8,-1.0,0.5,5.6)  # front-gable L extension W
    s.roof_gable(-6.4,6.4,-4.8,4.6,5.6,8.0,axis='u',over=0.4)
    s.roof_gable(-6.4,-1.2,-4.8,1.5,5.6,7.7,axis='v',over=0.35)
    s.cyl(1.8,-4.6,1.55,0.5,6.4,seg=14)  # round stone tower, S facade
    s.cone(1.8,-4.6,1.95,6.4,8.4,seg=14)
    W((-6.4,-4.8),(6.4,-4.8),[0.16,0.38,0.82],1.0,1.1,2.9)
    W((-6.4,-4.8),(6.4,-4.8),[0.16,0.38,0.62,0.82],1.0,3.6,5.1)
    W((-6.4,-4.8),(6.4,-4.8),[0.58],1.15,0.5,2.9,'door')
    W((6.4,-4.8),(6.4,4.6),[0.3,0.7],1.0,1.1,2.9); W((6.4,-4.8),(6.4,4.6),[0.3,0.7],1.0,3.6,5.1)
    W((-6.4,4.6),(-6.4,-4.8),[0.35,0.7],1.0,1.1,2.9)
    W((-6.4,4.6),(6.4,4.6),[0.25,0.55,0.85],1.0,1.1,2.9)
    W((0.6,-6.05),(3.0,-6.05),[0.5],0.7,2.2,3.6); W((0.6,-6.05),(3.0,-6.05),[0.5],0.7,4.2,5.5)  # tower windows
    s.chimney(-3.6,1.2,6.4,8.4,1.0,mat='accent')  # substantial stone chimney
    s.band(-6.4,6.4,-4.8,4.6,3.25,3.5,mat='trim',off=0.06)
    s.steps(((-6.4,-4.8),(6.4,-4.8)),0.58,w=1.7,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6 m (two stories), ridge/tower cone 8.4 m from style/photo proportion in substitute sources; Overture height 4.72 m rejected as ML underestimate for steep roof.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
