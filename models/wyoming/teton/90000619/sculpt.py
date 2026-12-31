#!/usr/bin/env python3
"""Moose Entrance Kiosk, Teton Park Rd, Moose (90000619).
Evidence read/seen: NPS nomination Section 7 + Photos (front 3/4 looking
NW) fetched cache-first sequentially 2026-12-31. Small one-storey log
kiosk, steeply pitched gable roof, very high window-to-wall ratio, brown
stained log walls, green wood shingles, rough millwaste trim, board-and-
batten door, concrete foundation; moved early 1960s to NE edge of scenic
highway NW of HQ, near two modern roadway kiosks. Photo: gable front with
sign board and two tall multi-pane windows, side with three tall windows,
stone chimney on ridge toward rear.
Match: top candidate 1effce28 'Moose Entrance Station' 4.1x3.3 m, 13.6 m2,
267.5 m from the (erroneous) NRHP point in wyoming-matches.json, but its
centroid matches the published coordinates 43.660347,-110.721411; the two
narrow 4.7x1.9 m 'Kiosk East/West' candidates are the modern roadway
kiosks named in Section 7, and 'Entrance Office' is far too large.
footprintProblem: none. u=SE along ridge (front gable at +u, facing the
road), v=NE; origin = footprint ring vertex-mean, never NRHP point.
Stages 1 massing, 2 openings/features, 3 materials; candidate = stage 3.
No generator, no photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[{'gersId': '1effce28-35ef-4ee5-b6d4-1421ae6d5e49', 'version': 1, 'outline': [[-110.7214305, 43.6603534], [-110.7214112, 43.6603189], [-110.7213736, 43.6603304], [-110.7213928, 43.6603646], [-110.7214305, 43.6603534]]}]
import sys
from pathlib import Path
REF="90000619"; NAME='Moose Entrance Kiosk'
GERS="1effce28-35ef-4ee5-b6d4-1421ae6d5e49"
ANG=-68; EAVE=2.6; TOTAL=5.5
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.3, 0.38, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]
TEXTURE="clapboard"
ANCHOR=(-110.721402025, 43.660341825)
WKB="0103000000010000000500000090f5d4ea2bae5bc0b566d07586d44540f6bde1992bae5bc02137685485d44540a90c2dfc2aae5bc0fd46e0b485d4454079e4b44c2bae5bc0d337c4d386d4454090f5d4ea2bae5bc0b566d07586d44540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

NOTE="One storey, eave 2.6 m, steep gable ridge 4.7 m, chimney 5.5 m, from nomination photo proportion on the 4.1x3.3 m footprint; no documented dimensions."
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4)
    # Stage 1: log box on concrete plinth, steep gable (ridge along u).
    s.box(-2.06,2.06,-1.64,1.64,0,0.35,"trim")
    s.walls(-2.06,2.06,-1.64,1.64,0.3,EAVE)
    s.roof_gable(-2.06,2.06,-1.64,1.64,EAVE,4.7,axis="u",over=0.42)
    s.chimney(-0.9,0,3.4,5.5,w=0.62,mat="trim")  # stone stack, rear of ridge
    if stage<2: return s
    # Stage 2: tall multi-pane windows (front 2, sides 3+3), rear door.
    F=((2.06,-1.64),(2.06,1.64)); BK=((-2.06,1.64),(-2.06,-1.64))
    NE=((-2.06,1.64),(2.06,1.64)); SW=((2.06,-1.64),(-2.06,-1.64))
    for t in (0.28,0.72): s.win(F,t,0.78,0.75,2.35)
    for seg in (NE,SW):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.72,0.75,2.35)
    s.win(BK,0.5,0.85,0.35,2.25,"door")  # board-and-batten rear door
    s.box(2.06,2.22,-0.85,0.85,2.85,3.75,"trim")  # gable sign board (photo)
    s.steps(BK,0.5,w=1.1,top=0.35,n=2)
    if stage<3: return s
    # Stage 3: log courses, corner notching, millwaste trim, eave boards.
    for h in (0.75,1.15,1.55,1.95,2.35):
        s.band(-2.06,2.06,-1.64,1.64,h,h+0.07,mat="trim",off=0.045)
    for u in (-2.06,2.06):
        for v in (-1.64,1.64):
            for k in range(6):
                s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.35+k*0.38,0.62+k*0.38,"trim")
    s.band(-2.06,2.06,-1.64,1.64,EAVE-0.14,EAVE,mat="trim",off=0.1)
    s.box(2.22,2.3,-0.7,0.7,3.05,3.55,"accent")  # sign face, lettering abstracted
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
