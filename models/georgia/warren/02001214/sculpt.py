#!/usr/bin/env python3
""" Warrenton Gymnasium--Auditorium (02001214), 304 S. Gibson St., Warrenton.
Evidence: 1937 Neoclassical Revival brick gymnasium-auditorium, rectangular, dominant east portico/pediment with four Ionic pilasters, three double doors with fanlight transoms, circular gable vent, seven large round-arch 6/6 windows each north and south facade, west rear quarter-circle gable vents, four main-level 6/6 windows, basement windows/exits, rear chimney, asphalt roof. Photos 1-4 viewed.
MATCH: score 90.0 point-in-footprint, dist 0, area 870.8 m2, margin 66.1; 36.9x23.6 m rectangle matches gym hall. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02001214"; NAME='Warrenton Gymnasium--Auditorium'; GERS="2815bae6-c13d-43bb-abae-582fe9137686"
ANG=0; EAVE=7.0; TOTAL=9.8
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.83, 1]; TEXTURE="brick"
ANCHOR=(-82.66143067,33.40395548)
FOOTPRINTS=[
 {'gersId': '2815bae6-c13d-43bb-abae-582fe9137686', 'version': 3, 'outline': [[-82.6612329, 33.4038478], [-82.6612315, 33.4040613], [-82.6616284, 33.4040632], [-82.6616299, 33.4038496], [-82.6612329, 33.4038478]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008322cca351aa54c0e1c7e248b1b3404071e5ec9d51aa54c0258ada47b8b34040b506a51e58aa54c031c2ca57b8b3404091a3ef2458aa54c05840fc57b1b340408322cca351aa54c0e1c7e248b1b34040",-82.66143067,33.40395548)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-18.5,18.5,-11.9,11.9,0,EAVE)
    s.roof_gable(-18.5,18.5,-11.9,11.9,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.10,0.23,0.36,0.50,0.64,0.77,0.90):
        s.win(((-18.5,11.9),(18.5,11.9)),t,1.7,2.0,5.9,'arch')
        s.win(((18.5,-11.9),(-18.5,-11.9)),t,1.7,2.0,5.9,'arch')
    E=((18.5,-11.9),(18.5,11.9)); Wf=((-18.5,11.9),(-18.5,-11.9))
    for t in (0.32,0.5,0.68): s.win(E,t,2.0,0.2,3.6,'arch')
    for t in (0.22,0.42,0.58,0.78): s.win(Wf,t,1.15,2.2,5.2)
    s.win(Wf,0.32,1.6,0.2,2.6,'door'); s.win(Wf,0.68,1.6,0.2,2.6,'door')
    s.win(E,0.5,0.95,7.7,8.65,'disc')
    # Stage 3: materials/refinement
    s.box(18.5,20.1,-7.5,7.5,5.9,6.45,mat='trim')  # portico entablature
    s.prism([(20.1,-7.5),(20.1,7.5),(18.5,7.5),(18.5,-7.5)],6.45,6.5,mat='trim')
    for v in (-6.4,-2.2,2.2,6.4): s.column(19.8,v,0.4,5.9,0.30)
    s.box(18.5,20.3,-8.0,8.0,0,0.4,mat='trim')
    s.band(-18.5,18.5,-11.9,11.9,6.65,7.0,mat='trim',off=0.07)
    s.chimney(-17.8,0,8.2,10.6,0.9)
    s.steps(((20.3,-8.0),(20.3,8.0)),0.5,w=9.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7m/ridge 9.8m from tall single-volume gym and photos; Overture height 4.98m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
