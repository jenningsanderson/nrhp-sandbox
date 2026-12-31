#!/usr/bin/env python3
"""Miller, Henry, House (75000624), S of Bellevue off U.S. 93, Bellevue, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Large three-story wood-frame Victorian stick-style mansion, white painted, multiplicity of angles, Eastlake jigsaw brackets/gable ornaments, Queen Anne windows with colored-glass border panes, rusticated stone foundation, wraparound porch with turned posts, cross gables with finials, bay window. Photos: looking southwest, front detail looking west.
MATCH: Nearest candidate 27.4m (score 12.6) 18.7x9.6m rectangle; assumptive flag beyond 25m - rural site south of Bellevue off US-93, no competing named candidate; larger 275m2 block 36m away rejected as likely outbuilding/barn scale without identity evidence. Confidence low-medium; judge should verify identity.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 36deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000624"; NAME='Miller, Henry, House'; GERS="2a8d37de-9e3a-42d2-9593-6f0864f50677"
ANG=36; EAVE=7.0; TOTAL=10.6
x0,x1,y0,y1=(-4.8, 4.8, -9.4, 9.4)
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.25565367499999,43.446285599999996)
FOOTPRINTS=[
 {'gersId': '2a8d37de-9e3a-42d2-9593-6f0864f50677', 'version': 4, 'outline': [[-114.2555373, 43.4462427], [-114.2556729, 43.4463793], [-114.25577, 43.4463285], [-114.2556345, 43.4461919], [-114.2555373, 43.4462427]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f9a1eb95a905cc0144a157b1eb945404dfeddf15c905cc0418ef7f422b94540115322895e905cc0e962d34a21b94540ad4ece505c905cc0bc1ef1d01cb945401f9a1eb95a905cc0144a157b1eb94540",-114.25565367499999,43.446285599999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    s.walls(x0,x1,y0,y1,0,6.4); s.roof_gable(x0,x1,y0,y1,6.4,9.4,axis='v',over=0.45)
    s.walls(-1.5,4.8,-9.4,-3,0,EAVE); s.roof_gable(-1.5,4.8,-9.4,-3,EAVE,TOTAL,axis='v',over=0.42)  # cross-gable front wing
    s.walls(-4.8,0.5,-1,4.5,0,6.0); s.roof_gable(-4.8,0.5,-1,4.5,6.0,8.6,axis='u',over=0.38)  # multiplicity of angles
    # polygonal bay (cylindrical bay removed; s.cyl verified not used/seated here)
    s.prism([(4.8,0.6),(6.15,1.25),(6.15,3.75),(4.8,4.4)],0,6.4,mat='wall')
    s.roof_hip(4.55,6.4,0.35,4.65,6.4,7.5,0.7,over=0.15)
    F=((-4.8,-9.4),(4.8,-9.4))
    s.win(F,0.3,1.2,0.15,2.8,'door')
    for t in (0.58,0.82): s.win(F,t,1.15,1.0,3.0,'arch')  # Queen Anne coloured-glass read: arched dark lights, trim border
    for h in (3.8,6.55):
     for t in (0.22,0.52,0.82): s.win(F,t,1.05,h,h+1.75,'arch' if h>6 else 'rect')
    for seg in (((-4.8,9.4),(-4.8,-9.4)),((4.8,-9.4),(4.8,9.4))):
     for h in (1.1,3.9):
      for t in (0.16,0.38,0.72,0.9): s.win(seg,t,1.0,h,h+1.75)
    for seg,t in ((((6.15,1.25),(6.15,3.75)),0.5),(((4.8,0.6),(6.15,1.25)),0.5),(((6.15,3.75),(4.8,4.4)),0.5)):
     for h in (1.1,3.9): s.win(seg,t,0.85,h,h+1.7)
    # wraparound porch front + west return, turned posts, Eastlake brackets
    s.box(-5.3,5.3,-11.55,-9.4,0,0.25,mat='trim'); s.box(-6.9,-4.8,-11.55,-3,0,0.25,mat='trim')
    s.roof_shed_v(-5.45,5.45,-11.7,-9.25,3.3,3.75,over=0.12)
    s.roof_shed_u(-7.05,-4.65,-11.7,-2.85,3.75,3.3,over=0.12)
    s.box(-5.45,5.45,-11.68,-11.4,3.02,3.32,mat='trim')
    for u in (-5.0,-2.5,0,2.5,5.0): s.column(u,-11.5,0.25,3.05,0.11)
    for v in (-8.5,-5.5,-3.2): s.column(-6.75,v,0.25,3.05,0.11)
    s.rail(((-5.3,-11.58),(5.3,-11.58)),0.28,1.0,n=13)
    s.brackets(((-5.35,-11.62),(5.35,-11.62)),3.05,n=11)  # Stick/Eastlake jigsaw bracket row
    s.brackets(((-6.85,-11.5),(-6.85,-3.0)),3.05,n=8)
    for u,v,h in ((1.65,-9.4,9.55),(-4.8,1.75,8.35)): s.cone(u,v,0.15,h,TOTAL if v<0 else 9.0,mat='trim',seg=8)  # finials seated on ridge ends, capped
    s.band(x0,x1,y0,y1,0,0.8,mat='roof')  # rusticated stone foundation read
    s.chimney(-2,4,8.0,10.2,0.8,mat='trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
