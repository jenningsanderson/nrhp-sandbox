#!/usr/bin/env python3
"""Murie Residence, off Moose-Wilson Rd, Moose (90000616).
Evidence read/seen: NPS nomination Section 7 + Photos fetched
2026-12-31 (MH-1 residence front looking east, MH-2 studio front 3/4
looking northeast; dark low log buildings in trees). Two contributing
log buildings: main house (modelled, matched) + studio 16x26 ft
immediately north (unmodelled, separate). House T-shaped overall
45x65 ft, one story, saddle-notched dressed-log walls clear-varnished
natural tan, grooved/kerfed logs, large inset porch, log ceilings,
two intersecting gable roofs (metal/asphalt shingles), 32 windows
(29 1/1 double-hung, 3 casement), four doors, two chimneys (exterior
random fieldstone flat cap + interior brick flat cap), minimal trim.
Woodshed nearby is not contributing-modelled.
Match: named candidate fd32b8c2 v2 'Murie Residence' (OSM+Microsoft
ML, 253.2 m2, height 4.45 m, 0.4 m from NRHP point, name-sim 1.00);
outline extents in frame 16.45x20.14 m vs documented 13.72x19.81 m
(eaves/inset porch), T plan with south wing + west porch strip tracks
outline. footprintProblem: one-of-several (studio unmodelled).
Frame u NE along main block (ANG 32), v NW; origin ring vertex-mean.
Stages 1 T massing/intersecting gables/inset porch, 2 openings/
chimneys, 3 log coursing/materials. Stage 5 fix (judge mean 2.70,
held one-of-several): natural-tan dressed log + weathered roofs,
32 modelled 1/1 windows (documented count; per-elevation placement
not documented, rhythm only) + 4 doors, legible inset porch and
intersecting-gable ridge/eave lines, fieldstone + brick flat-cap
chimneys. Studio still unmodelled -- no footprint in FOOTPRINTS,
none invented; resource remains partial/held. candidate == stage-5."""
FOOTPRINTS=[{'gersId': 'fd32b8c2-b905-4afe-bead-4bf06a4f95a7', 'version': 2, 'outline': [[-110.7276706, 43.6498499], [-110.7276314, 43.6498045], [-110.7275684, 43.649833], [-110.7276105, 43.6498811], [-110.7275212, 43.649922], [-110.727613, 43.6500275], [-110.72777, 43.6499556], [-110.7277059, 43.6498829], [-110.7277219, 43.6498753], [-110.7276913, 43.6498401], [-110.7276706, 43.6498499]]}]
REF="90000616"; NAME='Murie Residence'
GERS="fd32b8c2-b905-4afe-bead-4bf06a4f95a7"
ANCHOR=(-110.7276504, 43.6498872)
WKB="0103000000010000000b000000af50b52792ae5bc089e711482ed34540bca24a8391ae5bc096253acb2cd3454098e60c7b90ae5bc0486e4dba2dd345407a6ea12b91ae5bc0ee64cb4d2fd34540634914b58fae5bc0b779e3a430d345403fc91d3691ae5bc01500e31934d34540a3409fc893ae5bc010edbebe31d34540cd66c4bb92ae5bc065dde45c2fd345405045e0fe92ae5bc035fd231d2fd345405cc5877e92ae5bc08f90dcf52dd34540af50b52792ae5bc089e711482ed34540"
ANG=32; EAVE=3.0; TOTAL=4.8
WALL=[0.78,0.62,0.42,1]; ROOF=[0.52,0.50,0.46,1]; ACCENT=[0.31,0.37,0.39,1]; TEXTURE="clapboard"  # horizontal log coursing
NOTE="Documented T-plan 45x65 ft, one story, intersecting gables, inset porch; footprint height 4.45 m, ridge est 4.8 m; studio unmodelled (see README)."

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: main block, south T wing, intersecting gables, inset
    # porch strip on west side under shed roof on posts.
    s.prism([(-4.0,-2.2),(10.7,-2.2),(10.7,11.4),(-4.0,11.4)],0,EAVE,mat="wall")
    s.roof_gable(-4.0,10.7,-2.2,11.4,EAVE,TOTAL,axis="u",over=0.45)
    s.prism([(-3.5,-8.5),(2.4,-8.5),(2.4,-2.2),(-3.5,-2.2)],0,2.85,mat="wall")
    s.roof_gable(-3.5,2.4,-8.5,-1.2,2.85,4.45,axis="v",over=0.45)
    s.box(-5.9,-4.0,-3.0,2.4,0,0.2,"wall")  # inset porch deck
    s.roof_shed_u(-5.9,-4.0,-3.0,2.4,2.35,2.92,over=0.2)
    s.box(-5.95,-5.8,-3.0,2.4,2.2,2.38,"wall")  # porch header beam
    for v in (-2.85,-1.05,0.75,2.25): s.column(-5.75,v,0.2,2.35,r=0.14,mat="wall")
    # Stage 2: 1/1 windows around all elevations (32 documented; rhythm
    # modelled), four doors, fieldstone exterior + brick chimneys.
    # 32 windows modelled (29 1/1 + 3 casement documented; rhythm only)
    for u in (-3.0,-0.8,1.4,3.6,5.8): winN11(s,u,11.4,0.9,1.0,2.4)
    for u in (4.5,6.2,7.9,9.6): winS11(s,u,-2.2,0.9,1.0,2.4)
    for v in (0.5,2.5,4.5,6.5,8.5,10.5): winE11(s,10.7,v,0.9,1.0,2.4)
    for v in (3.5,5.5,7.5,9.5,10.9): winW11(s,-4.0,v,0.9,1.0,2.4)
    for v in (-1.9,1.1): winW11(s,-4.0,v,0.85,1.05,2.35)  # porch back wall
    for v in (-7.0,-5.0,-3.0): winW11(s,-3.5,v,0.85,1.0,2.35); winE11(s,2.4,v,0.85,1.0,2.35)
    for u in (-2.4,-0.7): winS11(s,u,-8.5,0.85,1.0,2.35)
    winN11(s,9.9,11.4,0.65,1.5,2.35); winS11(s,3.2,-2.2,0.65,1.5,2.35)  # casements
    winE11(s,2.4,-7.9,0.6,1.5,2.3)
    winS(s,1.3,-8.5,0.95,0.05,2.3,"door")
    winW(s,-4.0,-0.4,1.0,0.05,2.3,"door")   # inset-porch entry
    winN(s,8.6,11.4,1.0,0.05,2.3,"door"); winE(s,10.7,-1.2,1.0,0.05,2.3,"door")
    # Exterior random-fieldstone chimney, flat cap (pale stone + courses)
    s.box(10.55,11.55,6.0,7.0,0,5.45,"trim")
    for hh in (0.8,1.6,2.4,3.2,4.0,4.8):
        s.box(11.55,11.62,6.05,6.95,hh,hh+0.09,"roof")
        s.box(10.6,11.5,5.93,6.0,hh+0.35,hh+0.44,"roof")
    s.box(10.45,11.65,5.9,7.1,5.45,5.62,"trim")  # flat cap
    # Interior brick chimney, flat cap
    s.box(0.2,0.8,4.3,4.9,3.4,5.5,"wall")
    for hh in (4.5,4.95): s.box(0.16,0.84,4.26,4.94,hh,hh+0.06,"roof")
    s.box(0.12,0.88,4.22,4.98,5.5,5.64,"trim")
    # Stage 3: log coursing, saddle-notch corners, porch rail, eave trim.
    log_courses(s,-4.0,10.7,-2.2,11.4,2.95)
    log_courses(s,-3.5,2.4,-8.5,-2.2,2.8)
    corner_logs(s,-4.0,10.7,-2.2,11.4,2.95)
    corner_logs(s,-3.5,2.4,-8.5,-2.2,2.8)
    s.box(-5.85,-5.72,-3.0,2.4,0.95,1.08,"wall")  # porch rail
    for v in (-2.85,-1.95,-1.05,-0.15,0.75,1.5,2.25):
        s.box(-5.84,-5.74,v-0.05,v+0.05,0.2,1.0,"wall")
    s.band(-4.0,10.7,-2.2,11.4,2.82,3.0,mat="wall",off=0.07)
    s.band(-3.5,2.4,-8.5,-2.2,2.68,2.85,mat="wall",off=0.07)
    # Ridge caps make the intersecting gables legible
    s.box(-4.2,10.9,4.48,4.72,4.72,4.88,"roof")
    s.box(-0.67,-0.43,-8.7,-1.0,4.37,4.53,"roof")
    return s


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
def winN(s,u,v,w,h0,h1,kind="rect"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
def winS(s,u,v,w,h0,h1,kind="rect"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
def winE(s,u,v,w,h0,h1,kind="rect"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
def winW(s,u,v,w,h0,h1,kind="rect"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
def win11(s,seg,w,h0,h1):  # 1/1 sash: meeting rail only, no vertical mullion
    s.B.rect(s.T(*seg[0]),s.T(*seg[1]),0.5,w,h0,h1,"accent",mullions=0)
def winN11(s,u,v,w,h0,h1): win11(s,((u+w/2,v),(u-w/2,v)),w,h0,h1)
def winS11(s,u,v,w,h0,h1): win11(s,((u-w/2,v),(u+w/2,v)),w,h0,h1)
def winE11(s,u,v,w,h0,h1): win11(s,((u,v-w/2),(u,v+w/2)),w,h0,h1)
def winW11(s,u,v,w,h0,h1): win11(s,((u,v+w/2),(u,v-w/2)),w,h0,h1)
def log_courses(s,u0,u1,v0,v1,h1,step=0.34):
    h=step
    while h<h1-0.1:
        s.band(u0,u1,v0,v1,h,h+0.045,mat="roof",off=0.035); h+=step
def corner_logs(s,u0,u1,v0,v1,h1):
    for u in (u0,u1):
        for v in (v0,v1):
            for k in range(int(h1/0.34)):
                hh=0.08+k*0.34; ext=0.22 if k%2 else 0.1
                s.box(u-ext,u+ext,v-0.13,v+0.13,hh,hh+0.2,"roof")
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprintProblem one-of-several partial (studio unmodelled, no footprint)"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
