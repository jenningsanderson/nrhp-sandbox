#!/usr/bin/env python3
"""Stockgrowers Bank (Dixon Town Hall), Third St, Dixon (86001393).
Evidence: NPS Section 7 + Photos in shared Wyoming cache 2026-12-30
(south side looking north, rear/south looking NE, east display front).
Single-story 1916 ornamented rock-faced concrete-block bank, canted
entrance facade, four fixed display windows with transoms dominating
the front, sidelight-transomed canted door, fabricated tin cornice
with egg-and-dart/floral ornament, asphalt flat roof, concrete
foundation/basement, safe room inside (not modelled).
Match REASSIGNED: top candidate 8f04906e (unnamed rectangle, 14.8 m)
rejected; candidate 4c78f92b v1 named 'Dixon Town Hall' -- the
nomination's common name -- 15.9 m, 123.6 m2, and its outline carries
the canted SE corner the text/photos describe. footprintProblem: none.
Frame u east / v north; origin footprint ring vertex-mean, never NRHP
point. No args; rounds/stage-1..3 + candidate (=stage 3). No generic
generator, no photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[{'gersId': '4c78f92b-aedd-4235-b1f8-144f136bc41f', 'version': 1, 'outline': [[-107.5357049, 41.0346257], [-107.535887, 41.0346239], [-107.5358917, 41.0345499], [-107.5357399, 41.0345499], [-107.5357072, 41.0345781], [-107.5357049, 41.0346257]]}]
REF="86001393"
GERS="4c78f92b-aedd-4235-b1f8-144f136bc41f"
ANCHOR=(-107.5357861, 41.0345855)
WKB="01030000000100000006000000a57334fd48e25ac0f18c6c9d6e84444080d6fcf84be25ac07a14538e6e844440a96cb30c4ce25ac0404a91216c844440636a019049e25ac0404a91216c844440d50eda0649e25ac03354200e6d844440a57334fd48e25ac0f18c6c9d6e844440"
NAME="Stockgrowers Bank"; ANG=0; EAVE=4.6; TOTAL=5.2
WALL=[0.72,0.68,0.60,1]; ROOF=[0.30,0.29,0.28,1]; ACCENT=[0.16,0.20,0.24,1]; TEXTURE="stone"

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

PLAN=[(-8.7,-3.95),(3.9,-3.95),(6.65,-0.8),(6.85,4.45),(-8.6,4.35)]
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-1,0)
    # 1 massing: canted-corner block, flat roof, tin cornice parapet
    s.prism(PLAN,0,EAVE,mat="wall",cap="roof")
    for i in range(len(PLAN)):
        s.seg(PLAN[i],PLAN[(i+1)%len(PLAN)],EAVE,TOTAL,mat="trim",off=0.16)
    if stage<2: return s
    # 2 openings: south side door + sash + display; east two displays;
    # canted sidelight door; plain north/west openings
    s.win(((-7.9,-3.95),(-6.7,-3.95)),0.5,1.1,0.55,3.1,"door")
    s.steps(((-7.9,-3.95),(-6.7,-3.95)),0.5,w=1.8,top=0.55,n=3)
    for u in (-4.7,-2.9):
        s.win(((u-0.55,-3.95),(u+0.55,-3.95)),0.5,1.05,1.5,3.5,"rect")
    s.win(((-0.2,-3.95),(2.4,-3.95)),0.5,2.5,1.05,3.95,"rect")
    for v in (0.75,3.15):
        s.win(((6.78,v-1.0),(6.78,v+1.0)),0.5,1.9,1.05,3.95,"rect")
    s.win(((4.55,-3.35),(6.0,-1.55)),0.5,1.15,0.55,3.15,"door")
    s.win(((5.95,-1.5),(6.55,-0.85)),0.5,0.45,0.55,3.15,"rect")
    s.steps(((4.55,-3.35),(6.0,-1.55)),0.5,w=1.9,top=0.55,n=3)
    for u in (-5.5,-1.5,2.5):
        s.win(((u-0.5,4.4),(u+0.5,4.4)),0.5,0.95,1.7,3.4,"rect")
    s.win(((-8.75,-0.6),(-8.75,0.6)),0.5,1.1,1.6,3.4,"rect")
    if stage<3: return s
    # 3 materials: transom bars over displays, watertable, cornice dentils
    for seg in [((-0.2,-3.95),(2.4,-3.95)),((6.78,-0.25),(6.78,1.75)),((6.78,2.15),(6.78,4.15))]:
        s.win(seg,0.5,1.9,3.55,3.95,"rect")
    for i in range(len(PLAN)):
        s.seg(PLAN[i],PLAN[(i+1)%len(PLAN)],0,0.75,mat="trim",off=0.09)
        s.brackets((PLAN[i],PLAN[(i+1)%len(PLAN)]),EAVE+0.05,n=7)
    s.chimney(-6.5,2.5,4.6,5.9,w=0.55,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Single story; eave 4.6 m, tin cornice parapet 5.2 m estimated from photos (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
