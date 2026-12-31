#!/usr/bin/env python3
"""Armandine (03000418), 1301 N. Canal St., Carlsbad.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (entry gateposts; house photos in PDF). Armandine 1906 one-story eight-room Bungalow/Craftsman adobe faced uncoursed limestone, rectangular nearly symmetrical, hipped asphalt roof three river-rock chimneys E-W axis, shed dormers north/south, deep porches north+south, south principal facade projecting foyer, four windows diamond casements + 3/4 double-hung, sandstone headers/sills, porte cochere limestone columns low gabled roof centre porch, east/west limestone three windows each.
MATCH: Assumptive nearest <=25m: 384m2 residential/house footprint 8.2m NE of point at 1301 N. Canal, south front to Pecos as documented; score 31.8, road/river evidence. Trace merged porches/porte cochere. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 180deg, v outward to front (+v = front);
model envelope 23.0x17.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000418"; NAME='Armandine'; GERS="813437c8-eabb-47f2-8858-43bb88f39f6e"
ANG=180; EAVE=4.0; TOTAL=8.0; W=23.0; D=17.0
OU=0.0; OV=0.0
WALL=[0.7, 0.62, 0.52, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-104.23229352857143,32.440848685714286)
FOOTPRINTS=[
 {'gersId': '813437c8-eabb-47f2-8858-43bb88f39f6e', 'version': 2, 'outline': [[-104.2322149, 32.4408889], [-104.2322149, 32.4409276], [-104.2323599, 32.4409276], [-104.2323599, 32.4408889], [-104.2323741, 32.4408889], [-104.2323741, 32.4408392], [-104.2323446, 32.4408392], [-104.2323446, 32.4408153], [-104.2324177, 32.4408153], [-104.2324177, 32.4407463], [-104.2321461, 32.4407463], [-104.2321461, 32.4408346], [-104.2321974, 32.4408346], [-104.2321974, 32.4408889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000003649e29bdc0e5ac0af55270c6f3840403649e29bdc0e5ac0aff3ca5070384040b8d90efcde0e5ac0aff3ca5070384040b8d90efcde0e5ac0af55270c6f384040fffb9d37df0e5ac0af55270c6f384040fffb9d37df0e5ac0bc653d6b6d384040be99e2bbde0e5ac0bc653d6b6d384040be99e2bbde0e5ac0c889c0a26c384040bd207deedf0e5ac0c889c0a26c384040bd207deedf0e5ac0a02af05f6a38404036d9507bdb0e5ac0a02af05f6a38404036d9507bdb0e5ac0fef8a6446d384040d7cd7b52dc0e5ac0fef8a6446d384040d7cd7b52dc0e5ac0af55270c6f3840403649e29bdc0e5ac0af55270c6f384040",-104.23229352857143,32.440848685714286)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.5,U1-1.5,V0+2.2,V1-2.6,0,EAVE)
    s.roof_hip(U0+1.5,U1-1.5,V0+2.2,V1-2.6,EAVE,TOTAL,6.4,over=0.65)  # steepened hip, narrower ridge
    s.box(U0,U1,V1-2.6,V1,0,0.4,mat='trim')  # deep south porch floor, open (was solid)
    s.box(U0,U1,V0,V0+2.2,0,0.4,mat='trim')  # deep north porch floor
    s.box(OU-2.8,OU+2.8,V1,V1+3.6,0,0.3,mat='trim')  # porte-cochere drive slab, open
    s.roof_gable(OU-2.8,OU+2.8,V1-0.1,V1+3.6,3.55,4.85,axis='v',over=0.35)  # low gabled porte-cochere roof
    s.box(U0-0.15,U1+0.15,V1-2.75,V1+0.15,3.12,3.38,mat='roof')  # south porch roof, demoted below core eave
    s.box(U0-0.15,U1+0.15,V0-0.15,V0+2.35,3.12,3.38,mat='roof')  # north porch roof, demoted
    s.box(OU-1.7,OU+1.7,V1-2.6,V1-1.85,0,3.65,mat='wall')  # projecting foyer, principal facade
    s.box(OU-1.85,OU+1.85,V1-2.75,V1-1.7,3.65,3.9,mat='trim')  # foyer cap
    CF=((U0+1.5,V1-2.6),(U1-1.5,V1-2.6))
    s.win(((OU-1.7,V1-1.85),(OU+1.7,V1-1.85)),0.5,1.4,0.2,2.95,'door')
    for t in (0.12,0.30,0.70,0.88): s.win(CF,t,1.45,0.85,2.95)  # wide diamond-casement bays
    s.box(U0+1.5,U1-1.5,V1-2.68,V1-2.52,2.95,3.18,mat='trim')  # sandstone header course, long wall
    s.box(U0+1.5,U1-1.5,V1-2.68,V1-2.52,0.62,0.85,mat='trim')  # sandstone sill course
    Lf=((U0+1.5,V0+2.2),(U0+1.5,V1-2.6)); Rt=((U1-1.5,V1-2.6),(U1-1.5,V0+2.2))
    for t in (0.28,0.58,0.72):
        s.win(Lf,t,1.35,0.85,2.95); s.win(Rt,t,1.35,0.85,2.95)  # east/west triple windows, full width
    for t in (0.18,0.38,0.62,0.82): s.win(((U1-1.5,V0+2.2),(U0+1.5,V0+2.2)),t,1.35,0.85,2.95)
    s.box(U0+1.5,U1-1.5,V0+2.12,V0+2.28,2.95,3.18,mat='trim')  # rear header course
    for i in range(6): s.column(U0+0.9+i*(W-1.8)/5,V1-0.4,0,3.3,0.16)
    for cu,cv in ((OU-2.35,V1+3.15),(OU+2.35,V1+3.15),(OU-2.35,V1+0.45),(OU+2.35,V1+0.45)):
        s.box(cu-0.27,cu+0.27,cv-0.27,cv+0.27,0.3,3.55,mat='wall')  # limestone porte-cochere columns
    for i in range(6): s.column(U0+0.9+i*(W-1.8)/5,V0+0.4,0.4,3.3,0.16)  # north porch columns
    for sgn,vc in ((1,V1-3.3),(-1,V0+3.3)):  # shed dormers north/south
        s.box(OU-2.6,OU+2.6,vc-0.9,vc+0.9,4.85,6.2,mat='wall')  # enlarged shed dormers
        s.roof_shed_v(OU-2.6,OU+2.6,vc-0.9,vc+0.9,6.2+0.35*sgn,6.2-0.35*sgn)
        s.win(((OU-2.6,vc+0.9*sgn),(OU+2.6,vc+0.9*sgn)) if sgn>0 else ((OU+2.6,vc-0.9),(OU-2.6,vc-0.9)),0.5,3.4,5.05,6.05)
    for cu in (OU-6.5,OU,OU+6.5): s.chimney(cu,OV,6.9,8.6,0.85,mat='wall')  # three river-rock chimneys
    s.steps(F,0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + hipped roof/dormers from Section 7.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
