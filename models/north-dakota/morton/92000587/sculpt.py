#!/usr/bin/env python3
"""Dunlap, Stuart, House (92000587), 201 7th Ave., Mandan.
Evidence: 26x44ft house on granite fieldstone foundation, 2.5-story hipped-roof cube, late Queen Anne, front gable with decorative shingle cladding, balustraded porch of Doric columns on square paneled bases, lattice porch skirt, balcony above front entry capped by projecting gable with semicircular Colonial window and rounded shingle butts, deep south bay/oriel with 1/1 sash each side both stories. Section 7 read 2026-12-30; Photos first pages interior, exterior form from text.
Match: score 39.6 >=34, 0.4m from NRHP point, 178.3m2, Overture height 6.33m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='92000587'; NAME='Dunlap, Stuart, House'; GERS='43ec4dde-79db-45f5-a3cf-314f0f688e64'
ANG=12; EAVE=7.0; TOTAL=10.2
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.42, 0.2, 0.15, 1]; TEXTURE='clapboard'
ANCHOR=(-100.90082742, 46.8262174667)
FOOTPRINTS=[
 {"gersId": '43ec4dde-79db-45f5-a3cf-314f0f688e64', "version": 2, "outline": [[-100.9007418, 46.8262264], [-100.9007689, 46.8263101], [-100.9009816, 46.8262778], [-100.900954, 46.8261928], [-100.9008962, 46.8262016], [-100.9008946, 46.8261966], [-100.9008764, 46.8261904], [-100.9008389, 46.8261946], [-100.9008288, 46.8262063], [-100.9008175, 46.8262073], [-100.9008161, 46.8261996], [-100.900761, 46.8262042], [-100.9007499, 46.8262098], [-100.9007438, 46.8262181], [-100.9007418, 46.8262264]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000f948efc0a53959c0c18b63c9c169474040b09932a63959c060ed8387c46947400e93baaea93959c096349078c3694740d34cf73aa93959c0681888afc0694740ce058948a83959c091f359f9c06947402709d341a83959c0808868cfc06947403fef7cf5a73959c07422669bc0694740bc9d3358a73959c0df90a1bec0694740e0d2d62da73959c0e51fc720c1694740878a71fea63959c0b59b2a29c1694740754d92f8a63959c0f1fb92e8c0694740c9207711a63959c0af68290fc16947400498e8e2a53959c03e51233ec1694740c9c452c9a53959c07f6ec383c1694740f948efc0a53959c0c18b63c9c1694740',-100.90082742,46.8262174667)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.prism(UV,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.8)

def identity(s):
    s.win(SEG_S,0.42,1.5,0.6,3.0,"door")
    for h0,h1 in ((1.2,3.1),(4.3,6.2)):
        for t in (0.14,0.68,0.88): s.win(SEG_S,t,1.1,h0,h1)
        for t in (0.25,0.55,0.82): s.win(SEG_E,t,1.05,h0,h1); s.win(SEG_W,t,1.05,h0,h1)
    s.win(SEG_S,0.42,1.3,4.3,6.1,"door")

def finish(s):
    s.box(CU-4.6,CU+0.6,V0-2.1,V0+0.1,3.35,3.65,mat="roof")  # front porch
    s.box(CU-4.6,CU+0.6,V0-2.1,V0+0.1,0.3,0.6,mat="trim")
    for du in (-4.2,-2.0,0.2): s.column(CU+du,V0-1.85,0.6,3.35,r=0.17)
    s.rail(((CU-4.4,V0-1.85),(CU-2.9,V0-1.85)),0.6,1.5,n=6)
    s.rail(((CU-1.1,V0-1.85),(CU+0.4,V0-1.85)),0.6,1.5,n=6)
    s.walls(CU+2.6,CU+6.2,V0-0.85,V0+0.2,0,6.6)  # south bay/oriel
    s.roof_hip(CU+2.6,CU+6.2,V0-0.85,V0+0.2,6.6,7.9,1.2)
    for h0,h1 in ((1.2,3.1),(4.3,6.2)): s.win(((CU+2.6,V0-0.85),(CU+6.2,V0-0.85)),0.5,1.4,h0,h1)
    s.dormer(CU-2,V0+1.8,"S",7.2,w=1.7,h=1.5,depth=1.9)
    s.chimney(CU+3.5,CV+2,8.6,10.6,0.8,mat="accent")
    s.band(U0,U1,V0,V1,0,0.6,mat="accent",off=0.06)
    s.steps(SEG_S,0.42,w=2.2,top=0.6,n=3)
    # stage-5 fix: decorative-shingle gable, balcony + semicircular window, lattice skirt, deep oriel
    for i in range(5): s.box(CU-3.05,CU-0.95,V0+1.28,V0+1.52,7.35+i*0.3,7.52+i*0.3,mat="accent")  # shingle courses, front gable/dormer
    s.win(SEG_S,0.42,1.25,6.25,6.95,"disc")  # semicircular Colonial window over balcony door
    s.rail(((CU-4.45,V0-1.85),(CU+0.45,V0-1.85)),3.65,4.55,n=12)  # balcony balustrade over porch
    for i in range(13): s.box(CU-4.5+i*0.42-0.05,CU-4.5+i*0.42+0.05,V0-2.02,V0-1.82,0.05,0.55,mat="trim")  # lattice skirt slats
    for du in (-4.2,-2.0,0.2): s.box(CU+du-0.42,CU+du+0.42,V0-2.25,V0-1.45,0.05,0.65,mat="trim")  # paneled column bases
    for h0,h1 in ((1.2,3.1),(4.3,6.2)):
        s.win(((CU+2.6,V0-0.85),(CU+2.6,V0+0.2)),0.5,0.72,h0,h1)  # oriel side sash
        s.win(((CU+6.2,V0+0.2),(CU+6.2,V0-0.85)),0.5,0.72,h0,h1)
        u=CU+4.4
        for du in (-0.35,0.35): s.box(u+du-0.035,u+du+0.035,V0-1.0,V0-0.82,h0,h1,mat="trim")  # oriel 1/1 muntins
    for du in (2.9,4.4,5.9): s.box(CU+du-0.28,CU+du+0.28,V0-0.95,V0-0.35,-0.0,0.55,mat="accent")  # oriel brackets

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m 2.5 stories; hipped ridge/front gable total 10.2m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
