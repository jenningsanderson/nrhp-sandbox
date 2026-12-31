#!/usr/bin/env python3
"""Jackson Lake Ranger Station, off Teton Park Rd, Moose (90000620).
Evidence read/seen: NPS nomination Section 7 + Photos JR-1..JR-4 fetched
cache-first sequentially 2026-12-31. Four contributing resources: house/
office (66, 1.5 storey), barn (76, 2.5 storey), garage (77, 1.5 storey),
board-and-batten outhouse; all gabled, novelty log siding painted brown,
cedar shingle roofs, concrete foundations, USFS standard plans. Photo JR-1
(front looking north in list; front 3/4): main gable front with upper
window, ground window, offset lower-gabled porch wing with posts, door and
antler mount in porch gable, side wing roof behind.
Match: exact-name candidate 7d21693b 'Jackson Lake Ranger Station'
100.6 m2, 2 floors, L outline 11.0x9.8 m = main block + porch wing,
30.9 m from NRHP point; the two 'Outbuilding' candidates are barn/garage
and the 3.8 m2 candidate the outhouse -- modelled building is the house
only, other contributing buildings flagged unmodelled.
footprintProblem: one-of-several. u=NE along main ridge (front gable at
+u), v=NW (porch wing on +v half); origin = ring vertex-mean.
Stages 1 massing, 2 openings/features, 3 materials; candidate = stage 3.
No generator, no photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[{'gersId': '7d21693b-7a33-4547-9635-1d517916d7ff', 'version': 1, 'outline': [[-110.5715469, 43.8718246], [-110.5715938, 43.8718563], [-110.5716879, 43.8717836], [-110.5715988, 43.8717236], [-110.5715196, 43.8717847], [-110.5715618, 43.8718131], [-110.5715469, 43.8718246]]}]
import sys
from pathlib import Path
REF="90000620"; NAME='Jackson Lake Ranger Station'
GERS="7d21693b-7a33-4547-9635-1d517916d7ff"
ANG=47; EAVE=3.3; TOTAL=6.7
WALL=[0.4, 0.29, 0.19, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]
TEXTURE="clapboard"
ANCHOR=(-110.5715848, 43.87179765)
WKB="0103000000010000000700000055e8723994a45bc0946cd0f297ef45402b6629fe94a45bc0e1a7bbfc98ef45403681d88896a45bc03698e19a96ef4540b41b221395a45bc0619390a394ef454079c1f1c693a45bc09bd31ba496ef454025a9f17794a45bc0b85c589297ef454055e8723994a45bc0946cd0f297ef4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

NOTE="House 1.5 storeys: eave 3.3 m, main ridge 6.1 m, porch-wing ridge 4.7 m, from nomination (1.5 storey) and JR-1 proportion on the 11.0x9.8 m L footprint."
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # Stage 1: main block u -6.78..2.52, v -4.8..4.99; porch wing
    # u 2.52..4.25 on +v half, walls recessed to u=3.35 under its roof.
    s.box(-6.78,2.52,-4.8,4.99,0,0.3,"trim"); s.box(2.52,4.25,-0.19,4.99,0,0.3,"trim")
    s.walls(-6.78,2.52,-4.8,4.99,0.25,3.3)
    s.roof_gable(-6.78,2.52,-4.8,4.99,3.3,6.1,axis="u",over=0.4)
    s.walls(2.52,3.35,-0.19,4.99,0.25,2.7)
    s.roof_gable(2.35,4.25,-0.19,4.99,2.7,4.7,axis="u",over=0.35)
    for v in (0.15,4.65): s.column(4.1,v,0.3,2.7,r=0.11,mat="trim")
    s.box(3.35,4.25,-0.19,4.99,0.25,0.42,"trim")  # porch deck
    if stage<2: return s
    # Stage 2: JR-1 front openings + side/rear windows (unseen = plain rhythm).
    F=((2.52,-4.8),(2.52,-0.19)); PF=((3.35,-0.19),(3.35,4.99))
    SE=((-6.78,-4.8),(2.52,-4.8)); NW=((2.52,4.99),(-6.78,4.99))
    BK=((-6.78,4.99),(-6.78,-4.8))
    s.win(F,0.5,1.5,1.1,2.5)                    # front ground window
    s.win(((2.52,-2.6),(2.52,0.6)),0.72,1.3,3.9,5.0)  # upper gable window
    s.win(PF,0.62,1.0,0.42,2.45,"door")         # porch door
    s.win(PF,0.25,1.1,1.0,2.3)                  # porch window
    for t in (0.2,0.45,0.7,0.9): s.win(SE,t,1.1,1.1,2.4)
    for t in (0.15,0.4,0.65,0.88): s.win(NW,t,1.1,1.1,2.4)
    s.win(BK,0.5,1.0,0.3,2.3,"door"); s.win(BK,0.22,1.0,1.2,2.4)
    s.box(4.18,4.3,2.0,2.8,3.55,4.25,"trim")    # antler mount plaque, porch gable
    s.steps(PF,0.62,w=1.4,top=0.42,n=2)
    if stage<3: return s
    # Stage 3: novelty-log courses, corner boards, eave trim, chimney.
    for h in (0.8,1.25,1.7,2.15,2.6,3.05):
        s.band(-6.78,2.52,-4.8,4.99,h,h+0.06,mat="trim",off=0.04)
    s.band(-6.78,2.52,-4.8,4.99,3.16,3.3,mat="trim",off=0.09)
    s.band(2.52,3.35,-0.19,4.99,2.56,2.7,mat="trim",off=0.09)
    for u,v in ((-6.78,-4.8),(-6.78,4.99),(2.52,-4.8)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.25,3.3,"trim")
    s.chimney(-4.6,0.1,4.6,6.7,w=0.6,mat="trim")
    s.rail(((4.2,-0.1),(4.2,1.6)),0.42,1.25,n=5)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
