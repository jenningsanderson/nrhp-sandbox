#!/usr/bin/env python3
"""Old Post Office Block (86003364), 54--72 Hanover St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1876 Old Post Office (Mirror) Block: 3-story red brick High Victorian Italianate, 100ft Hanover St (south) facade, T-plan, main block 70ft deep, 3-story 40ft-wide rear ell north 96ft to Derryfield Lane, 1-story mid-20c wings filling lot; facade 3 symmetrical elements, 4 brick piers, granite belt courses, 10-bay storefront with 3 recessed entrances + cast-iron cornice, 15-bay upper facade red pressed brick with granite sills/beltcourses and carved label/hood moulds, central bays flat/segmental/round/lancet arches, former pediment gone, bracketed/arcaded frieze cornice. Photo 1 south facade viewed.
MATCH: Chosen 14bebb19 1163.4m2 score90 dist0 point-in-footprint, 29.6m facade = 100ft, T/ell plan to north; adjacent e1cb0b71 is Harrington-Smith Block (86003367), rejected here. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003364"; NAME="Old Post Office Block"; GERS="14bebb19-d914-4dd3-8e36-a926c2d4862a"
ANG=0; EAVE=13.2; TOTAL=14.0
WALL=[0.55, 0.26, 0.2, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-71.46149796,42.991229329999996)
FOOTPRINTS=[
 {'gersId': '14bebb19-d914-4dd3-8e36-a926c2d4862a', 'version': 1, 'outline': [[-71.4616798, 42.9910146], [-71.4613159, 42.9910149], [-71.4613161, 42.9911159], [-71.4613162, 42.9912021], [-71.4613164, 42.991414], [-71.461577, 42.9914138], [-71.4615769, 42.9912906], [-71.4616005, 42.9912905], [-71.4616004, 42.9912685], [-71.4616804, 42.9912684], [-71.4616798, 42.9910146]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000538e6e298cdd51c0e46d0091d97e4540fde71f3386dd51c0a3ac8493d97e454092a7f63386dd51c0d685c4e2dc7e45405c07623486dd51c0ff9cddb5df7e4540f1c6383586dd51c0f56569a7e67e45407ee5417a8add51c0cbe6bba5e67e4540b385d6798add51c086ea419ce27e45404ed4d2dc8add51c0f12a6b9be27e4540837467dc8add51c00987dee2e17e454012cdf22b8cdd51c075c707e2e17e4540538e6e298cdd51c0e46d0091d97e4540",-71.46149796,42.991229329999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-14.8,14.8,-23.7,-3.0,0,13.2)  # main block, facade south -v
    s.box(-15.0,15.0,-23.9,-2.8,13.2,13.55,mat='roof')
    s.walls(-6.4,12.5,-3.0,20.4,0,12.4)  # rear ell
    s.box(-6.6,12.7,-3.2,20.6,12.4,12.7,mat='roof')
    s.walls(12.5,14.8,-3.0,20.4,0,4.2)  # east 1-story wing
    s.walls(-14.8,-6.4,-3.0,4.3,0,4.2)  # west 1-story wing/dock

    F=((-14.8,-23.7),(14.8,-23.7))
    for i in range(15):
        u=-13.8+i*1.97; t=(u+14.8)/29.6
        kind='arch' if 5<=i<=9 else 'rect'
        s.win(F,t,1.05,5.1,8.3,kind); s.win(F,t,1.05,9.3,12.4,kind)
    for i in range(10):
        u=-13.3+i*2.96; t=(u+14.8)/29.6
        if i in (2,5,7): s.win(F,t,1.7,0.15,3.9,'door')
        else: s.win(F,t,2.2,0.5,4.0)
    for seg in (((14.8,-23.7),(14.8,-3.0)),((-14.8,-3.0),(-14.8,-23.7))):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.0,5.2,8.2,'arch'); s.win(seg,t,1.0,9.4,12.3)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((-6.4,20.4),(12.5,20.4)),t,1.0,5.2,8.2); s.win(((-6.4,20.4),(12.5,20.4)),t,1.0,9.2,11.8)

    for h0,h1 in ((4.55,4.95),(8.75,9.05),(12.55,13.2)):
        s.band(-14.8,14.8,-23.7,-3.0,h0,h1,mat='trim',off=0.13)
    s.brackets(((-14.8,-23.95),(14.8,-23.95)),13.15,n=30)
    for u in (-14.6,-5.0,5.0,14.6): s.box(u-0.45,u+0.45,-23.95,-23.55,0,13.2,mat='wall')  # facade piers
    s.box(-14.9,14.9,-24.05,-23.6,4.15,4.55,mat='trim')  # storefront sign architrave/cornice
    # stage-5 polish: granite label moulds over central arched bays, granite
    # pier bases, and regular rear-ell side windows (geometry already passed)
    for i in range(5,10):
        u=-13.8+i*1.97
        s.box(u-0.68,u+0.68,-23.82,-23.62,8.32,8.52,mat='trim')
        s.box(u-0.68,u+0.68,-23.82,-23.62,12.42,12.58,mat='trim')
    for u in (-14.6,-5.0,5.0,14.6):
        s.box(u-0.52,u+0.52,-24.0,-23.5,0,0.55,mat='trim')  # granite pier bases
    for seg in (((12.5,-1.0),(12.5,19.0)),((-6.4,19.0),(-6.4,5.0))):
        for t in (0.18,0.38,0.58,0.78):
            s.win(seg,t,1.0,5.2,8.2); s.win(seg,t,1.0,9.2,11.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 14.0m cornice, 3 tall commercial stories from photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
