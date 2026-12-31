#!/usr/bin/env python3
"""Jenny Lake Boat Concession Facilities, S end of Jenny Lake, Moose
(98001032) -- two contributing buildings: Reimer's Cabin (1937) and
the Jenny Lake Boathouse (ca. 1930).
Evidence read/seen: NPS nomination Section 7 + continuation sheets +
Photos fetched cache-first to shared Wyoming NPS cache 2026-12-31
(Reimer's Cabin views to W/S/NE/SW/SSE/ENE incl. east porch with dog,
south gable, metal roof; boathouse interior/exterior). Reimer's Cabin:
one-and-one-half-storey log building, ventral saddle notches, split-
pole chinking, staggered/flush log ends, dark-brown stain, stone
foundation; board-and-batten frame gable ends with decorative board
cuts; metal-panel gable roof, interior concrete-block chimney with
ceramic pot, exposed log rafter ends. East (front): open shed-roof
porch on a river-cobble foundation, each porch-roof corner on three
log columns, tongue-and-groove floor, sheltering a double-leaf
vertical-board entry at the north end and a 6-by-6 sliding sash; south
of the porch two more 6-by-6 sashes, then the screened porch in the
southeast corner. South: screened-porch entry offset east flanked by
screened openings, board steps with log handrail, board-infilled west
end, centred four-light gable casement. West: two 6-by-6 sashes in the
north two-thirds, shutters over the south third. North: centred 6-by-6
sash and four-light gable casement. Windows trimmed with 5-in milled
logs. Boathouse (rectangular one-storey log, front gable to the lake,
full-width hinged doors, 9-by-9 sashes) has no candidate footprint
northwest on the lakeshore and is UNMODELLED.
Match: top candidate 026adf13 v2 (21.4 m, 100.1 m2, OSM+Microsoft ML,
height 3.20 m) -- outline is the cabin rectangle plus the northeast
porch protrusion, exactly the documented plan; footprintProblem:
one-of-several (matched building modelled, boathouse flagged).
Local frame u east, v north (ANG 0); origin = footprint ring
vertex-mean, never the NRHP point.
Stage-5 fix (judge 3.20, one-of-several): east porch opened (solid
rail panel removed), triple log columns + beams explicit, screened
SE porch framed as screen, board-and-batten gables vertical,
6-by-6 grids, rafter ends kept off porch roof. Boathouse still
unmodelled (no footprint; none invented). FOOTPRINTS/anchor
unchanged. No arguments; candidate = rounds/stage-5.gltf.
Pending re-judge."""
FOOTPRINTS=[{'gersId': '026adf13-e8f4-498d-ac2b-937db18d89f0', 'version': 2, 'outline': [[-110.7262026, 43.7511972], [-110.7262011, 43.7512423], [-110.7263151, 43.7512444], [-110.7263188, 43.7511357], [-110.7262246, 43.751134], [-110.7262224, 43.7511976], [-110.7262026, 43.7511972]]}]
import sys
from pathlib import Path
REF="98001032"; NAME="Jenny Lake Boat Concession Facilities"
GERS="026adf13-e8f4-498d-ac2b-937db18d89f0"
ANG=0; EAVE=3.2; TOTAL=6.3
WALL=[0.28, 0.18, 0.11, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.13, 0.15, 0.17, 1]
TEXTURE="clapboard"
ANCHOR=[-110.7262474, 43.7511919]
WKB="010300000001000000070000004a51781a7aae5bc0636cd73a27e045406eb42d147aae5bc098ef2ab528e04540d24554f27bae5bc0cda6c8c628e04540141ed9017cae5bc0d52df13625e045403ea3be767aae5bc0f374ae2825e04540d967846d7aae5bc0b66a323e27e045404a51781a7aae5bc0636cd73a27e04540"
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

# Cabin rectangle + NE porch protrusion, to the outline.
MAIN=(-4.0,3.7,-6.2,6.0); PORCH=(3.7,5.5,0.7,5.7)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # Massing: stone foundation, log rectangle, steep
    # metal-panel gable roof (ridge N-S), shed-roof east porch on
    # triple log columns over a cobble foundation, block chimney.
    s.box(-4.15,3.85,-6.35,6.15,0,0.5,"trim")
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],
            0.4,EAVE,mat="wall")
    s.roof_gable(*MAIN,EAVE,TOTAL,axis="v",over=0.6)
    s.box(PORCH[0],PORCH[1],PORCH[2],PORCH[3],0,0.45,"trim")   # cobble base
    s.box(PORCH[0],PORCH[1]+0.15,PORCH[2],PORCH[3],0.45,0.6,"roof")  # tongue-and-groove floor
    s.roof_shed_u(PORCH[0],PORCH[1],PORCH[2],PORCH[3],3.35,2.75,over=0.3)
    for v0 in (PORCH[2]+0.45,PORCH[3]-1.09):           # triple log columns, each corner
        for dv in (0,0.32,0.64):
            s.column(PORCH[1]-0.18,v0+dv,0.6,2.72,r=0.145,mat="wall")
    s.box(5.12,5.52,0.75,5.65,2.62,2.86,"wall")         # porch beam over columns
    for v in (0.8,5.6): s.box(3.7,5.5,v-0.11,v+0.11,2.62,2.86,"wall")  # side beams
    for v in [1.0+x*0.55 for x in range(9)]:           # river-cobble base relief
        s.box(5.48,5.62,v,v+0.42,0.06,0.4,"trim" if int(v*2)%2 else "wall")
    s.chimney(-0.6,2.8,4.6,6.55,w=0.55,mat="trim")
    s.cyl(-0.6,2.8,0.18,6.5,6.85,mat="accent")         # ceramic pot
    # Openings: double-leaf board entry + 6-by-6 sashes (3x4 grids),
    # framed screened SE porch, south entry, west shutters, gables.
    door_u(s,3.7,4.6,1.5,0.6,2.7,mat="wall",frame="roof",sgn=1,double=True)
    pane_u(s,3.7,4.95,0.5,1.95,2.5,cols=2,rows=2,sgn=1)  # light in upper leaf
    pane_u(s,3.7,2.2,1.25,1.15,2.5,cols=3,rows=4,sgn=1)  # porch 6-by-6
    for v in (-0.6,-2.8):
        pane_u(s,3.7,v,1.25,1.15,2.5,cols=3,rows=4,sgn=1)
    s.box(3.68,3.8,-6.1,-4.3,0.7,2.6,"roof")            # screened porch, east screen
    s.box(1.2,3.7,-6.28,-6.16,0.7,2.6,"roof")           # screened porch, south screen
    for v in (-6.0,-5.2,-4.4): s.box(3.78,3.88,v-0.05,v+0.05,0.65,2.65,"wall")
    for u in (1.35,2.4,3.55): s.box(u-0.05,u+0.05,-6.32,-6.2,0.65,2.65,"wall")
    s.box(3.78,3.88,-6.15,-4.25,2.52,2.66,"wall"); s.box(1.15,3.75,-6.32,-6.2,2.52,2.66,"wall")
    door_v(s,2.4,-6.2,1.0,0.55,2.55,mat="wall",frame="roof")
    s.steps(((1.5,-6.55),(3.3,-6.55)),0.5,w=1.6,top=0.55,n=3)
    pane_v(s,-0.15,-6.2,0.75,4.15,5.0,cols=2,rows=2)    # south gable casement
    for v in (4.2,1.4):
        pane_u(s,-4.0,v,1.25,1.15,2.5,cols=3,rows=4,sgn=-1)
    shutter_u(s,-4.0,-4.4,w=1.6,h0=1.0,h1=2.65)         # west shutters, south third
    pane_v(s,-0.15,6.0,1.25,1.15,2.5,cols=3,rows=4)
    pane_v(s,-0.15,6.0,0.75,4.15,5.0,cols=2,rows=2)     # north gable casement
    # Materials: log coursing, staggered corner log ends,
    # exposed rafter ends, board-and-batten gable strips with dropped
    # decorative board ends, milled-log window frames, open porch (no rail panel).
    for k in range(8):
        hh=0.72+k*0.33
        s.band(*MAIN,hh,hh+0.07,mat="trim",off=0.035)
    for u in (MAIN[0],MAIN[1]):
        for v in (MAIN[2],MAIN[3]):
            for k in range(6):
                hh=0.65+k*0.45; ext=0.42 if k%2 else 0.18
                s.box(u+(ext if u>0 else -ext)-0.28,u+(ext if u>0 else -ext)+0.28,
                      v-0.14,v+0.14,hh,hh+0.24,"wall")
    for v in [x*1.25-5.6 for x in range(10)]:          # rafter ends (not over porch)
        s.box(-4.85,-4.25,v-0.08,v+0.08,EAVE-0.1,EAVE+0.08,"wall")
        if v<0.4: s.box(3.95,4.55,v-0.08,v+0.08,EAVE-0.1,EAVE+0.08,"wall")
    for v in (-6.26,6.06):                             # board-and-batten gables, vertical
        for i,u in enumerate([x*0.72-3.6 for x in range(11)]):
            top=max(EAVE+0.05,6.05-abs(u+0.15)*0.72)
            s.box(u-0.3,u+0.3,v-0.06,v+0.06,EAVE-0.25,top,"wall")
            s.box(u+0.3,u+0.42,v-0.09,v+0.09,EAVE-0.25,top,"roof")  # batten relief
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5: Reimer's Cabin (matched building of 2); eave 3.2 m, ridge 6.3 m; open triple-column porch; boathouse unmodelled, pending re-judge (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
