#!/usr/bin/env python3
"""First Congregational Church (100001871), 1887 Cecil St., Waynoka.
Evidence: Section 7 read; Photos PDF not digitized, Text-embedded exterior/interior photos viewed. 1926 Mission/Late Gothic Revival white stucco church, fronts south to Cecil St, raised first floor over full basement, cross-gabled asphalt roof behind Mission-shaped parapets, square bell tower off-centre west rising above roof with Mission parapets and pointed louvered vents S/W, double panel door with pointed opalescent transom in tower, concrete stairs with stucco wing walls, auditorium east with symmetrical triple pointed-arch stained-glass window on south, 3 pointed windows east, round stained window north, classrooms west/north with pointed opalescent windows, basement 1/1 windows in concrete wells all sides.
MATCH: score 90 point-in-footprint, area 212m2, margin 66.7; L outline (auditorium extends south-east, classrooms west) matches nomination plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -9.0..9.5m, v -2.0..7.5m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001871"; NAME='First Congregational Church'; GERS="a352b3fa-3050-4aa6-854a-44b5de467bf9"
ANG=0; EAVE=5.6; TOTAL=8.2
U0=-9.0; U1=9.5; V0=-2.0; V1=7.5
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.3, 0.26, 1]; ACCENT=[0.25, 0.35, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-98.87791868,36.58570060)
FOOTPRINTS=[{'gersId': 'a352b3fa-3050-4aa6-854a-44b5de467bf9', 'version': 4, 'outline': [[-98.8778127, 36.5857694], [-98.8780219, 36.5857668], [-98.8780202, 36.5856807], [-98.8779237, 36.5856819], [-98.8779231, 36.5856517], [-98.8778105, 36.5856531], [-98.8778127, 36.5857694]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dda051152eb858c0afffdf7dfa4a4240fe6ac48231b858c0928a1068fa4a42408d0ea37b31b858c0fe32ce95f74a424088f8e2e62fb858c0f82ddf9ff74a4240cab95ee42fb858c0642c89a2f64a42407765170c2eb858c088a647aef64a4240dda051152eb858c0afffdf7dfa4a4240",-98.87791868,36.58570060)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-0.5,9.5,-5.3,-2.0,0,EAVE)  # auditorium south projection
    s.roof_gable(-0.5,9.5,-5.3,7.5,EAVE,TOTAL,axis='v',over=0.25)
    s.walls(-4.6,-1.2,-4.2,-1.0,0,9.6)  # bell tower, west of centre
    s.box(-4.9,-0.9,-4.5,-0.7,9.6,10.1,mat='wall')  # Mission parapet cap (stepped approx)
    # Stage 2: openings/features
    """ + "
    ".join(winlines) + f"""
    # Stage 3: materials/refinement
    for t in (0.42,0.55,0.68): s.win((( -0.5,-5.3),(9.5,-5.3)),t,1.1,2.0,5.0,'gothic')  # triple stained S
    s.win(F,0.62,1.2,3.4,5.0,'disc')  # round stained N
    s.win(((-4.6,-4.2),(-1.2,-4.2)),0.5,0.8,7.6,9.2,'gothic')  # tower vent S
    s.win(((-4.6,-1.0),(-4.6,-4.2)),0.5,0.8,7.6,9.2,'gothic')  # tower vent W
    for x in (-7,-4,0,3,6): s.win(Bk,(x-U0)/(U1-U0),0.8,0.3,1.4)  # basement wells
    s.steps(((-4.6,-4.2),(-1.2,-4.2)),0.5,w=2.2,top=1.0,n=4)
    s.band(U0,U1,V0,V1,5.25,5.6,mat='wall',off=0.09)  # Mission parapet band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
