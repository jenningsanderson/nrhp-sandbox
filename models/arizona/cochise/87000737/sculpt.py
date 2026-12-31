#!/usr/bin/env python3
"""Briscoe, Benjamin E., House (87000737), 358 N. Bowie, Willcox.
Evidence read/viewed: Ca.1898 Craftsman Bungalow, wood frame clapboard, documented 40x60ft, L-plan in sketch, cross-gable roofs (gable-front wing + side wing, not single gable), recessed platform verandah with closed rail/wood piers, central recessed entry, left wing added ca.1920, chimney visible in photo. Inventory form + photo (Text not digitized; Photos fetched cache-first).
MATCH: Two near footprints; L-shaped 11-point 234.6m2 footprint 11.0m chosen over rectangular 188.9m2 at 10.4m by L-plan sketch + 40x60ft size convergence. Score 29.0, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.7m at 89.3deg, v depth 16.2m, modelled block offset (-0.3,-0.7) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000737"; NAME='Briscoe, Benjamin E., House'; GERS="fd36c8d6-2f96-40d6-93f4-79a89f0b9c97"
ANG=89.3; EAVE=3.6; TOTAL=6.4; W=17.7; D=16.2; OX=-0.3; OY=-0.7
WALL=[0.91, 0.88, 0.8, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.5, 0.44, 0.36, 1]; TEXTURE="wood"
ANCHOR=(-109.83917181,32.25778345)
FOOTPRINTS=[
 {'gersId': 'fd36c8d6-2f96-40d6-93f4-79a89f0b9c97', 'version': 2, 'outline': [[-109.8392072, 32.2578355], [-109.8392493, 32.257836], [-109.8392506, 32.2577438], [-109.8391958, 32.2577432], [-109.8391964, 32.2577009], [-109.839111, 32.2577], [-109.8391102, 32.2577511], [-109.8390785, 32.2577507], [-109.8390769, 32.2578599], [-109.8392068, 32.2578613], [-109.8392072, 32.2578355]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000056a41d92b5755bc0b81ff0c000214040382cb242b6755bc0a0dd21c5002140407f092648b6755bc096dfb3bffd20404032fc4c62b5755bc01962abbafd204040f13ad164b5755bc02cd3d457fc204040b0ad9ffeb3755bc0f0164850fc2040405caf44fbb3755bc00781f0fcfd204040b6114f76b3755bc0b48295f9fd2040400f15996fb3755bc094b99e8d012140402c257090b5755bc0b8335d990121404056a41d92b5755bc0b81ff0c000214040",-109.83917181,32.25778345)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # L-plan cross-gable in footprint frame (u north, front south = -u end)
    s.walls(OX-8.5,OX+1.5,OY-7.5,OY+1.5,0,EAVE)       # gable-front wing (east in world)
    s.walls(OX-8.5,OX+8.5,OY+1.5,OY+7.8,0,EAVE)       # side wing
    s.roof_gable(OX-8.5,OX+1.5,OY-7.5,OY+1.5,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(OX-8.5,OX+8.5,OY+1.5,OY+7.8,EAVE,TOTAL-0.5,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls
    FF=((OX-8.5,OY-7.5),(OX-8.5,OY+1.5))
    s.win(FF,0.5,1.15,0.2,2.65,'door')
    for t in (0.18,0.82): s.win(FF,t,1.05,0.95,2.65)
    s.win(FF,0.5,0.95,4.15,5.55)  # gable window in photo
    SF=((OX-8.5,OY+7.8),(OX+8.5,OY+7.8))
    for t in (0.14,0.3,0.5,0.7,0.86): s.win(SF,t,1.05,0.95,2.65)
    for t in (0.25,0.75): s.win(((OX-8.5,OY-7.5),(OX+1.5,OY-7.5)),t,1.0,0.95,2.6)
    for t in (0.3,0.7):
        s.win(((OX+8.5,OY+7.8),(OX+8.5,OY+1.5)),t,1.0,0.95,2.6)
        s.win(((OX+1.5,OY-7.5),(OX+1.5,OY+1.5)),t,1.0,0.95,2.6)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # recessed verandah attached across front + side: deck, piers, shed roof, closed rail
    # stage 5: recessed verandah made legible - deeper, piers, closed rail, lower roof
    s.box(OX-11.3,OX-8.5,OY-7.5,OY+7.8,0,0.32,mat='trim')
    for v in (-7.1,-3.55,0,3.55,7.4):
        s.box(OX-11.25,OX-10.75,OY+v-0.26,OY+v+0.26,0.32,3.0,mat='trim')  # piers/posts
        s.box(OX-11.35,OX-10.65,OY+v-0.34,OY+v+0.34,0,0.55,mat='accent')  # pier bases
    s.roof_shed_u(OX-11.55,OX-8.5,OY-7.7,OY+8.0,2.95,3.45,over=0.12)
    s.box(OX-11.15,OX-10.9,OY-7.3,OY+7.6,0.32,1.0,mat='wall')  # closed verandah rail
    s.rail(((OX-11.0,OY-7.3),(OX-11.0,OY+7.6)),1.0,1.12,n=15)
    for hz in (1.25,2.05,2.85):  # clapboard shadow bands on modelled front/side walls
        s.box(OX-8.56,OX-8.44,OY-7.5,OY+7.8,hz,hz+0.07,mat='accent')
    s.chimney(OX+1.8,OY+3.4,5.4,7.1,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
