#!/usr/bin/env python3
"""Norway Lutheran Church and Cemetery (94001216), 10 mi. S of Denbigh, S of the Souris R., Denbigh.
Evidence: One-story sand-brick church 1907, 36x40ft, southern 10x12ft central bell tower entrance rising 65ft; steeply pitched gable roof, dormers, tall tower with elongated metal spire, lancet openings, asphalt shingles, pent eaves, central gable dormers east/west with vergeboard and oval brick below, brick chimney west slope, five tall windows each side, two flanking tower south. Section 7 + Photos read/viewed 2026-12-30. Cemetery excluded.
Match: held reassignment: Overture name 'Norway Lutheran Church' name-sim 0.77, 176.7m2, 16.2x12.2m vs 40x36ft+tower; NRHP point 103.7m away across cemetery/road. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='94001216'; NAME='Norway Lutheran Church and Cemetery'; GERS='712f7488-833f-47cd-876a-848be6aaea7d'
ANG=90; EAVE=5.2; TOTAL=19.8
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='brick'
ANCHOR=(-100.6145733111, 48.1820531444)
FOOTPRINTS=[
 {"gersId": '712f7488-833f-47cd-876a-848be6aaea7d', "version": 2, "outline": [[-100.6146491, 48.1820329], [-100.6145931, 48.1820326], [-100.6145934, 48.1820056], [-100.6145295, 48.1820053], [-100.6145292, 48.1820323], [-100.614485, 48.1820321], [-100.6144837, 48.1821519], [-100.6146477, 48.1821527], [-100.6146491, 48.1820329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000003c12d69562759c0e525a4da4c17484039364c7e552759c026e71fd84c17484099558e7f552759c02cd8a1f54b174840583b8a73542759c06e991df34b174840f91b4872542759c068a89bd54c1748407cb8e4b8532759c03e29eed34c17484034db70b3532759c0bfb3e2c050174840f2834e63562759c066b098c75017484003c12d69562759c0e525a4da4c174840',-100.6145733111,48.1820531444)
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
    s.walls(U0+3.2,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+3.2,U1,V0,V1,EAVE,9.6,axis="u")
    s.walls(U0,U0+3.4,CV-1.7,CV+1.7,0,12.6)

def identity(s):
    s.win(((U0,CV-1.7),(U0,CV+1.7)),0.5,1.5,0.3,3.2,"gothic")
    for t in (0.16,0.34,0.52,0.7,0.88):
        s.win(((U0+3.2,V0),(U1,V0)),t,1.0,1.3,4.3,"gothic")
        s.win(((U0+3.2,V1),(U1,V1)),t,1.0,1.3,4.3,"gothic")
    for dv in (-4.2,4.2): s.win(((U0+3.2,V0),(U0+3.2,V1)),(CV+dv-V0)/DP,0.95,1.3,4.0,"gothic")
    s.win(((U0,CV-1.7),(U0,CV+1.7)),0.5,0.95,8.6,11.2,"gothic")

def finish(s):
    s.cone(U0+1.7,CV,2.35,12.6,19.8,seg=4)
    s.cyl(U0+1.7,CV,0.09,19.8,20.6,mat="trim",seg=6)
    s.dormer(CU+1,V0+1.6,"S",5.6,w=1.5,h=1.6,depth=1.8)
    s.dormer(CU+1,V1-1.6,"N",5.6,w=1.5,h=1.6,depth=1.8)
    s.chimney(U1-2.2,CV-2.2,7.6,9.9,0.75)
    s.steps(((U0,CV-1.7),(U0,CV+1.7)),0.5,w=2.2,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m; nave ridge 9.6m; tower spire total 19.8m (65ft nomination).',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
