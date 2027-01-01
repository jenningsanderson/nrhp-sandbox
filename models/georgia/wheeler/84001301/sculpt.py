#!/usr/bin/env python3
"""Woodland (84001301), GA 19, Lumber City.
Evidence: 1877 two-story Victorian Eclectic country house, L-shaped main house + smaller two-story rear service building joined by two-story porch/walkway, weatherboard (scalloped paneling under front porch), multi-gabled roof two gable ends to front, large 6/6 sash bracketed cornices, brick foundation, five interior chimneys, five-bay front full-width porch central projecting portion, balustrade/posts carved brackets/arched sawnwork frieze repeated as bargeboard + central dormer, double paneled doors transom, French doors to porch, two bay windows south side. Photo 1 viewed. Rear service building/carriage house not modelled (matched footprint main house).
MATCH: score90 point-in-footprint margin75.1 area234.8m2; rear building candidate separate, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 8deg, footprint u -11.3..9.1m v -4.6..8.8m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84001301"; NAME='Woodland'; GERS="5d353ac9-ba88-4f9f-bed1-eacac4fb8cad"
ANG=8; EAVE=7.0; TOTAL=10.6; W=20.5; D=13.4
U0=-11.35; U1=9.14; V0=-4.58; V1=8.85
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-82.64119796,31.99704488)
FOOTPRINTS=[
 {'gersId': '5d353ac9-ba88-4f9f-bed1-eacac4fb8cad', 'version': 4, 'outline': [[-82.6410976, 31.9970294], [-82.6411048, 31.9970671], [-82.6411335, 31.9970632], [-82.6411465, 31.9971319], [-82.6413296, 31.9971071], [-82.6413111, 31.9970095], [-82.6412876, 31.9970127], [-82.6412838, 31.9969927], [-82.6411415, 31.9970121], [-82.6411436, 31.9970231], [-82.6410976, 31.9970294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d2623abe07a954c087269a513dff3f40c0536ddc07a954c0e56a1aca3fff3f40aeb7cd5408a954c08c0bac883fff3f40795c548b08a954c0604c440944ff3f403c7d4e8b0ba954c0021c316942ff3f40f443b63d0ba954c0234dbc033cff3f40245525db0aa954c058326c393cff3f40181d35cb0aa954c0cad9e0e93aff3f40f0a65b7608a954c05e375b2f3cff3f408b822a7f08a954c046dbe7e73cff3f40d2623abe07a954c087269a513dff3f40",-82.64119796,31.99704488)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main L block, east ell, multi-gable roof, front porch
    s.walls(-11,5,-2,8.5,0,7.0); s.roof_gable(-11,5,-2,8.5,7.0,10.2,axis='u',over=0.45)
    s.walls(5,9,-3,1.2,0,6.2); s.roof_gable(5,9,-3,1.2,6.2,8.8,axis='v',over=0.4)
    s.roof_gable(-9,-3,-3.2,3.5,7.0,10.4,axis='v',over=0.3); s.roof_gable(-1,5,-3.2,3.5,7.0,10.4,axis='v',over=0.3)
    s.box(-11.3,5.3,-4.7,-1.9,3.55,3.9,mat='roof'); s.box(-11.3,5.3,-4.7,-1.9,0.45,0.7,mat='trim')
    for u in (-10.8,-8,-5.2,-1.2,1.6,4.8): s.column(u,-4.35,0.7,3.55,0.15)
    # Stage 2: five-bay front, sides
    F=((-11,-2),(5,-2)); Bk=((5,8.5),(-11,8.5)); Lf=((-11,8.5),(-11,-2)); Rt=((9,1.2),(9,-3))
    s.win(F,0.5,1.7,0.7,3.4,'door')
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,1.25,0.9,3.4); s.win(F,t,1.25,4.3,6.7)
    s.win(F,0.5,1.25,4.3,6.7)
    for seg in (Bk,Lf):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.15,1.0,3.4); s.win(seg,t,1.15,4.3,6.7)
    for t in (0.3,0.7): s.win(Rt,t,1.1,1.0,3.3); s.win(Rt,t,1.1,4.1,5.9)
    # Stage 3: sawnwork/balustrade/dormer/bays/chimneys
    s.rail(((-11,-4.55),(5,-4.55)),0.7,1.55,n=25); s.brackets(((-11,-4.5),(5,-4.5)),3.55,n=14)
    s.band(-11,5,-2,8.5,6.65,7.0,mat='trim',off=0.1)
    s.dormer(-2,-1.6,'S',7.6,w=1.3,h=1.5,depth=1.5)
    for u in (-8.5,2.5):
        s.box(u-1.1,u+1.1,-3.0,-1.9,0.7,3.5,mat='wall'); s.box(u-1.25,u+1.25,-3.15,-1.85,3.5,3.8,mat='roof')
    for u,v in ((-9,4),(-4,6),(1,4),(4,6),(7,-1)): s.chimney(u,v,8.2,10.8,0.75)
    s.steps(((-11,-4.7),(5,-4.7)),0.5,w=2.6,top=0.7,n=3)
    # Stage 5 fix: five-bay facade legibility - shutters/cornices/French doors, bay windows, projecting porch centre
    for u in (-9.4,-6.2,-3.0,0.2,3.4):
        for (h0,h1) in ((0.9,3.4),(4.3,6.7)):
            s.box(u-1.05,u-0.62,-2.22,-1.98,h0,h1,mat='accent'); s.box(u+0.62,u+1.05,-2.22,-1.98,h0,h1,mat='accent')  # shutters
            s.box(u-0.85,u+0.85,-2.28,-1.95,h1,h1+0.28,mat='trim')  # bracketed window cornice
        s.win(F,(u+11)/16,1.3,4.3,6.7)
    for t in (0.3,0.7): s.win(F,t,1.45,0.7,3.4,'door')  # French doors to porch
    for u in (-8.5,2.5):  # south bay windows: glazed front + sides
        s.win(((u-1.1,-3.0),(u+1.1,-3.0)),0.5,1.7,1.0,3.3)
        s.win(((u-1.1,-1.9),(u-1.1,-3.0)),0.5,0.8,1.0,3.3); s.win(((u+1.1,-3.0),(u+1.1,-1.9)),0.5,0.8,1.0,3.3)
    s.box(-5.2,-0.8,-5.7,-4.55,3.55,3.95,mat='roof'); s.box(-5.2,-0.8,-5.7,-4.55,0.45,0.72,mat='trim')  # central projecting porch
    for u in (-5.0,-3.0,-1.0): s.column(u,-5.45,0.72,3.55,0.16)
    s.rail(((-5.2,-5.6),(-0.8,-5.6)),0.72,1.6,n=13)
    s.box(-11.3,5.3,-4.85,-4.55,3.05,3.55,mat='trim')  # arched sawnwork frieze band
    for i in range(13): s.win(((-11,-4.86),(5,-4.86)),(i+0.5)/13,0.55,3.08,3.52,'disc')
    s.brackets(((-11,-4.6),(5,-4.6)),3.55,n=20)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
