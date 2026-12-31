#!/usr/bin/env python3
"""Church of the Nazarene (02000750), 305 E. Fourth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Church of the Nazarene: Mission Revival concrete block white stucco, front-gabled nave with parapet, projecting entry vestibule echoing gable at lower height, stylized curvilinear/stepping parapet, large arched segmented transom over entry doors flanked by small rectangular windows, pilasters suggesting buttresses framing entry and dividing five-bay sides, arched recesses with windows, raised entry platform with low stucco sidewalls. Photo: white stepped gable front, arched entry.
MATCH: score 90.0 point-in-footprint, area 351.9m2; margin 70.8. Polygon decomposed nave + projecting vestibule. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 57.2deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000750"; NAME="Church of the Nazarene"; GERS="fdf193e9-d533-494f-8d6b-112dcffdd4a3"
ANG=57.2; EAVE=5.4; TOTAL=7.9
WALL=[0.94, 0.91, 0.86]; ROOF=[0.38, 0.34, 0.3]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.75063718,32.87739841)
FOOTPRINTS=[{'gersId': 'fdf193e9-d533-494f-8d6b-112dcffdd4a3', 'version': 1, 'outline': [[-111.7505665, 32.877469], [-111.7506873, 32.877534], [-111.7508001, 32.8773862], [-111.7506769, 32.8773199], [-111.7506588, 32.8773436], [-111.7505905, 32.8773068], [-111.7505233, 32.8773949], [-111.750594, 32.8774329], [-111.7505665, 32.877469]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000049be124809f05bc07d2079e75070404071c1be420bf05bc06490bb085370404059d5dc1b0df05bc0197be5304e70404036d71f170bf05bc0a450bb044c704040181d35cb0af05bc06ead8acb4c7040400d8cbcac09f05bc07a47d7964b704040b418e19208f05bc0ae96e0794e704040baa46abb09f05bc09cf7a4b84f70404049be124809f05bc07d2079e750704040",-111.75063718,32.87739841)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-9.4,10.1,-1.6,12.1,5.4)
    s.roof_gable(-9.4,10.1,-1.6,12.1,5.4,7.8,axis='v',over=0.35)
    rect(-6.1,5.4,-9.2,-1.3,4.2)
    s.roof_gable(-6.1,5.4,-9.2,-1.3,4.2,5.9,axis='v',over=0.3)
#STAGE2
    F=((-6.1,-9.2),(5.4,-9.2)); Lf=((-9.4,12.1),(-9.4,-1.6)); Rt=((10.1,-1.6),(10.1,12.1))
    s.win(F,0.47,1.9,0.25,2.7,'door'); s.win(F,0.47,2.3,2.75,4.05,'arch')  # arched transom
    s.win(F,0.13,0.8,1.5,2.9); s.win(F,0.82,0.8,1.5,2.9)
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(Lf,t,1.1,1.6,4.0,'arch'); s.win(Rt,t,1.1,1.6,4.0,'arch')
#STAGE3
    s.box(-2.1,1.6,-9.55,-9.05,4.2,6.5,mat='wall')  # curvilinear gable centre, stepped read
    s.box(-4.2,-2.1,-9.55,-9.05,4.2,5.5,mat='wall'); s.box(1.6,3.7,-9.55,-9.05,4.2,5.5,mat='wall')
    s.box(-6.1,-4.2,-9.55,-9.05,4.2,4.8,mat='wall'); s.box(3.7,5.4,-9.55,-9.05,4.2,4.8,mat='wall')
    for v in (-0.5,3,6.5,10):
        s.box(-9.75,-9.25,v-0.3,v+0.3,0,5.4,mat='wall'); s.box(9.85,10.35,v-0.3,v+0.3,0,5.4,mat='wall')
    s.box(-2.6,2.1,-10.6,-9.2,0,0.45,mat='trim')  # raised entry platform
    s.box(-2.6,-2.35,-10.6,-9.2,0,1.0,mat='wall'); s.box(1.85,2.1,-10.6,-9.2,0,1.0,mat='wall')
    s.steps(((-6.1,-10.6),(5.4,-10.6)),0.47,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
