#!/usr/bin/env python3
"""Huckleberry Mountain Fire Lookout, off US 89/287, Teton NF (83003365).
Evidence read/seen: NPS nomination Text (Description) + Photos fetched
2026-12-31 to shared Wyoming NPS cache (views north, northwest,
southwest, south; interior observation room). 15x17 ft, 20 ft high,
two-story log structure (1938, USFS/CCC): first-floor storage entered
west through board-and-batten door, no windows, dirt floor; upper
observation room reached by exterior log stair at NE corner, entered
east through wooden door with windows; double-hung/fixed 1/1 windows
in all four walls (200+ panes) with hinged wood shutters; wood-shingled
pyramid roof on exposed hand-hewn logs. Photos show a railed catwalk
deck on posts around the upper story.
Match: named candidate 641e6feb v1 'Huckleberry Mountain Fire Lookout'
(OSM, 36.1 m2, 31.6 m from NRHP point, name-sim 1.00); outline
6.22x5.75 m vs documented walls 5.18x4.57 m -- outline evidently
includes the catwalk, modelled to the outline with walls inset.
footprintProblem: too-big (catwalk included). Frame u east (ANG -1),
v north; origin footprint ring vertex-mean, never NRHP point.
Stages 1 massing/catwalk/pyramid roof, 2 openings/stair, 3 log
coursing/shutters/materials. Stage 5 fix (judge mean 3.20, held
too-big): discrete 1/1 windows in log upper walls with wood
shutters (less glass), fewer/thicker/darker log catwalk posts,
readable NE log stair, thin stovepipe, weathered-wood deck/trim.
candidate == stage-5, pending re-judge."""
FOOTPRINTS=[{'gersId': '641e6feb-c1eb-454e-8012-748a4accbd75', 'version': 1, 'outline': [[-110.5977714, 44.0827756], [-110.5978491, 44.0827766], [-110.5978504, 44.0827246], [-110.5977727, 44.0827236], [-110.5977714, 44.0827756]]}]
REF="83003365"; NAME='Huckleberry Mountain Fire Lookout'
GERS="641e6feb-c1eb-454e-8012-748a4accbd75"
ANCHOR=(-110.5978109, 44.0827501)
WKB="01030000000100000005000000fc5ef9e241a65bc011740f64980a46405b1cdf2843a65bc0e2ef726c980a4640a2f9522e43a65bc08fc93db8960a4640433c6de841a65bc0bf4ddaaf960a4640fc5ef9e241a65bc011740f64980a4640"
ANG=-1; EAVE=5.0; TOTAL=6.1
WALL=[0.40,0.30,0.20,1]; ROOF=[0.32,0.28,0.23,1]; ACCENT=[0.30,0.36,0.38,1]; TEXTURE="clapboard"  # horizontal log coursing
NOTE="Documented 15x17 ft, 20 ft high; walls inset in catwalk outline 6.22x5.75 m; eave 5.0 m, pyramid top 6.1 m (see README)."

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: lower log storage story, catwalk deck on posts, upper
    # observation story, wood-shingle pyramid roof.
    s.prism([(-2.59,-2.29),(2.59,-2.29),(2.59,2.29),(-2.59,2.29)],0,2.7,mat="wall")
    s.box(-3.11,3.11,-2.88,2.88,2.55,2.72,"wall")  # catwalk deck to outline, weathered wood
    for u in (-3.0,0,3.0):
        for v in (-2.78,2.78): s.column(u,v,0,2.55,r=0.15,mat="wall")
    for u in (-3.0,3.0): s.column(u,0,0,2.55,r=0.15,mat="wall")
    s.prism([(-2.59,-2.29),(2.59,-2.29),(2.59,2.29),(-2.59,2.29)],2.7,EAVE,mat="wall")
    s.pyramid(0,0,3.05,2.75,EAVE,TOTAL,mat="roof")
    s.cyl(-1.4,0.6,0.09,5.0,6.55,mat="accent"); s.cone(-1.4,0.6,0.17,6.5,6.68,mat="accent")  # thin stovepipe
    # Stage 2: catwalk rail; glazed observation walls all four sides;
    # west storage door (no lower windows); east upper door; NE stair.
    for v in (-2.82,2.82):
        s.box(-3.05,3.05,v-0.05,v+0.05,3.62,3.74,"wall")
        s.box(-3.05,3.05,v-0.04,v+0.04,3.14,3.22,"wall")
        for u in (-3.0,-2.0,-1.0,0,1.0,2.0,3.0):
            s.box(u-0.05,u+0.05,v-0.05,v+0.05,2.72,3.74,"wall")
    for u in (-3.05,3.05):
        s.box(u-0.05,u+0.05,-2.82,2.82,3.62,3.74,"wall")
        s.box(u-0.04,u+0.04,-2.82,2.82,3.14,3.22,"wall")
        for v in (-2.8,-1.4,0,1.4,2.8):
            s.box(u-0.05,u+0.05,v-0.05,v+0.05,2.72,3.74,"wall")
    for u in (-1.72,0,1.72):
        winN(s,u,2.29,1.05,3.35,4.55); winS(s,u,-2.29,1.05,3.35,4.55)
    for v in (-1.15,1.15):
        winW(s,-2.59,v,1.05,3.35,4.55)
    winE(s,2.59,-1.25,1.05,3.35,4.55)
    winE(s,2.59,1.25,0.95,2.72,4.3,"door")   # east upper entry
    winW(s,-2.59,0,1.05,0.05,2.15,"door")     # west storage entry
    # Exterior log stair at NE corner: flight up the east side to deck.
    for k in range(9):
        vv=-0.4+k*0.36; hh=0.28+k*0.27
        s.box(3.11,4.05,vv,vv+0.4,hh-0.13,hh,"wall")          # tread
        s.box(3.11,3.24,vv,vv+0.4,hh-0.42,hh-0.13,"roof")     # inner stringer
        s.box(3.92,4.05,vv,vv+0.4,hh-0.42,hh-0.13,"roof")     # outer stringer
        s.box(3.96,4.04,vv+0.14,vv+0.26,hh,hh+0.95,"wall") if k%3==0 else None  # handrail posts
        s.box(3.92,4.08,vv,vv+0.42,hh+0.88,hh+1.0,"wall")     # stepped handrail
    s.column(3.95,2.8,0,2.72,r=0.14,mat="wall"); s.column(3.95,-0.3,0,0.9,r=0.14,mat="wall")
    # Stage 3: log coursing + saddle-notch corner ends, hinged shutters
    # flanking upper windows, board-and-batten west door battens.
    log_courses(s,-2.59,2.59,-2.29,2.29,2.65)
    log_courses(s,-2.59,2.59,-2.29,2.29,4.95)  # upper log walls read between windows
    s.band(-2.59,2.59,-2.29,2.29,2.95,3.12,mat="wall",off=0.06)
    s.band(-2.59,2.59,-2.29,2.29,4.62,4.95,mat="wall",off=0.06)
    corner_logs(s,-2.59,2.59,-2.29,2.29,4.95)
    # Hinged wood shutters, open flat against log wall flanking windows
    for u in (-1.72,0,1.72):
        for du in (-0.82,0.82):
            s.box(u+du-0.24,u+du+0.24,2.29,2.38,3.35,4.55,"roof")
            s.box(u+du-0.24,u+du+0.24,-2.38,-2.29,3.35,4.55,"roof")
            for hh in (3.6,3.95,4.3):
                s.box(u+du-0.24,u+du+0.24,2.38,2.42,hh,hh+0.07,"roof")
                s.box(u+du-0.24,u+du+0.24,-2.42,-2.38,hh,hh+0.07,"roof")
    for v in (-1.15,1.15):
        for dv in (-0.82,0.82):
            s.box(-2.68,-2.59,v+dv-0.24,v+dv+0.24,3.35,4.55,"roof")
    for dv in (-0.62,0,0.62):
        s.box(-2.72,-2.6,dv-0.07,dv+0.07,0.05,2.15,"roof")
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
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprintProblem too-big (catwalk outline, walls inset)"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
