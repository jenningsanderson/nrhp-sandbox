#!/usr/bin/env python3
"""String Lake Comfort Station, off Teton Park Rd at String Lake (90000617).
Evidence read/seen: NPS nomination Section 7 + Photo STR-1 front 3/4
looking northeast, fetched 2026-12-31. Small one-story Rustic log
building, gabled roof, very high window placement for light/privacy,
log construction, board-and-batten doors, rough-cut millwaste trim,
minimal decoration, brown-stained walls, green wood shingles, concrete
foundation; 1934-39 NPS standard plan, almost identical to Jenny Lake
comfort stations; moved early 1960s to present String Lake picnic
ground; no associated contributing outbuildings.
Match scrutinized: candidate 4b1b9b6f v1 named 'Strong Lake Comfort
Station' (OSM, 54.3 m2, 25.2 m from NRHP point, name-sim 0.96) --
'Strong' is an OSM name typo for String Lake: it is the only comfort
station candidate at String Lake, outline 5.84x9.26 m fits the photo
steep-gable log form; unnamed 33.3 m candidate is smaller/secondary.
Identity defensible on name-typo + place + form convergence.
footprintProblem: none (name typo noted). Frame u across gable
(ANG 13.6), v along ridge; origin ring vertex-mean, never NRHP point.
Stages 1 massing/steep gable, 2 high windows/doors, 3 log coursing/
millwaste trim/green shingles. candidate == stage-3. Pending judge."""
FOOTPRINTS=[{'gersId': '4b1b9b6f-17f3-4b14-ba98-a56ef242c524', 'version': 1, 'outline': [[-110.7302741, 43.788762], [-110.7303016, 43.7888433], [-110.7303718, 43.788831], [-110.7303443, 43.7887497], [-110.7302741, 43.788762]]}]
REF="90000617"; NAME='String Lake Comfort Station'
GERS="4b1b9b6f-17f3-4b14-ba98-a56ef242c524"
ANCHOR=(-110.730323, 43.7887965)
WKB="010300000001000000050000006a2794cfbcae5bc0ed293927f6e44540db0dec42bdae5bc0999537d1f8e44540ecba5c69beae5bc01689096af8e445407bd404f6bdae5bc06a1d0bc0f5e445406a2794cfbcae5bc0ed293927f6e44540"
ANG=13.6; EAVE=2.65; TOTAL=5.35
WALL=[0.35,0.25,0.17,1]; ROOF=[0.28,0.40,0.30,1]; ACCENT=[0.15,0.18,0.20,1]; TEXTURE="clapboard"  # horizontal log coursing
NOTE="One-story Rustic log comfort station, steep green wood-shingle gable, very high windows; outline 5.84x9.26 m; ridge est 5.35 m from photo (see README)."

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: log block to outline, steep gable ridge along v.
    s.box(-2.95,2.95,-4.68,4.68,0,0.3,"trim")
    s.prism([(-2.88,-4.6),(2.88,-4.6),(2.88,4.6),(-2.88,4.6)],0.28,EAVE,mat="wall")
    s.roof_gable(-2.88,2.88,-4.6,4.6,EAVE,TOTAL,axis="v",over=0.5)
    if stage<2: return s
    # Stage 2: very high windows on long sides + gable ends, board-and-
    # batten doors at both gable ends (comfort-station entries).
    for v in (-3.2,-1.1,1.1,3.2):
        winE(s,2.88,v,1.15,1.95,2.55); winW(s,-2.88,v,1.15,1.95,2.55)
    for sgn,fn in ((1,winN),(-1,winS)):
        fn(s,-1.25,sgn*4.6,1.0,2.9,3.7); fn(s,1.25,sgn*4.6,1.0,2.9,3.7)
        fn(s,0,sgn*4.6,1.0,0.3,2.35,"door")
    s.steps(((-0.8,4.6),(0.8,4.6)),0.5,w=1.4,top=0.3,n=2)
    s.steps(((0.8,-4.6),(-0.8,-4.6)),0.5,w=1.4,top=0.3,n=2)
    if stage<3: return s
    # Stage 3: log coursing, saddle-notch corners, millwaste trim bands,
    # door battens, exposed purlin ends under gable overhangs.
    log_courses(s,-2.88,2.88,-4.6,4.6,2.6)
    corner_logs(s,-2.88,2.88,-4.6,4.6,2.6)
    s.band(-2.88,2.88,-4.6,4.6,2.45,2.65,mat="trim",off=0.08)
    for sgn in (1,-1):
        for du in (-0.34,0,0.34):
            s.box(du-0.06,du+0.06,sgn*4.6,sgn*4.72,0.3,2.35,"trim")
        for u in (-1.8,0,1.8):
            hh=4.55-abs(u)*0.55
            s.box(u-0.09,u+0.09,sgn*4.6,sgn*5.15,hh,hh+0.18,"trim")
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
        s.band(u0,u1,v0,v1,h,h+0.045,mat="trim",off=0.035); h+=step
def corner_logs(s,u0,u1,v0,v1,h1):
    for u in (u0,u1):
        for v in (v0,v1):
            for k in range(int(h1/0.34)):
                hh=0.08+k*0.34; ext=0.22 if k%2 else 0.1
                s.box(u-ext,u+ext,v-0.13,v+0.13,hh,hh+0.2,"trim")
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
