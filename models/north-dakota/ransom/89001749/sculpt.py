#!/usr/bin/env python3
"""US Post Office--Lisbon (89001749), 17 W. Fourth Ave., Lisbon.
Evidence: Starved Classicism brick post office set back 15ft from Fourth Ave, 20ft along Oak St, side yard east; face brick, limestone water table/sills/headers, 12/12 wood sash, polished granite front steps, wide Colonial wood frieze, bronze letters and cast-aluminum eagle over front door, copper-strip front roof section, flat rear roof, loading area. Section 7 + Photos read/viewed 2026-12-30.
Match: reassignment by name convergence: Overture 'United States Postal Office' 374.5m2 score 35.6 chosen; nearest True Value 575.9m2 and Gazette footprints rejected as later commercial blocks. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='89001749'; NAME='US Post Office--Lisbon'; GERS='10f2bd6b-3419-4558-9e4a-c513aed1dbca'
ANG=1; EAVE=4.6; TOTAL=5.8
WALL=[0.55, 0.26, 0.18, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-97.6826827, 46.4422829)
FOOTPRINTS=[
 {"gersId": '10f2bd6b-3419-4558-9e4a-c513aed1dbca', "version": 3, "outline": [[-97.682788, 46.4422161], [-97.6825219, 46.4422183], [-97.6825247, 46.4423831], [-97.6827909, 46.4423809], [-97.682788, 46.4422161]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007b8670ccb26b58c0e1a183899a38474071d35570ae6b58c0ab18f89b9a384740954d147cae6b58c0cc666902a038474069609ad8b26b58c002f0f4ef9f3847407b8670ccb26b58c0e1a183899a384740',-97.6826827,46.4422829)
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
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0+3.4,V1,EAVE,EAVE+0.35,mat="roof")  # flat rear roof
    s.roof_hip(U0,U1,V0,V0+3.9,EAVE,TOTAL,2.4)  # copper-strip front roof only

def identity(s):
    s.win(SEG_S,0.5,1.9,0.55,3.25,"door")
    for t in (0.14,0.3,0.7,0.86): s.win(SEG_S,t,1.25,1.15,3.55)
    for t in (0.25,0.5,0.75): s.win(SEG_E,t,1.2,1.15,3.55); s.win(SEG_W,t,1.2,1.15,3.55)
    for t in (0.3,0.7): s.win(SEG_N,t,1.2,1.15,3.55)

def finish(s):
    s.band(U0,U1,V0,V1,0,0.65,mat="trim",off=0.07)
    s.band(U0,U1,V0,V1,3.85,4.6,mat="trim",off=0.09)
    s.box(CU-1.0,CU+1.0,V0-0.28,V0-0.02,3.55,4.25,mat="accent")  # eagle/frieze tablet
    s.box(U0-2.6,U0-0.2,CV-2.5,CV+2.5,3.15,3.4,mat="roof")  # loading canopy
    for dv in (-2.3,2.3): s.column(U0-2.45,CV+dv,0,3.15,r=0.11)
    s.steps(SEG_S,0.5,w=2.6,top=0.55,n=3)
    # stage-5 fix: eagle/bronze-letter tablet, Colonial frieze, granite steps, 12/12 sash muntins
    s.box(CU-3.4,CU+3.4,V0-0.34,V0-0.04,3.6,4.35,mat="trim")  # wide Colonial frieze
    s.box(CU-1.5,CU+1.5,V0-0.48,V0-0.2,3.68,4.28,mat="accent")  # bronze letters field
    s.win(SEG_S,0.5,0.85,4.35,5.05,"disc")  # eagle medallion over door
    for du in (-1.15,1.15): s.box(CU+du-0.55,CU+du+0.55,V0-0.42,V0-0.18,4.5,4.78,mat="accent")  # eagle wings
    for t in (0.14,0.3,0.7,0.86):
        u=U0+WD*t
        for du in (-0.32,0,0.32): s.box(u+du-0.035,u+du+0.035,V0-0.14,V0+0.02,1.15,3.55,mat="trim")
        for h in (1.95,2.75): s.box(u-0.62,u+0.62,V0-0.14,V0+0.02,h-0.035,h+0.035,mat="trim")
        s.box(u-0.75,u+0.75,V0-0.18,V0+0.04,0.92,1.15,mat="trim")  # limestone sill
    s.box(CU-1.9,CU+1.9,V0-1.15,V0-0.05,0,0.32,mat="accent")  # polished granite landing
    s.steps(SEG_S,0.5,w=3.4,top=0.55,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m single story; hipped front roof total 5.8m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
