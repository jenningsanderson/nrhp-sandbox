#!/usr/bin/env python3
"""Old Washington County Courthouse (81000469), 400 Frank Phillips Blvd., Bartlesville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). Old Washington County Courthouse Second Renaissance Revival: buff brick/reinforced concrete/stone, rusticated stone raised basement, stone pediments over ground entrances, two curved staircases to first-floor main entrance, monumental stone arch terminating over third-floor windows with electrified bosses, belt entablature below top windows, east curved wall six pilasters, brick/stone cornice+low parapet following arch. Photos viewed.
MATCH: score 90 point-in area 719.2 h11.60 margin 89.8; 34.4x28.1m fits. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 34.4m, v north depth 28.1m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000469"; NAME="Old Washington County Courthouse"; GERS="3ab20a53-af67-45d9-afec-6697f3ff0140"
ANG=0; EAVE=11.8; TOTAL=14.6; W=34.4; D=28.1
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.48, 0.42, 0.38, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.97155408,36.75044932)
FOOTPRINTS=[
 {'gersId': '3ab20a53-af67-45d9-afec-6697f3ff0140', 'version': 2, 'outline': [[-95.9714819, 36.7505385], [-95.9717584, 36.7505808], [-95.9718112, 36.7503626], [-95.9715632, 36.7503268], [-95.9714738, 36.7503593], [-95.971425, 36.7504082], [-95.9714372, 36.7504799], [-95.9714819, 36.7505385]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000fb496bc22cfe57c0c7f143a51160424040e7244a31fe57c0b5801a0813604240bd789a2732fe57c01e92b5e10b604240d17f6a172efe57c0fba765b50a604240effa71a02cfe57c0eedf06c60b6042401361c3d32bfe57c03bd33a600d6042408a07ef062cfe57c01667b1b90f604240fb496bc22cfe57c0c7f143a511604240",-95.97155408,36.75044932)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.25,W2+0.25,-D2-0.25,D2+0.25,EAVE,EAVE+0.65,mat='trim')
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,0,3.0,mat='accent')
    #STAGE2
    for i in range(8):
        t=(i+0.5)/8
        if i not in (3,4): s.win(Lf,t,1.5,4.2,7.6); s.win(Lf,t,1.5,8.8,11.2)
        s.win(Rt,t,1.5,4.2,7.6); s.win(Rt,t,1.5,8.8,11.2); s.win(F,t,1.5,4.2,7.6); s.win(Bk,t,1.5,8.8,11.2)
        s.win(Lf,t,1.2,0.8,2.6)
    s.win(Lf,0.5,2.4,3.0,6.4,'door'); s.win(Lf,0.5,4.6,6.4,12.6,'arch')
    #STAGE3
    s.box(-W2-0.45,-W2,-5.2,5.2,3.0,13.1,mat='trim'); s.win(((-W2-0.45,-5.2),(-W2-0.45,5.2)),0.5,5.2,6.2,12.8,'arch')
    s.band(-W2,W2,-D2,D2,8.35,8.8,mat='trim',off=0.16); s.band(-W2,W2,-D2,D2,11.35,11.8,mat='trim',off=0.18)
    for v in (-9,-5.4,-1.8,1.8,5.4,9): s.box(W2,W2+0.35,v-0.35,v+0.35,3.0,11.3,mat='trim')
    s.box(-W2-2.6,-W2,-4.5,4.5,2.55,3.0,mat='trim'); s.steps(Lf,0.5,w=6,top=3.0,n=8)

    #STAGE5 fix: monumental arch, curved staircases, east curved-wall pilasters
    s.win(((-W2-0.62,-5.6),(-W2-0.62,5.6)),0.5,6.4,6.0,13.2,'arch')  # monumental arch, prouder
    for i in range(7):  # arch voussoir blocks stepping over the opening
        f=i/6; v=-5.2+f*10.4; h=11.0+2.5*(1-(2*f-1)**2)
        s.box(-W2-0.85,-W2-0.35,v-0.45,v+0.45,h-0.35,h+0.35,mat='trim')
    for sgn in (-1,1):  # curved staircases flanking entry, stepped arc
        for i in range(6):
            f=i/5; s.box(-W2-2.6+f*1.4,-W2-0.4,sgn*(4.6-f*2.6)-0.85,sgn*(4.6-f*2.6)+0.85,0,0.5+f*2.5,mat='trim')
    for v in (-9,-5.4,-1.8,1.8,5.4,9):  # east pilasters, prouder with capitals
        s.box(W2,W2+0.62,v-0.5,v+0.5,3.0,11.3,mat='trim'); s.box(W2,W2+0.78,v-0.68,v+0.68,10.7,11.3,mat='trim')
    for t in (.2,.8): s.pyramid(-W2-0.35,-D2+t*2*D2,0.5,1.7,3.1,3.9,mat='trim')  # entrance pediments
    for v in (-3.6,0,3.6): s.win(((-W2-0.7,v-0.5),(-W2-0.7,v+0.5)),0.5,0.65,12.9,13.6,'disc')  # electrified bosses

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.8m/total 14.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
