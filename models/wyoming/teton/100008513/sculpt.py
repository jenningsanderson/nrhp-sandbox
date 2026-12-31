#!/usr/bin/env python3
"""Weston, Henry and Estella, House, 165 East Broadway, Jackson
(100008513).
Evidence read/seen: NPS nomination Text/Photos are not digitized
(pdfhost returned a placeholder image 2026-12-31, not cached as a
PDF). Substitute sources read: Teton Trust for Historic Places,
"The Weston House, currently Healthy Being Juicery" (built 1936, log
cabin, white trim added by c.1950, garage later), Clio entry and
Clear Creek Group (one-story log cabin, porch, expansive yard).
Match decision: top candidate 4feba163 (134.4 m2 rectangle west) is
REJECTED as the neighbouring cabin in the Van Vleck/Weston/Stewart
row; the second candidate 7299fbcc v2 is Overture-named "Healthy
Being Cafe and Juicery" (181.1 m2, 13.5 m from the NRHP point) and
every substitute source identifies the Weston House as the Healthy
Being building at 165 E. Broadway, so name/address/occupant converge
on 7299fbcc. footprintProblem: none (single allowed value).
Local frame u=east, v=north, front south to Broadway; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf and
rounds/stage-5.gltf (rounds/stage-1..3 preserved). No generic
generator, no photo textures, no Mapillary (panoramas >200 m away).
Stage 5 (judge mean 2.80): evidence remains weak (no digitized
nomination, no usable photo in cache), so massing/openings/porch
are NOT changed or invented; only the documented white trim
(by c.1950) is strengthened around openings/eaves/porch.
Held pending re-judge."""
FOOTPRINTS=[{'gersId': '7299fbcc-9faf-46e1-8231-3421460123af', 'version': 2, 'outline': [[-110.7591729, 43.4798727], [-110.7593151, 43.4798746], [-110.7593151, 43.4798299], [-110.7593151, 43.4797929], [-110.7591032, 43.4797929], [-110.7591005, 43.4799136], [-110.7591729, 43.4799136], [-110.7591729, 43.4798727]]}]
import sys
from pathlib import Path
REF="100008513"; NAME="Weston, Henry and Estella, House"
GERS="7299fbcc-9faf-46e1-8231-3421460123af"
ANG=0; EAVE=3.1; TOTAL=5.6
WALL=[0.45, 0.32, 0.21, 1]; ROOF=[0.32, 0.27, 0.24, 1]; ACCENT=[0.18, 0.22, 0.26, 1]
TEXTURE="clapboard"
ANCHOR=(-110.75921354285713, 43.47985574285714)
WKB="010300000001000000080000009b60ee4996b05bc0225ff8776cbd4540f9765c9e98b05bc02e97e8876cbd4540f9765c9e98b05bc04c12f0106bbd4540f9765c9e98b05bc02f2d8fda69bd45407e92962595b05bc02f2d8fda69bd45402578431a95b05bc0ec7310cf6dbd45409b60ee4996b05bc0ec7310cf6dbd45409b60ee4996b05bc0225ff8776cbd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=(0.0,-0.5)
    def winx(y,x,w,h0,h1,kind="rect"):
        s.win(((x-w/2-0.7,y),(x+w/2+0.7,y)),0.5,w,h0,h1,kind)
    def winy(x,y,w,h0,h1,kind="rect"):
        s.win(((x,y-w/2-0.7),(x,y+w/2+0.7)),0.5,w,h0,h1,kind)
    # Stage 1 massing: main one-story log cabin (south strip of the
    # outline) with gable roof ridge east-west, lower rear (north-east)
    # addition under its own gable, front porch under the main eave.
    MAIN=(-8.2,8.9,-6.95,1.95)
    REAR=(3.3,9.05,1.95,6.35)
    for (u0,u1,v0,v1) in (MAIN,REAR):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(*MAIN,EAVE,5.6,axis="u",over=0.5)
    s.roof_gable(*REAR,2.85,4.7,axis="v",over=0.4)
    s.box(-6.4,2.4,-8.35,-6.95,0,0.32,"trim")          # porch deck
    s.roof_shed_v(-6.6,2.6,-8.55,-6.8,2.75,3.25,over=0.15)  # porch roof
    s.chimney(5.6,-2.4,4.6,6.35,w=0.8,mat="accent")
    # Stage 2 openings/features: south front door on the porch,
    # flanking paired windows with white trim (by c.1950), east/west
    # gable-end windows, rear windows and door, porch posts.
    winx(MAIN[2],-2.0,1.15,0.32,2.5,"door")
    for x in (-5.6,1.6,5.4): winx(MAIN[2],x,1.7,0.95,2.55)
    winy(MAIN[0],-2.5,1.4,0.95,2.55); winy(MAIN[0],-2.5,1.0,3.7,4.8)
    winy(MAIN[1],-2.5,1.4,0.95,2.55)
    for x in (-5.5,-1.0,1.8): winx(MAIN[3],x,1.35,1.0,2.5)
    winx(REAR[3],6.2,1.35,1.0,2.45)
    winy(REAR[1],4.1,1.2,1.0,2.45)
    winy(REAR[0],4.1,1.05,0.15,2.4,"door")
    for x in (-6.2,-2.0,2.2): s.column(x,-8.15,0.32,2.78,r=0.11,mat="trim")
    s.steps(((-3.4,-8.35),(-0.6,-8.35)),0.5,w=2.0,top=0.32,n=2)
    # Stage 3 materials/refinement: log-course bands (clapboard
    # texture carries the log colour), white-trim eave/foundation
    # bands, porch rail, gable purlin ends.
    for (u0,u1,v0,v1) in (MAIN,REAR):
        s.band(u0,u1,v0,v1,0,0.45,mat="trim",off=0.08)
        for k in range(1,6):
            s.band(u0,u1,v0,v1,0.5*k+0.2,0.5*k+0.28,mat="accent",off=0.03)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.28,EAVE,mat="trim",off=0.14)
    s.rail(((-6.3,-8.25),(2.3,-8.25)),0.32,1.15,n=11)
    for y in (-5.4,-3.9,-2.4,-0.9,0.6):
        s.box(MAIN[0]-0.6,MAIN[0]+0.05,y-0.1,y+0.1,3.55,3.75,"accent")
        s.box(MAIN[1]-0.05,MAIN[1]+0.6,y-0.1,y+0.1,3.55,3.75,"accent")

    # Stage-5: documented white trim only -- pale surrounds on the
    # south/east/west openings, porch fascia; no new openings, no
    # porch/massing change (evidence weak, do not invent).
    def frame_x(y,x,w,h0,h1,sgn=-1):
        s.box(x-w/2-0.14,x-w/2,y+sgn*0.10,y+0.02,h0-0.08,h1+0.10,"trim")
        s.box(x+w/2,x+w/2+0.14,y+sgn*0.10,y+0.02,h0-0.08,h1+0.10,"trim")
        s.box(x-w/2-0.14,x+w/2+0.14,y+sgn*0.10,y+0.02,h1,h1+0.14,"trim")
        s.box(x-w/2-0.14,x+w/2+0.14,y+sgn*0.12,y+0.02,h0-0.14,h0,"trim")
    def frame_y(x,y,w,h0,h1,sgn):
        s.box(x-0.02,x+sgn*0.10,y-w/2-0.14,y-w/2,h0-0.08,h1+0.10,"trim")
        s.box(x-0.02,x+sgn*0.10,y+w/2,y+w/2+0.14,h0-0.08,h1+0.10,"trim")
        s.box(x-0.02,x+sgn*0.10,y-w/2-0.14,y+w/2+0.14,h1,h1+0.14,"trim")
    frame_x(MAIN[2],-2.0,1.15,0.32,2.5)
    for x in (-5.6,1.6,5.4): frame_x(MAIN[2],x,1.7,0.95,2.55)
    frame_y(MAIN[0],-2.5,1.4,0.95,2.55,-1)
    frame_y(MAIN[1],-2.5,1.4,0.95,2.55,1)
    s.box(-6.6,2.6,-8.62,-8.42,2.62,2.82,"trim")   # porch fascia
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.14,EAVE,mat="trim",off=0.16)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story 1936 log cabin (Healthy Being Juicery); eave 3.1 m, ridge 5.6 m photo-estimated; stage 5 white-trim only, evidence weak; pending re-judge (stage-3 mean 2.80).", photo_credit="Teton Trust for Historic Places (substitute; NPS nomination not digitized)")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
