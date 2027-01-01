#!/usr/bin/env python3
"""Hargis-Mitchell-Cochran House (82003684), 204 E. Robert S. Kerr, Wynnewood.
Evidence: 1901 Green Leaf bungalow, solid brick walls to second story, dark cedar-shingle second/attic stories, large front principal gable over living/master, multi-paned and stained-glass sashes, bayed stair landing west and dining bay east, front porch left, central chimney serving three fireplaces. Photos 1-3 viewed.
MATCH: identity_held assumptive nearest 17.9m score22.1, 196m2 house footprint north of street point, margin over next candidate; size fits 3500sqft multi-story house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="82003684"; NAME="Hargis-Mitchell-Cochran House"; GERS="8f4f9f8d-32f1-4fd0-8856-6c639b96dfae"
ANG=0; EAVE=3.4; TOTAL=8.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.22, 0.42, 0.48, 1]; TEXTURE="brick"
ANCHOR=(-97.16897683,34.64324393)
FOOTPRINTS=[
 {'gersId': '8f4f9f8d-32f1-4fd0-8856-6c639b96dfae', 'version': 4, 'outline': [[-97.1688721, 34.6431781], [-97.1688899, 34.6433155], [-97.1690453, 34.6433019], [-97.1690385, 34.6432496], [-97.1690131, 34.6432518], [-97.1690021, 34.6431667], [-97.1688721, 34.6431781]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003dadecccce4a58c07080f4a853524140fb479517cf4a58c044c18c2958524140b8c260a3d14a58c032fa76b757524140f450db86d14a58c02195bd00565241401e46521cd14a58c0ec0b321356524140241d2feed04a58c029305349535241403dadecccce4a58c07080f4a853524140",-97.16897683,34.64324393)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: brick first story, shingled upper, steep front gable ridge along v
    s.walls(-6,9,-8,8,0,EAVE)
    s.walls(-5,8,-7,7,EAVE,5.2)
    s.roof_gable(-6,9,-8,8,5.2,TOTAL,axis='v',over=0.35)
    s.roof_gable(-6,9,-8,2,3.4,7.8,axis='v',over=0.35)
    # stage2 openings: front triple window + arched upper, side bays
    F=((-6,-8),(9,-8)); E=((9,-8),(9,8)); W=((-6,8),(-6,-8))
    s.win(F,0.68,2.6,1.0,2.9); s.win(F,0.62,2.2,4.2,6.4,'arch'); s.win(F,0.62,0.7,7.3,8.1)
    s.win(F,0.22,1.2,0.2,2.7,'door')
    for seg in (E,W):
        for t in (0.25,0.55,0.82):
            s.win(seg,t,1.5,1.0,2.9); s.win(seg,t,1.2,4.0,5.6)
    # stage3 porch, bays, central chimney, shingle band
    s.box(-5.2,-0.5,-10.2,-8,0,0.55,mat='trim')
    s.roof_shed_v(-5.2,-0.5,-10.2,-8,3.15,3.6,over=0.2)
    s.column(-4.9,-9.9,0.55,3.15,0.11); s.column(-0.8,-9.9,0.55,3.15,0.11)
    s.box(9,10.1,-2,2,0.7,5.6,mat='wall'); s.box(-7.1,-6,-2,2,0.7,5.6,mat='wall')
    s.chimney(1.5,1,6.8,9.3,0.95)
    s.band(-6,9,-8,8,3.3,3.55,mat='trim',off=0.08)
    s.steps(((-5.2,-10.2),(-0.5,-10.2)),0.5,w=2.0,top=0.55,n=3)


    # stage5 fix (judge: dark cedar-shingle upper not differentiated, bays/porch weak under oversized roof)
    s.walls(-5.08,8.08,-7.08,7.08,3.35,5.28,mat='roof')
    s.box(-5.2,8.2,-7.25,-7.02,5.2,7.6,mat='roof')
    for (x0,x1) in ((9,10.35),(-7.35,-6)):
        s.box(x0,x1,-2.2,2.2,0.55,5.75,mat='wall')
        s.box(x0-0.15,x1+0.15,-2.45,2.45,5.75,6.05,mat='roof')
        fx=x1+0.08 if x1>0 else x0-0.08
        s.win(((fx,-2.2),(fx,2.2)),0.5,2.4,1.0,3.0)
        s.win(((fx,-2.2),(fx,2.2)),0.5,2.0,3.9,5.5)
    s.column(-4.9,-9.95,0.55,3.2,0.17,mat='trim'); s.column(-0.8,-9.95,0.55,3.2,0.17,mat='trim')
    s.box(-5.35,-0.35,-10.4,-7.9,3.05,3.3,mat='roof')
    s.rail(((-5.1,-10.15),(-0.6,-10.15)),0.55,1.35,n=9)
    F5=((-6,-8.1),(9,-8.1))
    s.win(F5,0.68,2.7,0.95,3.0); s.win(F5,0.62,2.3,4.1,6.55,'arch')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
