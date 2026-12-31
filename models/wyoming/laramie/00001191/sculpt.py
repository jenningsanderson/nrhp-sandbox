#!/usr/bin/env python3
"""Federal Office Building, 308 W. 21st St., Cheyenne (00001191).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; south front, east/west ends, north rear, entry detail).
Four story plus basement, modified rectangular plan approx 127 ft wide x
50 ft deep, buff brick, limestone base/cornices, flat roof; main south
entry with limestone Doric pilasters and entablature; nine window bays on
north/south and three on east/west in first three stories, vertical metal
3-over-3 bays with decorative spandrel panels and limestone lintels;
continuous limestone cornice/frieze above third story (1932 termination,
inscription on south); fourth story 1937 addition with paired 2-over-1
casements and simple limestone cornice; 1974 four-story enclosed stairwell
addition on east elevation; brick elevator addition above part of fourth
story; brick chimney at northwest corner; granite entry steps.
Match: top candidate 23b092c9 v2 named Federal Office Building, point in
footprint, 683.6 m2, height 12.09 m; outline main block approx 39.6x16.4 m
plus east stair protrusion vs documented 38.7x15.2 m. footprintProblem none.
Local frame ANG=26: u NE along long facade, v NW; south front v=-6.4.
Stages 1 massing, 2 openings, 3 limestone bands/pilasters/panels.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '23b092c9-5bbd-49c2-83f3-4c4414498144', 'version': 2, 'outline': [[-104.8197017, 41.1369593], [-104.820153, 41.1367875], [-104.8200666, 41.136661], [-104.8196441, 41.1368129], [-104.8196585, 41.1368364], [-104.8196225, 41.136849], [-104.8197017, 41.1369593]]}]
REF="00001191"; NAME='Federal Office Building--Cheyenne'
GERS="23b092c9-5bbd-49c2-83f3-4c4414498144"
WALL=[0.86, 0.76, 0.59, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.24, 0.27, 0.3, 1]
TEXTURE="brick"
ANCHOR=(-104.8198077, 41.1368177)
WKB="01030000000100000007000000707e1efe75345ac00831e1e187914440d82d02637d345ac03480b74082914440afe29ef87b345ac0bfd18e1b7e91444000f7860c75345ac0e195c91583914440dcd8ec4875345ac08173ebda839144403524eeb174345ac0c2be9d4484914440707e1efe75345ac00831e1e187914440"
ANG=26
NOTE='Four stories plus basement, documented approx 127x50 ft; eave 12.6 m estimated from photos and Overture height 12.09 m, chimney 16.0 m; pending judge (see README).'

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
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=12.6; TOTAL=16.0
MAIN=(-27.3,12.3,-6.4,9.9); STAIR=(12.3,15.4,-3.6,9.9)
BAYS=[-24.6+4.2*i for i in range(9)]
def build(stage=3):
    s=sculptor(-7.5,1.75)
    # Stage 1 massing: main block, east stair addition, elevator
    # penthouse, NW chimney, flat roofs.
    for (u0,u1,v0,v1) in (MAIN,STAIR):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall",cap="roof")
    s.prism([(-2,2),(6,2),(6,8),(-2,8)],EAVE,15.0,mat="wall",cap="roof")
    s.chimney(-25.6,8.6,11.0,16.0,w=1.2,mat="wall")
    if stage<2: return s
    # Stage 2 openings: 9 bays N/S, 3 bays E/W, spandrel rhythm,
    # paired fourth-story casements, south entry, basement windows.
    for v,face in ((-6.4,"S"),(9.9,"N")):
        for u in BAYS:
            if face=="S" and abs(u-BAYS[4])<0.1:
                win(s,u,v,2.2,0.9,3.6,"door",face=face)
            else:
                win(s,u,v,1.7,1.2,3.5,face=face)
            win(s,u,v,1.7,4.2,6.7,face=face)
            win(s,u,v,1.7,7.4,9.8,face=face)
            for du in (-0.55,0.55):
                win(s,u+du,v,0.8,10.6,12.0,face=face)
            win(s,u,v,1.1,0.25,0.95,face=face)
    s.steps(((BAYS[4]-2.0,-6.6),(BAYS[4]+2.0,-6.6)),0.5,w=3.4,top=0.9,n=4)
    for v in (-3.2,1.8,6.8):
        for h0,h1 in ((1.2,3.5),(4.2,6.7),(7.4,9.8)):
            win(s,-27.3,v,1.7,h0,h1,face="W")
            win(s,15.4,v+0.6,1.5,h0,h1,face="E")
        for du in (-0.5,0.5):
            win(s,-27.3,v+du,0.75,10.6,12.0,face="W")
    for u in (0.5,3.5):
        win(s,u,2.0,0.9,13.1,14.5,face="S")
    if stage<3: return s
    # Stage 3 materials: limestone base, third-story cornice/frieze,
    # top cornice, spandrel panels, entry pilasters/entablature.
    for rect in (MAIN,STAIR):
        s.band(*rect,0,1.05,mat="trim",off=0.14)
        s.band(*rect,9.9,10.4,mat="trim",off=0.24)
        s.band(*rect,12.2,12.6,mat="trim",off=0.22)
    for v in (-6.4,9.9):
        for u in BAYS:
            for h in (3.6,6.8):
                s.box(u-0.85,u+0.85,v-0.08,v+0.08,h,h+0.5,"trim")
    for du in (-1.7,1.7):
        s.box(BAYS[4]+du-0.3,BAYS[4]+du+0.3,-6.75,-6.35,0.9,4.3,"trim")
    s.box(BAYS[4]-2.3,BAYS[4]+2.3,-6.8,-6.3,4.3,4.85,"trim")
    s.box(BAYS[4]-0.7,BAYS[4]+0.7,-6.55,-6.35,5.0,5.7,"trim")  # eagle panel, abstracted
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
