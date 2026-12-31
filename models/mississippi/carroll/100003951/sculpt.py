#!/usr/bin/env python3
"""Carrollton Community House (100003951), 305 Lexington St., Carrollton.
Evidence: 1935-36 WPA Rustic log community house, 1-story stacked peeled round pine logs saddle-notched with cement chinking, brick piers, hipped asphalt roof, massive stacked-stone exterior chimneys at each end; front east, centered recessed entrance under hipped porch roof on round wood posts, double wood doors; north-end meeting-room wing, west rear kitchen/bath projection, 6/6 windows; floor plan long N-S ball room + meeting room north + kitchen SW. Photos PDF not digitized; photos embedded in Text PDF viewed.
MATCH: 212dc0f6 score 120.0 point-in-footprint + polygon overlap; outline 26.0x31.3 m rotated ~16 deg, long axis N-S as plan.
Frame: u width 29m at -106deg, v depth 15m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003951"; NAME="Carrollton Community House"; GERS="212dc0f6-117d-46aa-afc8-42a952fd79fe"
ANG=-106; EAVE=3.6; TOTAL=5.6; W=29; D=15
WALL=[0.38, 0.28, 0.2, 1]; ROOF=[0.42, 0.33, 0.26, 1]; ACCENT=[0.24, 0.2, 0.16, 1]; TEXTURE="log"
ANCHOR=(-89.9203358,33.5039082)
FOOTPRINTS=[
 {'gersId': '212dc0f6-117d-46aa-afc8-42a952fd79fe', 'version': 4, 'outline': [[-89.920432, 33.5038889], [-89.920464, 33.5037925], [-89.9202697, 33.5037476], [-89.9201839, 33.5040061], [-89.9202911, 33.5040308], [-89.9203155, 33.5039572], [-89.9203504, 33.5039653], [-89.9203797, 33.5038768], [-89.920432, 33.5038889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000488c9e5be87a56c0a128756e7fc040404d49d6e1e87a56c02cbccb457cc04040fc3fe2b2e57a56c020b825cd7ac040409133034be47a56c0043e9a4583c040403153a40ce67a56c09f16cd1484c040401fa0fb72e67a56c0b84a66ab81c0404013375d05e77a56c0cfe858ef81c04040bfd94180e77a56c0489bf4087fc04040488c9e5be87a56c0a128756e7fc04040",-89.9203358,33.5039082)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (front east at +v, long axis u)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.0,over=0.35)  # lower, tight to log walls
    s.walls(7.5,W2,-D2-0.8,D2+0.8,0,3.4)  # north meeting-room wing, slightly wider
    s.roof_hip(7.5,W2+0.3,-D2-0.8,D2+0.8,3.4,5.2,inset=3.2,over=0.3)
    s.walls(4,11,-D2-3.2,-D2,0,3.2)  # west rear kitchen/bath projection
    s.roof_hip(4,11,-D2-3.2,-D2,3.2,4.6,inset=2.2,over=0.3)
    s.win(((4,-D2-3.2),(11,-D2-3.2)),0.5,1.1,0.1,2.6,'door')
    # Openings/features
    s.win(F,0.5,2.0,0.1,2.9,'door')
    for t in (0.1,0.22,0.34,0.66,0.78,0.9): s.win(F,t,1.1,1.0,2.7)
    for seg in (Lf,Rt):
        for t in (0.3,0.5,0.7): s.win(seg,t,1.1,1.0,2.7)
    for t in (0.15,0.35,0.65,0.85): s.win(Bk,t,1.1,1.0,2.7)
    # Features/materials (stage-5)
    for u in (-W2-0.15,W2+0.15):  # massive stacked-stone end chimneys, integral
        s.box(u-1.15,u+1.15,-1.15,1.15,0,2.4,mat='trim'); s.box(u-0.92,u+0.92,-0.92,0.92,2.4,6.3,mat='trim')
        s.box(u-1.05,u+1.05,-1.05,1.05,6.3,6.55,mat='roof')
    for hh in (0.9,1.7,2.5,3.3): s.band(-W2,W2,-D2,D2,hh,hh+0.09,mat='trim')  # cement chinking
    for u in (-W2,W2):  # saddle-notched log corners
        for v in (-D2,D2): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,EAVE,mat='wall')
    s.box(-3.4,3.4,D2-0.4,D2+2.2,0.15,0.35,mat='trim')  # recessed centered porch
    for u in (-3.1,-1.05,1.05,3.1): s.column(u,D2+1.9,0.35,3.05,0.16,mat='wall')
    s.roof_hip(-3.6,3.6,D2-0.6,D2+2.4,3.05,4.3,inset=2.0,over=0.25)
    for u in (-W2+1,-W2/2,0,W2/2,W2-1): s.box(u-0.3,u+0.3,D2-0.2,D2+0.25,0,0.5,mat='trim')
    s.steps(F,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
