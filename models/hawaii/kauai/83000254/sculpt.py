#!/usr/bin/env python3
"""Kilauea School administration-classroom building (1922), Kolo Rd, Kilauea.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF pp.1-6 (1981 SHPO):
single-story nine-room U-shaped board-and-batten building, red corrugated-metal
gable roof, courtyard lanai under overhanging eaves on paired posts with simple
balustrade, prominent central pediment-like gablet with rectangular louver and
'Kilauea School' sign, modest end gablets, five-panel doors off lanai with
louver transoms, groups of six 6x6 double-hung windows opposite entries,
cream sand paint, raised on posts with lattice, exposed rafters. Cafeteria
(NW) and teacher cottage (E) are separate buildings, NOT modelled.
MATCH FLAG (held-candidate): chosen Overture footprint fb4d7dd8 (281.8 m2,
29.5 m from NRHP point) is a fragmented ML piece, far smaller than the real
U; stage-5 U widened to Photo 1 proportions (26.0x17.5 m, plan ~266 m2 vs
281.8 m2 fragment) on the fragment's axes; footprint fit stays low. Anchor = footprint
ring vertex-mean, never the NRHP point. Frame u at -33 deg (ESE along main
bar), v NNE; courtyard opens to -v (SW, toward lawn/photo viewpoint).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000254"; NAME="Kilauea School"; GERS="fb4d7dd8-b824-46bc-8746-9bf1eb32a3c2"
ANG=-33; EAVE=4.3; TOTAL=5.9
WALL=[0.93, 0.88, 0.74, 1]; ROOF=[0.55, 0.16, 0.12, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-159.40953316666665,22.2081695)
FOOTPRINTS=[
 {'gersId': 'fb4d7dd8-b824-46bc-8746-9bf1eb32a3c2', 'version': 4, 'outline': [[-159.409404, 22.208207], [-159.409537, 22.208288], [-159.409598, 22.208204], [-159.409545, 22.208171], [-159.409598, 22.208098], [-159.409517, 22.208049], [-159.409404, 22.208207]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000040db6ad619ed63c05ccccf0d4d35364010b056ed1aed63c03526c45c5235364039d0436d1bed63c079e57adb4c353640b1a71dfe1aed63c0c2f9d4b14a35364039d0436d1bed63c0ee5c18e945353640fe4465c31aed63c02bf702b34235364040db6ad619ed63c05ccccf0d4d353640",-159.40953316666665,22.2081695)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix round (judge 2.80 HELD): widened shallow U (26.0 x 17.5 m,
    # plan ~266 m2 vs 281.8 m2 fragment), six-sash groups, end gablets,
    # raised central pediment, posts+lattice base, wing transoms, outer rafters.
    def lattice(p,q):
        L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(2,int(L/0.30))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
            b=(p[0]+(q[0]-p[0])*(i+0.55)/n,p[1]+(q[1]-p[1])*(i+0.55)/n)
            s.seg(a,b,0.06,0.56,mat="trim",off=0.02)
        m=max(2,int(L/2.4))
        for i in range(m+1):
            u=p[0]+(q[0]-p[0])*i/m; v=p[1]+(q[1]-p[1])*i/m
            s.box(u-0.09,u+0.09,v-0.09,v+0.09,0,0.62,mat="trim")  # raised posts
    def grp6(seg,tc,h0=1.25,h1=3.55):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for k in range(6):  # six narrow tall 6/6 sash, consistent 0.62 m module
            s.win(seg,tc+(k-2.5)*0.62/L,0.5,h0,h1)
    # deck slabs only (no solid base block); lattice+posts below
    s.box(-13,13,3.0,9.5,0.56,0.72,mat="trim")
    s.box(-13,-8.6,-8,3.0,0.56,0.72,mat="trim"); s.box(8.6,13,-8,3.0,0.56,0.72,mat="trim")
    for p,q in [((-13,9.5),(13,9.5)),((-13,3.0),(-13,-8)),((13,-8),(13,3.0)),
                ((-13,-8),(-8.6,-8)),((8.6,-8),(13,-8)),((-8.6,-8),(-8.6,3.0)),
                ((8.6,3.0),(8.6,-8)),((-8.6,3.0),(8.6,3.0))]:
        lattice(p,q)
    s.walls(-13,13,3.0,9.5,0.72,EAVE)                  # main (back/NE) bar
    s.walls(-13,-8.6,-8,3.0,0.72,EAVE)                 # NW wing
    s.walls(8.6,13,-8,3.0,0.72,EAVE)                   # SE wing
    s.roof_gable(-13,13,3.0,9.5,EAVE,TOTAL,axis="u",over=0.9)
    s.roof_gable(-13,-8.6,-8,3.0,EAVE,5.5,axis="v",over=0.8)
    s.roof_gable(8.6,13,-8,3.0,EAVE,5.5,axis="v",over=0.8)
    # modest end gablets: small pediment roofs over wing-end bays (no louver:
    # none documented for the end gablets)
    s.roof_gable(-12.2,-9.4,-8.5,-6.7,4.32,5.12,axis="v",over=0.22)
    s.roof_gable(9.4,12.2,-8.5,-6.7,4.32,5.12,axis="v",over=0.22)
    s.walls(-2.4,2.4,0.6,3.0,0.72,3.55)                # central entry projection
    s.roof_gable(-2.4,2.4,0.6,3.0,3.95,5.65,axis="v",over=0.45)  # pediment clear above lanai shed
    # courtyard lanai sheds + paired posts
    s.B.roof_quad("roof",(s.T(-8.75,0.85),3.42),(s.T(8.75,0.85),3.42),(s.T(8.75,3.2),4.28),(s.T(-8.75,3.2),4.28))
    s.B.roof_quad("roof",(s.T(-6.45,1.0),3.42),(s.T(-6.45,-7.8),3.42),(s.T(-8.75,-7.8),4.28),(s.T(-8.75,1.0),4.28))
    s.B.roof_quad("roof",(s.T(6.45,1.0),3.42),(s.T(6.45,-7.8),3.42),(s.T(8.75,-7.8),4.28),(s.T(8.75,1.0),4.28))
    for u in (-7.6,-5.1,-2.9,2.9,5.1,7.6):
        s.column(u-0.14,1.12,0.72,3.42,0.09); s.column(u+0.14,1.12,0.72,3.42,0.09)
    for v in (-6.4,-3.6,-0.8):
        s.column(-6.72,v-0.14,0.72,3.42,0.09); s.column(-6.72,v+0.14,0.72,3.42,0.09)
        s.column(6.72,v-0.14,0.72,3.42,0.09); s.column(6.72,v+0.14,0.72,3.42,0.09)
    # nine five-panel doors off lanai, all with louver transoms
    for u in (-9.0,-4.5,4.5,9.0):
        s.win(((-8.6,3.0),(8.6,3.0)),(u+8.6)/17.2,0.95,0.78,2.95,"door")
        s.win(((-8.6,3.0),(8.6,3.0)),(u+8.6)/17.2,0.95,3.02,3.42)
    s.win(((-2.4,0.6),(2.4,0.6)),0.5,1.15,0.78,3.0,"door")
    s.win(((-2.4,0.6),(2.4,0.6)),0.5,1.15,3.06,3.46)
    for v in (-1.2,-5.2):
        s.win(((-8.6,-8),(-8.6,3.0)),(v+8)/11,0.95,0.78,2.95,"door")
        s.win(((-8.6,-8),(-8.6,3.0)),(v+8)/11,0.95,3.02,3.42)
        s.win(((8.6,3.0),(8.6,-8)),(3.0-v)/11,0.95,0.78,2.95,"door")
        s.win(((8.6,3.0),(8.6,-8)),(3.0-v)/11,0.95,3.02,3.42)
    # groups of six 6/6 sash opposite entries, every outer wall
    for u in (-9.0,-4.5,4.5,9.0):
        grp6(((13,9.5),(-13,9.5)),(13-u)/26)
    for v in (-1.2,-5.2):
        grp6(((-13,3.0),(-13,-8)),(3.0-v)/11)
        grp6(((13,-8),(13,3.0)),(v+8)/11)
    grp6(((-13,-8),(-8.6,-8)),0.5,1.25,3.4)            # wing-end groups
    grp6(((8.6,-8),(13,-8)),0.5,1.25,3.4)
    s.box(-2.15,2.15,0.32,0.48,4.08,4.48,mat="accent") # sign board (lettering not modelled)
    s.win(((-2.4,0.6),(2.4,0.6)),0.5,0.85,4.62,5.22)   # rectangular gablet louver
    s.rail(((-8.6,1.12),(8.6,1.12)),0.72,1.62,n=24)
    s.rail(((-6.72,-7.7),(-6.72,0.9)),0.72,1.62,n=12)
    s.rail(((6.72,0.9),(6.72,-7.7)),0.72,1.62,n=12)
    s.steps(((-2.4,0.6),(2.4,0.6)),0.5,w=2.2,top=0.72,n=3)
    s.steps(((-13,-8),(13,-8)),( -10.8+13)/26,w=1.6,top=0.72,n=3)
    s.steps(((-13,-8),(13,-8)),(10.8+13)/26,w=1.6,top=0.72,n=3)
    s.brackets(((-13,1.0),(13,1.0)),4.2,n=18)          # rafter ends, courtyard eave
    s.brackets(((-13,10.25),(13,10.25)),4.2,n=18)      # outer back eave
    s.brackets(((-13.65,3.0),(-13.65,-8)),4.2,n=10)    # outer wing eaves
    s.brackets(((13.65,-8),(13.65,3.0)),4.2,n=10)
    s.band(-13,13,3.0,9.5,4.02,4.3,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/ridge 5.9m from 1981 photos (person at central steps, Photo 2) + single-story raised-post form; no Overture height. U scaled to fragmented footprint, see README.",photo_credit="NRHP nomination Photos PDF (1981 SHPO)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
