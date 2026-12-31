#!/usr/bin/env python3
"""Parkdale Baptist Church (06001285), 127 Bride St., Parkdale, Ashley County, Arkansas.
Evidence: 1910 two-story frame Gothic Revival, modified cruciform plan, asbestos-shingle walls, composition-shingle roof, brick-pier foundation with lattice; south front gable flanked by recessed corner towers with double-pitched/pyramidal roofs and finials, small veranda entries under towers with metal awnings; front central bay two sets of four windows under pointed arch with tracery, flanking stacked pairs; cross-gable with four-window bays under tripartite pointed-arch windows; rear shed roof bisected by gable, four bays. Section 7 read; photo pages viewed.
MATCH: nearest candidate, dist 8.9 m, score 31.1, margin 31.1, area 390.9 m2; cruciform outline and south Bride St front fit. Assumptive nearest-footprint match (score <34): identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06001285"; NAME="Parkdale Baptist Church"; GERS="4d179ee4-2b3d-4fb8-be37-12c83601cce9"
ANG=0; EAVE=7.0; TOTAL=11.2
WALL=[0.78, 0.76, 0.7, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.22, 0.27, 0.34, 1]; TEXTURE="shingle-wall"
ANCHOR=(-91.5493626,33.12272592)
FOOTPRINTS=[
 {'gersId': '4d179ee4-2b3d-4fb8-be37-12c83601cce9', 'version': 4, 'outline': [[-91.5494403, 33.1226679], [-91.5494428, 33.1226366], [-91.549328, 33.1226301], [-91.5493229, 33.1226927], [-91.5492749, 33.1226899], [-91.5492663, 33.122795], [-91.5492957, 33.1227967], [-91.5492926, 33.1228347], [-91.5494742, 33.122845], [-91.5494883, 33.1226706], [-91.5494403, 33.1226679]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000afe6a5072ae356c06f62ed94b38f4040734122122ae356c075255d8eb28f4040bcb1a03028e356c0ab80d657b28f4040699c3c1b28e356c09efaf664b48f4040e000e95127e356c056067a4db48f4040e0d2d62d27e356c0618e1ebfb78f404057d526a927e356c0434761cdb78f4040d43b269c27e356c030a8250cb98f4040bbbfd5952ae356c012bd8c62b98f40403782f9d02ae356c0219793abb38f4040afe6a5072ae356c06f62ed94b38f4040",-91.5493626,33.12272592)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: cruciform massing - nave, cross arm, rear shed, twin towers
    s.walls(-6.5,2.5,-10.2,8.0,0,7.0)
    s.roof_gable(-6.5,2.5,-10.2,8.0,7.0,10.0,axis='v',over=0.35)
    s.walls(-11.2,8.6,-1.0,7.4,0,6.4)
    s.roof_gable(-11.2,8.6,-1.0,7.4,6.4,9.0,axis='u',over=0.35)
    s.walls(-6.0,6.4,8.0,12.8,0,5.2)
    s.roof_shed_v(-6.0,6.4,8.0,12.8,6.2,5.2)
    for cu,cv in ((-8.6,-8.2),(4.6,-7.2)):
        s.walls(cu-1.7,cu+1.7,cv-1.7,cv+1.7,0,8.6)
        s.pyramid(cu,cv,2.0,2.0,8.6,11.0)
    # STAGE2 openings/features
    F=((2.5,-10.2),(-6.5,-10.2))
    s.win(F,0.5,3.2,0.9,3.7,'gothic'); s.win(F,0.5,3.2,4.3,7.6,'gothic')  # central stacked fours
    for t in (0.14,0.86):
        s.win(F,t,1.3,1.0,3.5); s.win(F,t,1.3,4.4,6.7)
    for cu,cv in ((-8.6,-8.2),(4.6,-7.2)):
        s.win(((cu+1.2,cv-1.7),(cu-1.2,cv-1.7)),0.5,1.3,0.15,2.7,'door')  # tower veranda entries
        s.win(((cu+1.2,cv-1.7),(cu-1.2,cv-1.7)),0.5,0.8,5.6,7.6,'gothic')  # tower louver vents
        s.box(cu-1.0,cu+1.0,cv-2.5,cv-1.7,2.85,3.0,mat='roof')  # metal awnings
    for seg in (((8.6,7.4),(8.6,-1.0)),((-11.2,-1.0),(-11.2,7.4))):
        s.win(seg,0.5,3.0,1.2,5.6,'gothic')  # cross-gable four-window bays
    Bk=((6.4,12.8),(-6.0,12.8))
    for t in (0.18,0.45,0.72,0.9): s.win(Bk,t,1.0,1.2,3.4)
    s.win(Bk,0.32,1.1,0.15,2.5,'door')
    # STAGE3 materials/refinement
    s.band(-6.5,2.5,-10.2,8.0,0,0.6,mat='accent',off=0.07)  # lattice-covered pier foundation
    for cu,cv in ((-8.6,-8.2),(4.6,-7.2)):
        s.column(cu,cv,11.0,11.7,0.06,mat='trim')  # finials
        s.band(cu-1.7,cu+1.7,cv-1.7,cv+1.7,8.25,8.6,mat='trim',off=0.08)
    s.band(-11.2,8.6,-1.0,7.4,6.1,6.4,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 11.2m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
