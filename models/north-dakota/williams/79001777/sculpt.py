#!/usr/bin/env python3
"""James Memorial Library (79001777), 621 1st Ave., W., Williston.
Evidence read/viewed 2026-12-30: Beaux-Arts/Neoclassical cream Hebron brick library, cross plan, limestone detail, five-bay facade with projecting central pedimented portico of paired Tuscan columns, round-arched windows, dentilled cornice/pediment with shield, low hipped standing-seam metal roof, octagonal dome, 1960s flat-roof two-story NW wing. Photo viewed.
Match: certain: point-in, name-sim 1.00 James Memorial Library, score 115. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='79001777'; NAME='James Memorial Library'; GERS='636edad3-edee-42a7-a728-5ada2309447d'
ANG=0; EAVE=6.4; TOTAL=12.8
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.32, 0.34, 0.36, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='brick'
ANCHOR=(-103.62443201666666,48.15010552222222)
FOOTPRINTS=[
 {"gersId": '636edad3-edee-42a7-a728-5ada2309447d', "version": 1, "outline": [[-103.6245025, 48.1501494], [-103.6246157, 48.1501398], [-103.624614, 48.1501318], [-103.6246122, 48.1501239], [-103.6245893, 48.1500211], [-103.6244768, 48.1500323], [-103.6244708, 48.1500052], [-103.6243393, 48.1500182], [-103.6243488, 48.1500607], [-103.6242863, 48.1500669], [-103.6242911, 48.1500888], [-103.6242947, 48.1501048], [-103.6242992, 48.1501248], [-103.6243041, 48.1501471], [-103.624357, 48.1501419], [-103.6243676, 48.1501897], [-103.6244998, 48.1501791], [-103.6245071, 48.1501739], [-103.6245025, 48.1501494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000130000004c7155d9f7e759c0cb417518381348405d0421b4f9e759c0fb69edc737134840eba7ffacf9e759c0788bd18437134840b0eb72a5f9e759c08a6c8c42371348409e3b6645f9e759c0df1a33e43313484016478a6df7e759c0fdeb264234134840a5d35f54f7e759c06f1dd25e33134840e2c6d22cf5e759c00367dfcb331348400053ab54f5e759c01a75633035134840d075864ef4e759c026db656435134840c46ba862f4e759c079bf1b1c361348403be4c171f4e759c07f7c53a236134840d0baa184f4e759c0c628194a371348408f102f99f4e759c06c0b2a0538134840d6011077f5e759c031218bd937134840a6ab85a3f5e759c018d9846a39134840f25602cef7e759c07885991139134840aba7a0ecf7e759c03c9bfae5381348404c7155d9f7e759c0cb41751838134840',-103.62443201666666,48.15010552222222)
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
    s.walls(X(0.34),X(0.92),Y(0.16),Y(0.84),0,EAVE)
    s.roof_hip(X(0.34),X(0.92),Y(0.16),Y(0.84),EAVE,8.6,3.2)
    s.walls(X(0.04),X(0.34),Y(0.30),Y(0.86),0,6.0)
    s.box(X(0.04),X(0.34),Y(0.30),Y(0.86),6.0,6.4,mat='roof')
    s.walls(X(0.86),X(0.97),Y(0.36),Y(0.64),0,6.9)
    s.pyramid(X(0.915),Y(0.5),WD*0.055,DP*0.15,6.9,8.2)

def identity(s):
    s.win(((X(0.97),Y(0.36)),(X(0.97),Y(0.64))),0.500,1.6,0.4,3.4,"door")
    s.win(((X(0.34),Y(0.16)),(X(0.92),Y(0.16))),0.167,1.2,1.8,4.6,"arch")
    s.win(((X(0.34),Y(0.16)),(X(0.92),Y(0.16))),0.500,1.2,1.8,4.6,"arch")
    s.win(((X(0.34),Y(0.16)),(X(0.92),Y(0.16))),0.833,1.2,1.8,4.6,"arch")
    s.win(((X(0.92),Y(0.84)),(X(0.34),Y(0.84))),0.167,1.2,1.8,4.6,"arch")
    s.win(((X(0.92),Y(0.84)),(X(0.34),Y(0.84))),0.500,1.2,1.8,4.6,"arch")
    s.win(((X(0.92),Y(0.84)),(X(0.34),Y(0.84))),0.833,1.2,1.8,4.6,"arch")
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.84))),0.250,1.1,1.8,4.6,"arch")
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.84))),0.750,1.1,1.8,4.6,"arch")

def finish(s):
    s.cyl(X(0.63),Y(0.5),2.3,8.2,9.6,mat='accent',seg=8)
    s.cone(X(0.63),Y(0.5),2.55,9.6,12.2,mat='accent',seg=12)
    s.box(X(0.63)-0.08,X(0.63)+0.08,Y(0.5)-0.08,Y(0.5)+0.08,12.2,TOTAL,mat='trim')
    s.column(X(0.99),Y(0.40),0,6.4,0.30)
    s.column(X(0.99),Y(0.60),0,6.4,0.30)
    s.band(X(0.34),X(0.92),Y(0.16),Y(0.84),5.9,6.45,mat='trim',off=0.09)
    s.steps(((X(0.97),Y(0.36)),(X(0.97),Y(0.64))),0.5,w=3.0,top=0.8,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, total 12.8m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
