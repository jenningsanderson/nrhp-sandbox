#!/usr/bin/env python3
"""Death Canyon Barn (aka Patrol Cabin), 5 trail miles NW of Phelps Lake
near Alaska Basin, Moose (98001024).
Evidence read/seen: NPS nomination Section 7 + continuation sheets +
Photos fetched cache-first to shared Wyoming NPS cache 2026-12-31
(views to SW/SE/NW/NE, gable end with protruding log ends, corral,
windfall roof damage). One-and-one-half-storey saddle-notched log
building, rectangular footprint on a substantial granite stone
foundation extending beyond the corners; dark-brown stained logs,
mortar daubing, chopper-cut log ends extending 15-24 in beyond the
eave line; wood-shingle side-gable roof with exposed log rafter and
purlin ends and a metal chimney low in the west slope; 12-in vertical
plank gable ends with scalloped board ends, six centre boards dropped
in a decorative pattern. East (front) elevation: five-panel pedestrian
door sharply offset south in/near the 52-in original barn-door frame,
wide opening infilled with vertical planks, two-step plank stoop.
North elevation: two four-light hopper windows and a board-and-batten
hay door centred under the gable. West: centred 6-by-6 sliding sash.
South: centred 6-by-6 sliding sash and two wood-slat gable vents.
All windows paired with functional plank shutters on iron hinges.
Match scrutinised: only candidate 2f9e4c4b v1 NAMED 'Death Canyon
Barn' (OSM, 69.7 m2, 10.0x6.9 m rectangle) although 112.3 m from the
NRHP point -- exact name plus rectangular log-barn plan wins over the
erroneous point; footprintProblem: none. Local frame u to the SE
along the long axis (ANG -33), v to the NE = east/front; north gable
at u=-5, south gable at u=+5; origin = footprint ring vertex-mean,
never the NRHP point. Corral (contributing structure) unmodelled.
Stage-5 fix (judge 3.30): ridge lowered 5.4->4.7 m (moderate pitch,
rise well under wall), chimney raised clear of west slope, east
infill/door/shutters separated, 6-by-6 light grids, granite block
relief proud of corners. FOOTPRINTS/anchor unchanged; corral still
unmodelled. No arguments; candidate = rounds/stage-5.gltf.
No generic generator, no photo textures, no Mapillary. Pending re-judge."""
FOOTPRINTS=[{'gersId': '2f9e4c4b-9b4b-4a49-a218-12f1d02ae440', 'version': 1, 'outline': [[-110.8311112, 43.6641123], [-110.8312159, 43.6641612], [-110.8312625, 43.6641091], [-110.8311578, 43.6640601], [-110.8311112, 43.6641123]]}]
import sys
from pathlib import Path
REF="98001024"; NAME="Death Canyon Barn"
GERS="2f9e4c4b-9b4b-4a49-a218-12f1d02ae440"
ANG=-33; EAVE=2.9; TOTAL=4.7
WALL=[0.3, 0.2, 0.13, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.13, 0.15, 0.17, 1]
TEXTURE="clapboard"
ANCHOR=[-110.8311868, 43.6641107]
WKB="01030000000100000005000000b7d507ed30b55bc088afc0a101d54540939a2ca432b55bc0d5a2f43b03d5454009f9a06733b55bc0edbce88601d545402e347cb031b55bc00c0adeebffd44540b7d507ed30b55bc088afc0a101d54540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def Wv(s,u,v,w=1.0,h0=1.1,h1=2.2,kind="rect",mat="accent"):
    seg=((u+w/2,v),(u-w/2,v)) if v>=0 else ((u-w/2,v),(u+w/2,v))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def Wu(s,u,v,w=1.0,h0=1.1,h1=2.2,kind="rect",mat="accent"):
    seg=((u,v+w/2),(u,v-w/2)) if u>=0 else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)

def pane_v(s,u,v,w,h0,h1,cols=2,rows=2,mat="accent",frame="wall",sgn=None):
    g=sgn or (1 if v>=0 else -1); a,b=sorted((v,v+g*0.07)); c,d=sorted((v,v+g*0.12))
    s.box(u-w/2,u+w/2,a,b,h0,h1,mat)
    for du in (-w/2,w/2): s.box(u+du-0.05,u+du+0.05,c,d,h0-0.05,h1+0.05,frame)
    for hh in (h0,h1): s.box(u-w/2-0.05,u+w/2+0.05,c,d,hh-0.05,hh+0.05,frame)
    for k in range(1,cols):
        x=u-w/2+w*k/cols; s.box(x-0.03,x+0.03,c,d,h0,h1,frame)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows; s.box(u-w/2,u+w/2,c,d,hh-0.03,hh+0.03,frame)
def pane_u(s,u,v,w,h0,h1,cols=2,rows=2,mat="accent",frame="wall",sgn=None):
    g=sgn or (1 if u>=0 else -1); a,b=sorted((u,u+g*0.07)); c,d=sorted((u,u+g*0.12))
    s.box(a,b,v-w/2,v+w/2,h0,h1,mat)
    for dv in (-w/2,w/2): s.box(c,d,v+dv-0.05,v+dv+0.05,h0-0.05,h1+0.05,frame)
    for hh in (h0,h1): s.box(c,d,v-w/2-0.05,v+w/2+0.05,hh-0.05,hh+0.05,frame)
    for k in range(1,cols):
        x=v-w/2+w*k/cols; s.box(c,d,x-0.03,x+0.03,h0,h1,frame)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows; s.box(c,d,v-w/2,v+w/2,hh-0.03,hh+0.03,frame)
def door_v(s,u,v,w,h0,h1,mat="wall",frame="wall",sgn=None,double=False):
    g=sgn or (1 if v>=0 else -1); a,b=sorted((v,v+g*0.08)); c,d=sorted((v,v+g*0.13))
    s.box(u-w/2,u+w/2,a,b,h0,h1,mat)
    for du in (-w/2,w/2): s.box(u+du-0.06,u+du+0.06,c,d,h0,h1+0.06,frame)
    s.box(u-w/2-0.06,u+w/2+0.06,c,d,h1-0.02,h1+0.08,frame)
    if double: s.box(u-0.04,u+0.04,c,d,h0,h1,frame)
    for k in range(1,5):
        hh=h0+(h1-h0)*k/5; s.box(u-w/2+0.08,u+w/2-0.08,c,d,hh-0.035,hh+0.035,frame)
def door_u(s,u,v,w,h0,h1,mat="wall",frame="wall",sgn=None,double=False):
    g=sgn or (1 if u>=0 else -1); a,b=sorted((u,u+g*0.08)); c,d=sorted((u,u+g*0.13))
    s.box(a,b,v-w/2,v+w/2,h0,h1,mat)
    for dv in (-w/2,w/2): s.box(c,d,v+dv-0.06,v+dv+0.06,h0,h1+0.06,frame)
    s.box(c,d,v-w/2-0.06,v+w/2+0.06,h1-0.02,h1+0.08,frame)
    if double: s.box(c,d,v-0.04,v+0.04,h0,h1,frame)
    for k in range(1,5):
        hh=h0+(h1-h0)*k/5; s.box(c,d,v-w/2+0.08,v+w/2-0.08,hh-0.035,hh+0.035,frame)
def shutter_v(s,u,v,w=0.6,h0=1.05,h1=2.45):
    g=1 if v>=0 else -1; a,b=sorted((v,v+g*0.1))
    s.box(u-w/2,u+w/2,a,b,h0,h1,"wall")
    for k in range(4):
        hh=h0+(h1-h0)*k/3; x=u-w/2+w*k/3
        s.box(x-0.14,x+0.14,a,b,hh-0.07,hh+0.07,"roof")  # stepped diagonal brace
    for du in (-w/6,w/6): s.box(u+du-0.025,u+du+0.025,a,b,h0,h1,"roof")
def shutter_u(s,u,v,w=0.6,h0=1.05,h1=2.45):
    g=1 if u>=0 else -1; a,b=sorted((u,u+g*0.1))
    s.box(a,b,v-w/2,v+w/2,h0,h1,"wall")
    for k in range(4):
        hh=h0+(h1-h0)*k/3; x=v-w/2+w*k/3
        s.box(a,b,x-0.14,x+0.14,hh-0.07,hh+0.07,"roof")
    for dv in (-w/6,w/6): s.box(a,b,v+dv-0.025,v+dv+0.025,h0,h1,"roof")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # Massing: granite foundation proud of the corners, log
    # rectangle 10.0 x 6.9 m to the outline, steep wood-shingle
    # side-gable roof, metal chimney low in the west (v<0) slope.
    s.box(-5.45,5.45,-3.9,3.9,0,0.55,"trim")
    s.prism([(-5,-3.45),(5,-3.45),(5,3.45),(-5,3.45)],0.4,EAVE,mat="wall")
    s.roof_gable(-5,5,-3.45,3.45,EAVE,TOTAL,axis="u",over=0.65)
    s.cyl(-1.8,-2.1,0.19,3.0,5.0,mat="accent")          # metal chimney, clear of slope
    s.box(-2.02,-1.58,-2.32,-1.88,4.92,5.08,"trim")     # chimney cap
    for u in [x*1.05-4.7 for x in range(10)]:           # granite block relief
        for v in (-3.92,3.92): s.box(u,u+0.85,v-0.05,v+0.05,0.08,0.48,"trim")
    for v in [x*1.05-2.9 for x in range(6)]:
        for u in (-5.47,5.47): s.box(u-0.05,u+0.05,v,v+0.85,0.08,0.48,"trim")
    # Openings: east/front plank infill of the wide barn-door
    # opening with the five-panel pedestrian door offset south (+u),
    # plank stoop; north hopper windows + hay door; west and south
    # centred 6-by-6 sashes; south gable vents. Shutters beside sashes.
    s.box(0.65,2.3,3.42,3.56,0.45,2.75,"roof")          # 52-in frame, plank infill (mid tone)
    for u in [0.86+x*0.21 for x in range(7)]:           # 8-in vertical planks
        s.box(u-0.025,u+0.025,3.56,3.62,0.45,2.75,"wall")
    for u in (0.62,2.33): s.box(u-0.07,u+0.07,3.5,3.64,0.4,2.82,"wall")
    s.box(0.55,2.4,3.5,3.64,2.72,2.86,"wall")
    door_v(s,2.95,3.5,0.95,0.45,2.55,mat="accent",frame="trim")  # five-panel door, offset S
    s.box(2.58,3.32,3.6,3.66,0.5,1.25,"trim")           # bear/rodent metal patch, lower panels
    s.steps(((3.9,3.75),(1.9,3.75)),0.5,w=1.8,top=0.45,n=2)
    pane_v(s,-3.4,3.45,1.15,1.15,2.35,cols=3,rows=4)    # front 6-by-6 sash
    for du in (-0.92,0.92): shutter_v(s,-3.4+du,3.45)
    for v in (-1.9,1.9):                                # north four-light hoppers
        pane_u(s,-5,v,0.85,1.35,2.25,cols=2,rows=2,sgn=-1)
        shutter_u(s,-5,v+(0.78 if v>0 else -0.78),w=0.5,h0=1.3,h1=2.3)
    door_u(s,-5,0,1.15,3.05,4.15,mat="roof",frame="wall",sgn=-1)  # hay door under gable
    for v in (-0.38,0,0.38): s.box(-5.14,-5.06,v-0.04,v+0.04,3.05,4.15,"wall")
    pane_v(s,0,-3.45,1.25,1.1,2.4,cols=3,rows=4)        # west 6-by-6
    for du in (-0.98,0.98): shutter_v(s,du,-3.45)
    pane_u(s,5,0,1.25,1.1,2.4,cols=3,rows=4,sgn=1)      # south 6-by-6
    for dv in (-0.98,0.98): shutter_u(s,5,dv)
    for v in (-1.7,1.7):                                # south gable slat vents
        s.box(5.0,5.1,v-0.28,v+0.28,3.45,3.95,"accent")
        for hh in (3.58,3.72,3.86): s.box(5.08,5.15,v-0.28,v+0.28,hh,hh+0.05,"trim")
    # Materials: horizontal log coursing, protruding
    # chopper-cut corner log ends, exposed rafter/purlin ends under
    # both eaves, scalloped/dropped centre gable boards, shutter
    # diagonal braces, foundation stone band.
    for k in range(8):
        hh=0.72+k*0.31
        s.band(-5,5,-3.45,3.45,hh,hh+0.07,mat="trim",off=0.035)
    s.band(-5.45,5.45,-3.9,3.9,0.18,0.3,mat="wall",off=0.04)
    for u in (-5,5):
        for v in (-3.45,3.45):
            for k in range(6):
                hh=0.65+k*0.42
                s.box(u-0.16,u+0.16,v-0.16,v+0.16,hh,hh+0.24,"wall")
                s.box(u+(0.35 if u>0 else -0.35)-0.3,u+(0.35 if u>0 else -0.35)+0.3,
                      v-0.14,v+0.14,hh,hh+0.22,"wall")
    for u in [x*0.9-4.5 for x in range(11)]:           # rafter ends
        for v in (-3.95,3.95):
            s.box(u-0.09,u+0.09,v-0.35,v+0.35,EAVE-0.12,EAVE+0.06,"wall")
    for u in (-5.06,5.06):                             # gable boards
        for v in [x*0.62-2.8 for x in range(10)]:
            drop=0.3 if abs(v)<1.9 else 0.0
            s.box(u-0.05,u+0.05,v-0.24,v+0.24,EAVE-drop,max(EAVE+0.05,4.62-abs(v)*0.5),"roof" if int(v*2)%2 else "wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5: 1.5-storey log barn/patrol cabin; eave 2.9 m, ridge lowered to 4.7 m per judge/photos; corral unmodelled; pending re-judge (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
