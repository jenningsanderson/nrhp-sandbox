#!/usr/bin/env python3
"""Draper-Adkins House (204 Federal St., Milton).
Evidence: NPS Text Section 7 (p.2) + Photos exterior p.3. 'five-bay, single-pile, two-and-a-half story structure with an east frontage... timber construction with weatherboard sheathing and rests on brick foundations. The symmetrical facade is broken by a two-story portico... roof covered with shingles and pierced by two segmental-arch dormers... To the rear of the main house block is a lower wing containing dining room and kitchen... set onto the street edge of the lot.' Photo: light weatherboard, dark shutters, 5-bay front, centre 2-storey portico with balcony rail/scroll brackets, 2 front dormers, end chimneys, lower rear/side wing and screened side porch.
MATCH REASSIGNED: top 99f0c6e0 (90.0, point-in, 50.0 m2, class garage) rejected - NRHP point falls in rear garage. Chosen house a7b05576 (35.4, 4.6 m, 182.3 m2, class house, irregular main+rear-wing plan). Northern 8bd88ab1 (33.4, 233.3 m2 plain 20.9x11.2 rectangle) rejected as too large/deep for single-pile house with rear wing.
Frame u at 158.2 deg (WNW), +v SSW (rear), -v ENE (east front, stage-5 correction). Main single-pile block u -11.2..-1.4, v -5.2..0.8, portico to v=-6.7; rear wing +v behind main; lower WNW lobe retained. Anchor footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000558"; NAME="Draper-Adkins House"; GERS="a7b05576-f9f5-419e-b797-4d29f7527a2b"
ANG=158.2; EAVE=6.2; TOTAL=9.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.18, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.31090924, 38.77668893)
FOOTPRINTS=[
 {'gersId': 'a7b05576-f9f5-419e-b797-4d29f7527a2b', 'version': 2, 'outline': [[-75.3107644, 38.7766966], [-75.3108226, 38.7767149], [-75.3108332, 38.7766945], [-75.3109781, 38.7767401], [-75.3109851, 38.7767266], [-75.3110195, 38.7767374], [-75.3110422, 38.7766935], [-75.3109115, 38.7766523], [-75.3109212, 38.7766335], [-75.3108146, 38.7765999], [-75.3107644, 38.7766966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b5b05d90e3d352c00bf54fcb6a634340e4767984e4d352c070e8d2646b634340b520efb0e4d352c0d53db2b96a6343406c51b010e7d352c0f27e37386c634340c5820c2ee7d352c07677f8c66b634340c53a55bee7d352c0404a91216c634340422b8b1de8d352c005c24eb16a634340d21c59f9e5d352c07d6eb2576963434084680822e6d352c030bdfdb968634340a387eb62e4d352c0d74922a067634340b5b05d90e3d352c00bf54fcb6a634340",-75.31090924,38.77668893)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 orientation rework: five-bay facade/portico/dormers face ENE (-v, east
    # frontage per nomination, SE photo view); main block single-pile depth 6.0 m;
    # rear dining/kitchen wing behind main (+v, SSW), not along the facade axis.
    s.box(-11.4,-1.2,-5.4,1.0,0,0.45,mat='roof'); s.box(-8.6,-2.6,0.6,6.1,0,0.45,mat='roof')
    s.box(-1.4,11.0,-2.8,3.8,0,0.45,mat='roof')  # brick foundations (dark roof palette slot)
    s.walls(-11.2,-1.4,-5.2,0.8,0.45,6.2)  # main five-bay single-pile block
    s.roof_gable(-11.2,-1.4,-5.2,0.8,6.2,9.0,axis='u',over=0.35)
    s.walls(-8.4,-2.8,0.8,5.9,0.45,4.9)  # lower rear dining/kitchen wing, bed chambers above
    s.roof_gable(-8.4,-2.8,0.8,5.9,4.9,6.7,axis='v',over=0.3)
    s.walls(-11.2,-8.6,0.8,5.6,0.45,2.9); s.roof_shed_v(-11.2,-8.6,0.8,5.6,3.25,2.75,over=0.2)  # screened side porch (photo, ESE/rear)
    s.walls(-1.4,8.5,-2.6,3.6,0.45,3.6)  # lower WNW lobe in footprint (merged side extension, lowered)
    s.roof_gable(-1.4,8.5,-2.6,3.6,3.6,5.2,axis='u',over=0.3)
    s.walls(8.5,10.8,-1.2,3.6,0.45,3.4); s.roof_gable(8.5,10.8,-1.2,3.6,3.4,4.8,axis='u',over=0.25)
    def W(p,q,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    W((-11.2,-5.2),(-1.4,-5.2),[0.1,0.3,0.5,0.7,0.9],0.95,3.85,5.55)  # five bays upper, ENE front
    W((-11.2,-5.2),(-1.4,-5.2),[0.1,0.3,0.7,0.9],0.95,1.1,2.9)
    W((-11.2,-5.2),(-1.4,-5.2),[0.5],1.15,0.45,2.9,'door')
    W((-11.2,-5.2),(-11.2,0.8),[0.3,0.7],0.85,1.1,2.9); W((-11.2,-5.2),(-11.2,0.8),[0.3,0.7],0.85,3.85,5.55)
    W((-11.2,-5.2),(-11.2,0.8),[0.5],0.65,6.7,7.6)  # ESE gable attic window (photo)
    W((-8.4,5.9),(-2.8,5.9),[0.25,0.55,0.85],0.9,1.2,2.9); W((-8.4,5.9),(-2.8,5.9),[0.35,0.7],0.85,3.4,4.6)
    W((-11.2,5.6),(-8.6,5.6),[0.5],1.8,0.9,2.6)  # screened porch panel
    W((-1.4,-2.6),(8.5,-2.6),[0.18,0.45,0.72],0.9,1.2,2.9)
    W((10.8,-1.2),(10.8,3.6),[0.5],0.9,1.2,2.7)
    # two-storey centre portico on ENE front
    s.box(-8.1,-4.5,-6.7,-5.2,0.3,0.55,mat='trim'); s.box(-8.1,-4.5,-6.7,-5.2,3.35,3.6,mat='trim')
    s.roof_shed_v(-8.1,-4.5,-6.8,-5.2,5.95,6.45,over=0.15)
    for u in (-7.85,-4.75):
        s.column(u,-6.45,0.55,3.35,r=0.11); s.column(u,-6.45,3.6,5.95,r=0.10)
    s.rail(((-7.85,-6.5),(-4.75,-6.5)),3.6,4.45,n=11)
    s.rail(((-7.85,-6.5),(-7.0,-6.5)),0.55,1.4,n=3); s.rail(((-5.6,-6.5),(-4.75,-6.5)),0.55,1.4,n=3)
    s.steps(((-8.1,-6.7),(-4.5,-6.7)),0.5,w=1.7,top=0.55,n=3)
    for u in (-9.0,-3.6):  # segmental-arch dormers on front slope
        s.dormer(u,-4.6,'S',6.4,w=1.15,h=1.35,depth=1.6)
        W((u-0.55,-4.64),(u+0.55,-4.64),[0.5],0.72,6.6,7.8,'arch')
    s.chimney(-10.7,-2.2,8.0,9.7,0.8,mat='wall'); s.chimney(-1.9,-2.2,8.0,9.7,0.8,mat='wall')
    s.chimney(-5.6,5.2,5.8,7.1,0.7,mat='wall')
    for u in (-10.22,-8.26,-4.34,-2.38):  # dark shutters, front windows
        for du in (-0.78,0.78):
            s.box(u+du-0.24,u+du+0.24,-5.34,-5.22,1.1,2.9,mat='accent'); s.box(u+du-0.24,u+du+0.24,-5.34,-5.22,3.85,5.55,mat='accent')
    s.band(-11.2,-1.4,-5.2,0.8,5.95,6.2,mat='trim',off=0.07)
    s.brackets(((-8.1,-6.6),(-4.5,-6.6)),5.95,n=6)  # scroll-cut portico detail, simplified
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 9.0 m from 2.5-storey photo proportion; Overture height 4.02 m noted, below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
