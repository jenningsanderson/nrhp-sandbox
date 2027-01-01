#!/usr/bin/env python3
"""Iowan's Hotel, 508 E. Railroad St. Essex (08001382). Evidence: 1906, 2-storey brick Colonial Revival hotel, basement half-storey above grade, rectangular main block with hipped asphalt roof, one-storey brick east wing and one-storey frame addition south of wing in the ell; cast-concrete water table and belt course; west facade five bays with slightly projecting centre gable rising above roofline, arched parapet flanked by brick columns, round blind window, double-door entrance with arched transom and arched stair window; 1/1 sash, some paired, large first-floor windows flanking entrance; south fireplace added 1950s replacing middle window. Photos: west front, north/south sides, rear with wing/addition/deck. Match: **Reassigned**: index match `d6cdc278` (72.9 m2 ML rectangle at NRHP point) rejected as one of a row of house-sized fragments west across Railroad St. Chosen `d1c83303` (ML, 659.7 m2, centroid ~54 m east of NRHP point): L-shaped outline east of Railroad St. at Burlington Ave. -- long west main block plus east wing with SE ell notch where the frame addition sits, matching nomination plan. **footprintProblem: none** (wing/addition are part of the listing); sculptor footprint-fit estimate 3.0/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd1c83303-fafb-4380-8459-6b55a7edf9fb', 'version': 4, 'outline': [[-95.306801, 40.836301], [-95.307074, 40.83631], [-95.307091, 40.836033], [-95.306903, 40.836026], [-95.306899, 40.836085], [-95.306815, 40.836082], [-95.306801, 40.836301]]},
]
import math, sys
from pathlib import Path
REF="08001382"; NAME="Iowan's Hotel"; GERS="d1c83303-fafb-4380-8459-6b55a7edf9fb"
ANG=0; EAVE=10.8; TOTAL=13.3
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.27, 0.26, 0.25, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-95.30693050, 40.83613950); CENTER=(-1.2, 3.1)
WKB="010300000001000000070000005358a9a0a2d357c0594e42e90b6b4440ecdcb419a7d357c0aca8c1340c6b444057790261a7d357c03ab01c21036b4440d6027b4ca4d357c0874d64e6026b4440350bb43ba4d357c08cd651d5046b444006bb61dba2d357c01b6327bc046b44405358a9a0a2d357c0594e42e90b6b4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-13.2,1.5,-12.4,18.6,0,EAVE)  # rectangular main block, west front
    s.roof_hip(-13.2,1.5,-12.4,18.6,EAVE,13.3,inset=6.8,over=0.45)  # hipped asphalt roof
    s.box(-14.55,-13.2,0.2,6.8,0,11.9,mat="wall")  # projecting centre gable bay, west (stage-5: deeper)
    s.box(-14.8,-13.0,0.0,7.0,11.9,12.55,mat="wall")  # arched parapet, stepped tiers
    s.box(-14.65,-13.15,0.9,6.1,12.55,13.05,mat="wall")
    s.box(-14.5,-13.3,2.0,5.0,13.05,13.35,mat="trim")  # parapet cap
    for v in (0.1,6.9):  # flanking brick columns/piers, full height
        s.box(-14.85,-13.1,v-0.5,v+0.5,0,13.15,mat="wall"); s.column(-14.72,v,0,12.6,r=0.4,mat="wall")
    s.walls(1.5,10.7,7.0,18.7,0,4.7)  # one-storey brick east wing
    s.roof_hip(1.5,10.7,7.0,18.7,4.7,6.1,inset=3.6,over=0.3)
    s.walls(1.5,9.5,-6.2,7.0,0,3.9)  # frame addition in the ell, south of wing
    s.roof_shed_u(1.5,9.7,-6.4,7.2,4.7,3.95,over=0.22)
    s.box(1.5,10.2,-9.6,-6.2,0,0.5,mat="trim")  # deck south of addition
def openings(s):
    W=((-13.2,18.6),(-13.2,-12.4)); N=((-13.2,18.6),(1.5,18.6))
    S=((1.5,-12.4),(-13.2,-12.4)); E=((1.5,-12.4),(1.5,18.6))
    C=((-14.55,6.8),(-14.55,0.2))
    s.win(C,0.5,2.15,0.15,3.2,kind="door")  # double doors at grade (stage-5: enlarged)
    s.win(C,0.5,2.15,3.3,4.65,kind="arch")  # arched transom
    s.win(C,0.5,1.55,5.4,7.9,kind="arch")  # arched stair window between floors
    s.win(C,0.5,1.05,8.6,10.5); s.win(C,0.5,1.35,10.85,12.2,kind="disc")  # sash + round blind window
    s.steps(C,0.5,w=3.0,top=0.18,n=2)
    for v in (-9.2,-4.6,10.8,15.4):  # west bays flanking centre: paired 1/1 sash (stage-5)
        for dv in (-0.58,0.58):
            t=(18.6-(v+dv))/31.0
            s.win(W,t,0.92,2.2,5.6); s.win(W,t,0.88,7.0,9.9)
        s.win(W,(18.6-v)/31.0,1.05,0.45,1.7)
    for u in (-11.4,-8.4,-5.4,-2.4):  # north facade densified, regular rhythm (stage-5)
        for du in (-0.5,0.5):
            t=(u+du+13.2)/14.7; s.win(N,t,0.85,2.2,5.6); s.win(N,t,0.85,7.0,9.9)
        s.win(N,(u+13.2)/14.7,0.95,0.45,1.7)
    s.win(N,(0.4+13.2)/14.7,1.05,0.1,2.1,kind="door")  # basement entrance, not original
    for u in (-11.4,-8.4,-2.4,0.2):  # south densified (fireplace keeps middle bay)
        for du in (-0.5,0.5):
            t=(1.5-(u+du))/14.7; s.win(S,t,0.85,2.2,5.6); s.win(S,t,0.85,7.0,9.9)
    s.box(-6.9,-5.5,-13.05,-12.4,0,4.6,mat="wall")  # 1950s fireplace replacing middle south window
    for v in (-10.8,-8.2):  # exposed east main wall south of ell only (stage-5)
        t=(v+12.4)/31.0; s.win(E,t,1.15,2.4,5.6); s.win(E,t,1.15,7.0,9.9); s.win(E,t,0.95,0.45,1.7)
    for v in (9.5,13.0,16.5):
        s.win(((10.7,7.0),(10.7,18.7)),(v-7.0)/11.7,1.15,1.3,3.7)
    for v in (-3.5,0.5,4.5):
        s.win(((9.5,-6.2),(9.5,7.0)),(v+6.2)/13.2,1.05,1.2,3.2)
def refinement(s):
    s.band(-13.2,1.5,-12.4,18.6,0,1.95,mat="trim",off=0.1)  # half-storey basement / water table
    s.band(-13.2,1.5,-12.4,18.6,1.95,2.2,off=0.13)  # cast concrete water table
    s.band(-13.2,1.5,-12.4,18.6,6.15,6.45,off=0.12)  # cast concrete belt course
    s.band(-13.2,1.5,-12.4,18.6,EAVE-0.3,EAVE,off=0.14)
    s.band(1.5,10.7,7.0,18.7,4.45,4.7,off=0.1)  # brick east wing cornice
    s.band(1.5,10.7,7.0,18.7,0,1.2,mat="trim",off=0.09)
    for h in (0.7,1.3,1.9,2.5,3.1,3.7):  # frame addition: horizontal siding lines vs brick wing (stage-5)
        s.seg((9.5,-6.2),(9.5,7.0),h,h+0.1,mat="trim",off=0.07)
        s.seg((9.5,-6.2),(1.5,-6.2),h,h+0.1,mat="trim",off=0.07)
    s.rail(((10.1,-9.5),(10.1,-6.3)),0.5,1.35,n=7)  # deck rail
    s.chimney(-6.0,12.0,11.6,13.9,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (paired sash, west centre/parapet/entrance, frame-vs-brick) held pending re-judge; ML outline merges main block, east wing and frame addition -- split estimated; west bay spacing regularised over long main block.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
