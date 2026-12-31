#!/usr/bin/env python3
"""Vernon, Edgar, House (78002562), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); stage-5 fix round; quality pending re-judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd64cb54a-71e8-4293-a01c-4e2cac20993c', 'version': 4, 'outline': [[-100.0515876, 43.9080114], [-100.051128, 43.9080048], [-100.0511233, 43.9081736], [-100.051583, 43.9081802], [-100.0515876, 43.9080114]]},
]
import math, sys
from pathlib import Path
REF="78002562"; NAME="Vernon, Edgar, House"
GERS="d64cb54a-71e8-4293-a01c-4e2cac20993c"
ANG=0; EAVE=4.4; TOTAL=8.2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="clapboard"
ANCHOR=(-100.05135547500001, 43.908092499999995)
WKB="0103000000010000000500000044b813364d0359c095b2b1b739f445403cfa5fae450359c0364e548039f445401264a99a450359c0988b53083ff44540e481c8224d0359c0f7efb03f3ff4454044b813364d0359c095b2b1b739f44540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Oversize 37x19 m outline; 1.5-story Victorian house modelled in eastern portion
# (east facade: irregular gable/hip roof, rectangular oriel, polygonal entry).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(10,0)
    # Stage-5: compact house in the eastern portion of the oversize outline
    # (main block 9x10 m + smaller west wing; no invented elongated wing).
    # East facade irregular gable/hip roof, polygonal entry, rectangular oriel.
    s.walls(6,15,-5,5,0,EAVE,mat="wall")  # main block
    s.roof_hip(6,15,-5,5,EAVE,7.9,inset=3.2,over=0.5)
    s.roof_gable(9.5,15.4,0.6,5.2,EAVE,8.2,axis="u",over=0.35)  # east cross-gable, north half
    # Polygonal entry projecting east, door in its flat east face.
    s.prism([(15,-3.8),(17.0,-3.2),(17.7,-2.2),(17.7,-0.8),(17.0,0.2),(15,0.8)],0,3.1,mat="wall")
    s.cone(16.15,-1.5,2.45,3.05,5.9,mat="roof",seg=6)  # steep multisided entry roof
    s.prism([(14.9,-3.95),(17.05,-3.35),(17.85,-2.25),(17.85,-0.75),(17.05,0.35),(14.9,0.95)],2.95,3.18,mat="trim",cap="trim")  # entry eave cornice, polygon-clipped
    s.walls(2.5,6.2,-3.6,3.6,0,3.7,mat="wall")  # west wing, plainer sides
    s.roof_gable(2.1,6.5,-3.85,3.85,3.7,6.4,axis="u",over=0.4)
    # Openings: door in polygonal entry, angled entry windows.
    s.win(((17.7,-2.2),(17.7,-0.8)),0.5,1.05,0.15,2.5,"door")
    s.win(((17.0,-3.2),(17.7,-2.2)),0.5,0.85,1.1,2.7,"rect")
    s.win(((17.7,-0.8),(17.0,0.2)),0.5,0.85,1.1,2.7,"rect")
    # Rectangular oriel on the east face, north of the entry.
    s.box(15,15.85,1.7,4.3,1.45,3.85,"wall")
    s.win(((15.85,1.7),(15.85,4.3)),0.5,1.9,1.75,3.55,"rect")
    s.win(((15,1.7),(15.85,1.7)),0.5,0.6,1.85,3.45,"rect")
    s.win(((15.85,4.3),(15,4.3)),0.5,0.6,1.85,3.45,"rect")
    s.roof_hip(14.9,16.05,1.5,4.5,3.85,4.45,inset=0.75,over=0.18)  # oriel hip cap
    s.win(((15,5),(15,4.3)),0.5,0.55,1.2,3.2,"rect")
    # Plain sides: flat-top double-hung, varied sizes (photo), slip sills.
    for side in (5,-5):
        seg=((6,side),(15,side)) if side>0 else ((15,side),(6,side))
        for tt,w,z1 in ((0.2,1.15,3.45),(0.48,0.95,3.25),(0.76,1.25,3.55)):
            s.win(seg,tt,w,1.2,z1,"rect")
        s.win(seg,0.25,0.95,4.85,6.05,"rect")  # upper half-story light, clear of dormer
    W=((2.5,3.6),(2.5,-3.6))
    for tt in (0.28,0.72): s.win(W,tt,1.0,1.2,3.15,"rect")
    s.win(W,0.5,1.9,4.25,4.95,"arch")  # eyebrow window, legible in west gable
    s.dormer(11,5,"N",4.6,w=1.7,h=1.8,depth=1.7)   # varied dormers (photo)
    s.dormer(8,-5,"S",4.6,w=1.1,h=1.3,depth=1.4)
    s.chimney(9.5,1.2,6.0,8.9,w=0.75,mat="wall")  # brick chimney (photo)
    # Foundation/siding bands clipped to main block and west wing only;
    # nothing spans the polygonal entry (no stray sticks).
    s.band(6,15,-5,5,0,0.5,mat="trim",off=0.05)
    s.band(2.5,6.2,-3.6,3.6,0,0.5,mat="trim",off=0.05)
    for z in (1.5,2.7,3.9): s.band(6,15,-5,5,z,z+0.09,mat="trim",off=0.03)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"oversize",
                "heldReason":'stage-5 fix: compact main block + smaller west wing (elongated invented wing removed), polygonal entry rebuilt with door in east face + steep multisided roof, oriel on east face, eyebrow legible, entry band sticks removed; 692m2 oversize outline identity/anchor still unverified, quality pending re-judge'}))
