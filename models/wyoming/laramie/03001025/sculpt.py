#!/usr/bin/env python3
"""Texas Oil Company, 1122 W. 23rd St., Cheyenne (03001025), 2 contributing.
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; both buildings, Texaco signboards, sliding doors).
Building 1 (west): two-story brick 28x30 ft, front-gabled tar/gravel roof,
straddle-ridge chimney, L-shaped south loading dock, corbeled cornice,
south pedestrian entrance, east entrances/window, north upper and basement
windows, west covered bays under faded Texaco signboard, 1-over-1 windows.
Building 2 (east): two-story red brick 36x37 ft, front-gabled built-up
roof, corbeled cornice and parapet, matching wood two-leaf sliding doors
south/north with second-story 6-over-6 windows above, west small windows
and sealed entrance, east four 4-light windows under large Texaco sign.
Match: two footprints modelled together -- east c701dc61 v2 (118.6 m2,
approx 10.9x10.8 m vs documented 36x37 ft) and west named Texas Oil
Company 910430bd v2 (79.9 m2, approx 8.9x9.0 m vs 28x30 ft), centres
approx 50 m apart along the grid. footprintProblem one-of-several.
Anchor is the mean of all ring vertices of both footprints, never NRHP
point. ANG=26: u NE, v NW; south gable fronts at low v.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': 'c701dc61-4c18-4982-9a14-406b28923812', 'version': 2, 'outline': [[-104.8300226, 41.1352044], [-104.8299658, 41.1351159], [-104.8298492, 41.1351583], [-104.8299059, 41.1352468], [-104.8300226, 41.1352044]]}, {'gersId': '910430bd-7314-4470-a448-b8380a6a6b0e', 'version': 2, 'outline': [[-104.8305416, 41.1349901], [-104.8304937, 41.1349166], [-104.8303997, 41.1349514], [-104.8304476, 41.1350249], [-104.8305416, 41.1349901]]}]
REF="03001025"; NAME='Texas Oil Company'
GERS="c701dc61-4c18-4982-9a14-406b28923812"
WALL=[0.56, 0.33, 0.25, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.2, 0.22, 0.25, 1]
TEXTURE="brick"
ANCHOR=(-104.8302033, 41.1350761)
WKB="01030000000100000005000000387c1c171f355ac03d23b6604e9144401af3df281e355ac0b6d5517a4b91444027a7d13f1c355ac03824ffdd4c9144407ad0a22d1d355ac0bf7163c44f914440387c1c171f355ac03d23b6604e914440"
ANG=26
NOTE='Two contributing front-gabled brick buildings modelled together; eaves 5.8/6.2 m and ridges 7.8/8.4 m estimated from photos; pending judge (see README).'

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


EAVE=6.2; TOTAL=8.4
EAST=(19.8,30.7,-4.8,6.0); WEST=(-29.7,-20.8,-5.2,3.9)
def build(stage=3):
    s=sculptor(25.25,0.6)
    # Stage 1 massing: both contributing front-gabled buildings.
    for (u0,u1,v0,v1),eave,ridge in ((EAST,6.2,8.4),(WEST,5.8,7.8)):
        s.B.c=s.T((u0+u1)/2,(v0+v1)/2)
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,eave,mat="wall")
        s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="v",over=0.25)
    s.chimney(-25.25,-0.65,6.8,8.6,w=0.8,mat="wall")
    if stage<2: return s
    # Stage 2 openings. East building: sliding doors S/N, upper 6/6
    # windows, east 4-light windows, west small windows/sealed door.
    s.B.c=s.T(25.25,0.6)
    for v,face in ((-4.8,"S"),(6.0,"N")):
        s.box(23.25,27.25,v-0.09,v+0.09,0.1,3.8,"trim")
        s.box(25.2,25.3,v-0.12,v+0.12,0.1,3.4,"accent")
        win(s,25.25,v,1.1,4.3,5.9,face=face)
    for v in (-3.0,-0.5,2.0,4.5):
        win(s,30.7,v,0.9,2.2,3.6,face="E")
    for v in (-2.0,2.5):
        win(s,19.8,v,0.8,2.4,3.6,face="W")
    win(s,19.8,0.2,1.0,0.2,2.6,face="W")
    # West building: south entry and dock, east doors/window, north
    # upper/basement windows, west covered bays.
    s.B.c=s.T(-25.25,-0.65)
    win(s,-25.25,-5.2,1.2,1.0,3.4,"door",face="S")
    s.box(-29.2,-21.3,-7.0,-5.2,0,1.0,"trim")
    s.steps(((-26.5,-7.1),(-23.9,-7.1)),0.5,w=2.2,top=1.0,n=4)
    for v in (-3.5,1.5):
        win(s,-20.8,v,1.1,1.0,3.2,"door",face="E")
    win(s,-20.8,-1.0,0.9,2.4,4.0,face="E")
    win(s,-25.25,3.9,0.9,3.8,5.4,face="N")
    win(s,-27.5,3.9,0.8,0.3,1.2,face="N")
    for v in (-3.0,1.0):
        win(s,-29.7,v,1.2,1.8,3.8,face="W")
    if stage<3: return s
    # Stage 3 materials: corbeled cornice bands, Texaco signboard
    # panels (lettering abstracted), gable trim, dock rail.
    for rect,eave in ((EAST,6.2),(WEST,5.8)):
        s.B.c=s.T((rect[0]+rect[1])/2,(rect[2]+rect[3])/2)
        s.band(*rect,eave-0.55,eave-0.15,mat="trim",off=0.14)
        s.band(*rect,0,0.6,mat="trim",off=0.1)
    s.B.c=s.T(25.25,0.6)
    s.box(30.62,30.82,-3.8,5.0,4.2,5.7,"trim")   # east Texaco signboard
    s.B.c=s.T(-25.25,-0.65)
    s.box(-29.82,-29.62,-4.2,2.8,4.0,5.4,"trim") # west Texaco signboard
    s.rail(((-29.0,-6.9),(-21.5,-6.9)),1.0,1.9,n=10)
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
