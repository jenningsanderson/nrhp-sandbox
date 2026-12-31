#!/usr/bin/env python3
"""Richmond Community Church (83001136), Fitzwilliam Rd., Richmond.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Section 7 + Photo 1 viewed: 1838 brick Greek Revival church, north gable facade as hexastyle Doric portico (three pairs brick pilasters, architrave/cornice), two doorways with sidelights/granite steps, 6/6 gallery windows above, closed pediment white tympanum with three windows (9/9,12/12,9/9), slate gable roof, two-stage tower at front of ridge (boarded lower stage, open belfry with clustered Doric pilasters/triglyph frieze), granite plinth.
MATCH: Chosen fcaa0144 v2 score20.6 dist19.4 area299.1: exact 14.6x20.9m rectangle, long axis N-S with north gable facade as documented. REJECTED 0b6124f2 irregular 252.7m2 NW (house-form, 26m) and 4f2170fc 307.5m2 west complex. Assumptive <=25m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001136'; NAME='Richmond Community Church'; GERS='fcaa0144-7228-4783-8ed4-8b215afea713'
ANG=-2.0; EAVE=6.8; TOTAL=15.0
WALL=[0.53, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.35, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-72.270727625, 42.754340150000004)
FOOTPRINTS=[
 {'gersId': 'fcaa0144-7228-4783-8ed4-8b215afea713', 'version': 2, 'outline': [[-72.2708131, 42.7544363], [-72.2708203, 42.7542477], [-72.2706421, 42.754244], [-72.270635, 42.7544326], [-72.2708131, 42.7544363]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000004f57700551152c027b5615e91604540f2e5aa1e551152c0a74a4a308b604540ee1a3e33521152c0249a40118b604540ca897615521152c0a404583f9160454004f57700551152c027b5615e91604540',-72.270727625,42.754340150000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u east width, v north depth, front +v
    s.walls(-7.3,7.3,-10.4,10.4,0,6.8)
    s.roof_gable(-7.3,7.3,-10.4,10.4,6.8,10.6,axis="v",over=0.35)  # slate gable, ridge N-S
    s.walls(-2.0,2.0,6.2,10.3,6.8,12.2,mat='trim')  # tower lower stage, boarded white
    s.box(-2.25,2.25,6.0,10.45,12.2,12.55,mat='trim')  # belfry stereobate/entablature base
    for u,v in ((-1.7,6.7),(1.7,6.7),(-1.7,9.9),(1.7,9.9)): s.column(u,v,12.55,14.3,0.22)
    s.box(-1.45,1.45,6.95,9.65,12.55,14.3,mat='accent')  # open belfry dark core/bell chamber
    s.box(-2.3,2.3,6.0,10.5,14.3,14.7,mat='trim')  # Doric entablature/mutuled cornice
    s.pyramid(0,8.25,2.3,2.25,14.7,15.0)  # low cap
    # === STAGE2 ===
    for u in (-3.6,3.6):
        s.win(((-7.3,10.4),(7.3,10.4)),(u+7.3)/14.6,1.25,0.35,3.1,'door')
        s.win(((-7.3,10.4),(7.3,10.4)),(u+7.3)/14.6,1.0,3.9,5.9,'rect')  # gallery 6/6
    for u,w in ((-3.4,0.9),(0,1.1),(3.4,0.9)):  # pediment tympanum windows
        s.win(((-7.3,10.4),(7.3,10.4)),(u+7.3)/14.6,w,7.5,9.1,'rect')
    for v in (-6.5,0,6.5):  # tall side auditorium windows
        s.win(((7.3,-10.4),(7.3,10.4)),(v+10.4)/20.8,1.15,2.0,5.9,'rect')
        s.win(((-7.3,10.4),(-7.3,-10.4)),(v+10.4)/20.8,1.15,2.0,5.9,'rect')
    # === STAGE3 ===
    for u in (-6.4,-5.4,-1.1,1.1,5.4,6.4): s.box(u-0.32,u+0.32,10.32,10.58,0.6,6.15,mat='wall')  # brick antae pairs
    s.band(-7.3,7.3,-10.4,10.4,6.15,6.8,mat='trim',off=0.12)  # architrave/cornice
    s.band(-7.3,7.3,-10.4,10.4,0,0.6,mat='trim',off=0.08)  # granite plinth
    for u in (-3.6,3.6): s.steps(((-7.3,10.4),(7.3,10.4)),(u+7.3)/14.6,w=1.9,top=0.35,n=2)
    s.chimney(-5.5,-8.5,7.5,9.3,w=0.7,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 15.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
