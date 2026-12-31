#!/usr/bin/env python3
"""Smith, J.H., Grocery Store and Filling Station (04000720), 1835 Old Ranch Rd., Dragoon.
Evidence read/viewed: One-story wood grocery/filling station, ~2473 sq ft, moderately pitched gabled corrugated-tin roof, vertical board walls, false-front parapet and large flat filling-station canopy on tall posts attached at front, storefront door/windows. Photos 1-3 viewed.
MATCH: Score 36.7, dist 3.3m, area 257.4m2, only candidate within 370m; footprint includes canopy extent. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.8m at 135.2deg, v depth 16.4m, modelled block offset (0.2,-0.4) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000720"; NAME='Smith, J.H., Grocery Store and Filling Station'; GERS="efcaf9ca-d249-4883-b706-0ee84d2ddb8d"
ANG=135.2; EAVE=3.7; TOTAL=5.4; W=18.8; D=16.4; OX=0.2; OY=-0.4
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.58, 0.58, 0.6, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-110.03781884,32.02745565)
FOOTPRINTS=[
 {'gersId': 'efcaf9ca-d249-4883-b706-0ee84d2ddb8d', 'version': 1, 'outline': [[-110.0378641, 32.0275113], [-110.0379329, 32.0274529], [-110.0378406, 32.0273747], [-110.0378273, 32.027386], [-110.0378138, 32.0273746], [-110.0377448, 32.0274331], [-110.0377268, 32.0274179], [-110.0376856, 32.0274528], [-110.0378262, 32.027572], [-110.037881, 32.0275256], [-110.0378641, 32.0275113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000051cc8b5d6c825bc09ee2827d85034040513c1d7e6d825bc016d79d938303404081ddfafa6b825bc0719ea00381034040581932c36b825bc0232f6b62810340409995928a6b825bc0dcdec9028103404005662a696a825bc0f9a985ed82034040b20bab1d6a825bc09ae9036e82034040eee1dc7069825bc08117c79283034040a5fb94be6b825bc08524b37a87034040f2086ea46c825bc0c1e677f58503404051cc8b5d6c825bc09ee2827d85034040",-110.03781884,32.02745565)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # stage 5: store 17.6x12.6m=222m2 ~ documented 2473sqft, behind canopy (footprint incl. canopy)
    s.walls(OX-8.8,OX+8.8,OY-5.6,OY+7.0,0,EAVE)
    s.roof_gable(OX-8.8,OX+8.8,OY-5.6,OY+7.0,EAVE,TOTAL,axis='u',over=0.3)
    # Stage 2: openings/features on modelled walls
    FF=((OX-8.8,OY+7.0),(OX+8.8,OY+7.0)); Lf=((OX-8.8,OY-5.6),(OX-8.8,OY+7.0)); Rt=((OX+8.8,OY+7.0),(OX+8.8,OY-5.6)); Bk=((OX+8.8,OY-5.6),(OX-8.8,OY-5.6))
    s.win(FF,0.30,1.2,0.2,2.7,'door'); s.win(FF,0.52,1.5,0.9,2.6); s.win(FF,0.74,1.5,0.9,2.6); s.win(FF,0.90,1.0,0.9,2.4)
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,0.95,1.0,2.5); s.win(Rt,t,0.95,1.0,2.5); s.win(Bk,t,0.95,1.0,2.5)
    # Stage 3: materials/refinement (porches attached, documented features only)
    s.box(OX-8.8,OX+8.8,OY+6.82,OY+7.05,EAVE,TOTAL+0.55,mat='wall')  # false-front parapet on modelled front
    # attached filling canopy: flat slab on tall posts, tied to front wall
    s.box(OX-8.3,OX+1.5,OY+7.0,OY+12.6,4.35,4.62,mat='roof')
    s.box(OX-8.3,OX+1.5,OY+12.35,OY+12.6,3.75,4.62,mat='accent')
    for u in (OX-7.9,OX+1.1): s.column(u,OY+12.25,0,4.35,0.14)
    s.steps(FF,0.30,w=1.8,top=0.25,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
