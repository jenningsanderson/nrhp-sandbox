#!/usr/bin/env python3
"""Calhoun County Courthouse (76000390), Courthouse Sq., Hampton.
Evidence: 1909 two-story brick Calhoun County Courthouse, cut-stone trim/water table, rusticated brick foundation, rectangular central wing flanked by projections, hipped pressed-metal/clay-tile roofs, north facade three sections: central double entry stone arch/semicircular transom, arched first-floor windows keystones, paired rectangular second-floor windows with transoms, denticulated cornice, central gable dormer, west 2.5-story tower low hipped roof, NE clock tower pyramidal cupola paired arched openings four-faced clock, west two-story gabled entry bay. Section 7 read, photos viewed (Photos PDF placeholder).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 564.6m2, margin 90; outline main north block + south-east wing/addition. Identity confident; south wing modelled lower as addition.
Frame: u at 0deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="76000390"; NAME="Calhoun County Courthouse"; GERS="d9df94c2-a376-4a37-893d-a73dbe42f321"
ANG=0; EAVE=8.0; TOTAL=17.5
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-92.4721901625, 33.5376052125)
FOOTPRINTS=[{'gersId': 'd9df94c2-a376-4a37-893d-a73dbe42f321', 'version': 4, 'outline': [[-92.4723678, 33.5377684], [-92.4723715, 33.537603], [-92.4721906, 33.5376002], [-92.4721934, 33.5374773], [-92.4720888, 33.5374756], [-92.4720866, 33.5375762], [-92.4721134, 33.5375766], [-92.4721092, 33.5377644], [-92.4723678, 33.5377684]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000be2b27463b1e57c03f694d98d5c44040ff03ac553b1e57c0a19dd32cd0c44040a21eec5e381e57c05aa95615d0c44040c598aa6a381e57c0d3eb600eccc44040b433f1b3361e57c0f1321e00ccc440404ff8b6aa361e57c0d10d034ccfc4404037401f1b371e57c0250c5e4fcfc4404002898109371e57c0fe79bf76d5c44040be2b27463b1e57c03f694d98d5c44040",-92.4721901625,33.5376052125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-16.8,7.5,-0.5,18,0,8.0); s.roof_hip(-16.8,7.5,-0.5,18,8.0,10.6,7,over=0.45)
    s.walls(0,9.6,-14.3,-0.5,0,3.8); s.roof_hip(0,9.6,-14.3,-0.5,3.8,5.0,4,over=0.35)
    s.walls(-16.8,-11,12,18,0,10.5); s.roof_hip(-16.8,-11,12,18,10.5,12.0,2.2,over=0.35)
    s.walls(2,7.5,12.5,18,0,13.5); s.pyramid(4.75,15.25,3.1,3.1,13.5,17.5)
    # Stage 2: openings/features
    F=((-16.8,18),(7.5,18)); s.win(F,0.52,2.0,0.2,3.4,'arch')
    for t in (0.34,0.70):
        s.win(F,t,1.5,1.0,3.6,'arch')
    for t in (0.38,0.47,0.57,0.66): s.win(F,t,1.1,4.8,7.2)
    for seg,ts in [(((-16.8,12),(-16.8,0)),(0.2,0.5,0.8)),(((7.5,12),(7.5,0)),(0.2,0.5,0.8)),(((-11,-0.5),(0,-0.5)),(0.3,0.7))]:
        for t in ts: s.win(seg,t,1.2,1.0,3.6,'arch'); s.win(seg,t,1.1,4.8,7.2)
    s.win(((-16.85,18),(-11,18)),0.5,1.1,1.0,3.6,'arch'); s.win(((-16.85,18),(-11,18)),0.5,0.9,8.6,10.0)
    s.win(((2,18),(7.5,18)),0.5,1.2,1.0,3.6,'arch'); s.win(((2,18),(7.5,18)),0.5,1.4,11.2,13.0,'arch')
    s.win(((7.55,18),(7.55,12.5)),0.5,1.4,11.2,13.0,'arch')
    for t in (0.3,0.7): s.win(((0,-14.3),(9.6,-14.3)),t,1.1,1.0,2.7)
    # Stage 3: materials/refinement
    s.band(-16.8,7.5,-0.5,18,7.7,8.0,mat='accent',off=0.14); s.band(-16.8,7.5,-0.5,18,0.7,1.0,mat='accent',off=0.12)
    s.dormer(-4,17.2,'N',8.2,w=2.2,h=1.7,depth=2.2)
    s.win(((2,18.05),(7.5,18.05)),0.5,1.5,12.2,13.7,'disc'); s.steps(((-9,18),(2,18)),0.68,w=3.0,top=0.5,n=3)
    s.chimney(-8,8,9.6,11.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 17.5m from nomination form, photo proportion and footprint scale; Overture height 7.050041675567627 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
