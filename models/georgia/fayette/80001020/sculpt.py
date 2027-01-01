#!/usr/bin/env python3
"""Fayette County Courthouse (80001020), GA 85, Fayetteville.
Evidence: 1825 brick courthouse covered in gray stucco, Carpenter style with 1888 Second Empire clock tower (Bruce & Morgan), curved mansard tower roof with clock faces in gabled dormers, hipped main roof with bracketed cornice, side elevations with center gabled dormers with paired windows, mezzanine/basement added 1965 making three stories. TEXT-ONLY: Photos PDF is 1-page not-digitized placeholder; Mapillary panorama search returned 0. Window rhythm inferred from form/photos description only.
MATCH: score 90.0 point-in-footprint, margin 76.2; footprint main block plus south tower projection matches courthouse-square building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001020"; NAME='Fayette County Courthouse'; GERS="758b42f1-05ff-439f-af75-da302c67c064"
ANG=0; EAVE=7.6; TOTAL=14.6
WALL=[0.62, 0.62, 0.6, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="stucco"
ANCHOR=(-84.45457608,33.44814387)
FOOTPRINTS=[
 {'gersId': '758b42f1-05ff-439f-af75-da302c67c064', 'version': 4, 'outline': [[-84.4545153, 33.4482769], [-84.4546565, 33.4482754], [-84.4546539, 33.4481045], [-84.4546157, 33.4481049], [-84.4546154, 33.4480623], [-84.4545504, 33.4480627], [-84.4545508, 33.4481068], [-84.4545127, 33.4481072], [-84.454514, 33.4481941], [-84.4545153, 33.4482769]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000064257c7161d55c0b186302361b940407c9a9317191d55c0f84c9b1661b94040eddfab0c191d55c06058fe7c5bb94040e2ef726c181d55c0b35659805bb9404082d0306b181d55c00789fe1a5ab940408f988f5a171d55c05b87591e5ab94040b9173d5c171d55c0bf8e49905bb9404077876fbc161d55c0138da4935bb94040bf64e3c1161d55c04de19c6c5eb94040064257c7161d55c0b186302361b94040",-84.45457608,33.44814387)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.4,5.8,-4.4,14.6,0,7.6); s.roof_hip(-7.4,5.8,-4.4,14.6,7.6,10.2,5.2,over=0.5)
    s.walls(-3.7,2.4,-9.0,-4.4,0,11.0)
    # Openings/features
    F=((-7.4,-4.4),(5.8,-4.4)); Bk=((5.8,14.6),(-7.4,14.6))
    for t in (0.16,0.84):
        s.win(F,t,1.05,0.35,1.15); s.win(F,t,1.05,1.3,3.6); s.win(F,t,1.05,4.5,6.8)  # basement/mezzanine row
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,1.05,1.3,3.6); s.win(Bk,t,1.05,4.5,6.8)
    for seg in (((-7.4,14.6),(-7.4,-4.4)),((5.8,-4.4),(5.8,14.6))):
        for t in (0.18,0.42,0.68,0.9): s.win(seg,t,1.05,1.3,3.6); s.win(seg,t,1.05,4.5,6.8)
    TF=((-3.7,-9.0),(2.4,-9.0))
    s.win(TF,0.5,1.6,0.2,3.2,'door'); s.win(TF,0.5,1.1,4.6,6.8,'arch')
    # Materials/refinement
    # Stage 5 fix (j-ga10): curved mansard as three steep tapering tiers + gabled clock dormers
    s.pyramid(-0.65,-6.7,3.35,2.55,11.0,12.6); s.pyramid(-0.65,-6.7,2.55,1.85,12.6,13.7); s.pyramid(-0.65,-6.7,1.65,1.15,13.7,14.6)
    s.dormer(-0.65,-8.7,'S',11.15,w=1.35,h=1.35,depth=0.85)
    s.dormer(2.05,-6.7,'E',11.15,w=1.35,h=1.35,depth=0.85)
    s.dormer(-3.35,-6.7,'W',11.15,w=1.35,h=1.35,depth=0.85)
    s.brackets(TF,10.45,n=7)
    s.band(-3.7,2.4,-9.0,-4.4,10.45,11.0,mat='trim',off=0.14)
    s.win(TF,0.5,1.5,8.7,10.2,'disc')  # clock face south
    s.win(((2.4,-9.0),(2.4,-4.4)),0.5,1.5,8.7,10.2,'disc')
    s.win(((-3.7,-4.4),(-3.7,-9.0)),0.5,1.5,8.7,10.2,'disc')
    s.dormer(-5.6,5.0,'W',7.9,w=1.9,h=1.5,depth=1.7)
    s.dormer(4.0,5.0,'E',7.9,w=1.9,h=1.5,depth=1.7)
    s.band(-7.4,5.8,-4.4,14.6,7.15,7.6,mat='trim',off=0.13)
    s.brackets(F,7.15,n=9); s.steps(TF,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 14.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
