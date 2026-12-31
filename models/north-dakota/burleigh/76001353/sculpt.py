#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (76001353), 304 E. Broadway, Bismarck.
Evidence read/viewed 2026-12-30: US Post Office & Courthouse: 3 stories over raised basement, 100ft Broadway (south) x ~115ft deep after 1937, limestone ashlar, granite basement, banded rustication, arched ground windows, string courses/frieze, 3rd-floor colonnade recessed windows, hipped red-tile roof, broad central staircase 3 bays, 7 bays south/8 sides. Photo viewed (south+west).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='76001353'; NAME='U.S. Post Office and Courthouse'; GERS='3574d085-592c-42c3-bb70-a23e0ab7bf41'
ANG=0; EAVE=12.2; TOTAL=15.0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.58, 0.32, 0.26, 1]; ACCENT=[0.52, 0.5, 0.48, 1]; TEXTURE='ashlar'
ANCHOR=(-100.7871851, 46.8068484)
FOOTPRINTS=[
 {"gersId": '3574d085-592c-42c3-bb70-a23e0ab7bf41', "version": 2, "outline": [[-100.7870096, 46.8069925], [-100.7874324, 46.8069959], [-100.7874381, 46.8066638], [-100.7870111, 46.8066604], [-100.7870079, 46.8068467], [-100.7872857, 46.8068489], [-100.787285, 46.8068906], [-100.7870114, 46.8068884], [-100.7870096, 46.8069925]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000d668835d5e3259c003cfbd874b674740e473dd4a653259c0c74043a44b674740f6c7c562653259c0fdee67c240674740b205ce635e3259c0387de2a540674740650c62565e3259c059b1aec046674740f1868fe3623259c0232823d34667474068e89fe0623259c09439f13048674740112510655e3259c0c9c27c1e48674740d668835d5e3259c003cfbd874b674740',-100.7871851,46.8068484)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,12.2)
    s.roof_hip(X(0.05),X(0.95),Y(0.05),Y(0.95),12.2,15.0,inset=min(WD,DP)*0.22)

def identity(s):
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.071,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.214,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.357,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.643,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.786,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.929,1.3,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.071,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.214,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.357,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.500,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.643,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.786,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.929,1.3,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.071,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.214,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.357,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.500,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.643,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.786,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),0.929,1.3,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,1.6,4.8,"arch")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,6.0,8.8,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.083,1.2,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.250,1.2,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.417,1.2,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.583,1.2,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.750,1.2,9.4,11.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.917,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.083,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.250,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.417,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.583,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.750,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.917,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.083,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.250,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.417,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.583,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.750,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.917,1.2,1.6,4.8,"arch")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.083,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.250,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.417,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.583,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.750,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.917,1.2,6.0,8.8,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.083,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.250,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.417,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.583,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.750,1.2,9.4,11.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.95),Y(0.95))),0.917,1.2,9.4,11.6,"rect")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,1.5,mat='accent',off=0.08)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),5.2,5.9,mat='trim',off=0.10)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),8.9,9.3,mat='trim',off=0.09)
    s.steps(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,w=7.0,top=1.5,n=8)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.11,0.24,0.37,0.50,0.63,0.76,0.89): s.win(((X(0.95),Y(0.05)),(X(0.05),Y(0.05))),f,1.55,1.7,4.9,'arch')  # arched ground floor, south
    for f in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.column(X(0.05)+f*WD*0.90,Y(0.035),9.3,12.2,r=0.20)  # 3rd-floor colonnade, south
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.2m, total 15.0m from Section 7/photo proportions; Overture height 11.006318092346191.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
