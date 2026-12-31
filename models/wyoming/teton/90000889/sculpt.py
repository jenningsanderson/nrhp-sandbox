#!/usr/bin/env python3
"""Gap Puche Cabin, Gros Ventre River Road, Kelly vicinity (90000889).
Evidence read/seen: NPS nomination Section 7 + all five 1989 photos
(looking east/south/west/southeast/north) in the shared Wyoming NPS
cache. Single-room 17 ft (5.18 m) square round-log cabin, concrete
chinking, square-notched corners, saw-cut log ends, only door on the
north elevation (photos: door + boarded window on the north gable end,
boarded windows south gable and west eave side, all plain boarded with
milled-lumber framing, no glazing/transom visible), simple low gable
roof with exposed log ridgepole/purlins, tar paper over wood planks,
stove pipe through the roof at the southwest corner, low stacked-rock
foundation, concrete slab at the door. Outhouses/shed/corral are site
features, not modelled.
Match: candidate 5e20167a v1 named "Gap Puche Cabin" (OSM, 39.7 m2,
name-sim 1.00); outline 6.6x6.0 m against the documented 5.18 m square,
footprintProblem too-big. Stage-5 fix (independent stage-3 judge,
mean 2.70): rebuild at the documented square centred inside the
outline, plain boarded openings, 10 log courses with pale concrete
chinking, low rock base, shortened ridgepole/purlin ends, ridge turned
to run to the north gable door as in the photos. Anchor/footprintProblem
stay flagged unverified. Local frame u ENE / v NNW (north gable v+);
origin = footprint ring vertex-mean, never NRHP point.
No arguments; writes candidate.gltf beside itself. No generic
generator, no photo textures, no Mapillary. Held, pending re-judge."""
FOOTPRINTS=[{'gersId': '5e20167a-2965-405b-b8d5-3d0c93b5ec8e', 'version': 1, 'outline': [[-110.4551566, 43.6091246], [-110.455233, 43.6091047], [-110.4552076, 43.6090536], [-110.4551312, 43.6090736], [-110.4551566, 43.6091246]]}]
import math, sys
from pathlib import Path
REF="90000889"; NAME="Gap Puche Cabin"
GERS="5e20167a-2965-405b-b8d5-3d0c93b5ec8e"
ANG=19.6; EAVE=2.62; TOTAL=3.9
WALL=[0.46,0.35,0.24,1]; ROOF=[0.23,0.21,0.19,1]; ACCENT=[0.38,0.31,0.24,1]; TEXTURE="clapboard"
ANCHOR=(-110.4551821, 43.6090891)
WKB="01030000000100000005000000bfe32549219d5bc034187ecbf7cd4540d7c39789229d5bc0822b8f24f7cd454000b90e1f229d5bc06bc1e677f5cd4540e9d89cde209d5bc0b26dac1ff6cd4540bfe32549219d5bc034187ecbf7cd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
H=2.59  # half of documented 17 ft (5.18 m) square, inside the outline

def boarded(s,p,q,h0,h1):
    """Plain boarded opening: milled-lumber frame, pale boards, ledges.
    No glazing, no transom (1989 photos). p-q is the opening width."""
    s.seg(p,q,h0-0.07,h1+0.07,mat="accent",off=0.045)
    s.seg(p,q,h0,h1,mat="trim",off=0.075)
    for t in (0.25,0.5,0.75):  # vertical board joints
        u=p[0]+(q[0]-p[0])*t; v=p[1]+(q[1]-p[1])*t
        du=(q[0]-p[0]); dv=(q[1]-p[1]); L=math.hypot(du,dv) or 1
        a=(u-du/L*0.025,v-dv/L*0.025); b=(u+du/L*0.025,v+dv/L*0.025)
        s.seg(a,b,h0,h1,mat="accent",off=0.095)
    for hm in (h0+0.18,(h0+h1)/2,h1-0.25):  # horizontal ledges
        s.seg(p,q,hm,hm+0.07,mat="accent",off=0.095)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.3)
    s.B.c=s.T(0,0)
    # Low stacked-rock foundation (dark rock, one low course band) and
    # the documented square log walls centred inside the too-big outline.
    s.box(-H-0.10,H+0.10,-H-0.10,H+0.10,0,0.20,"roof")
    s.band(-H-0.10,H+0.10,-H-0.10,H+0.10,0.08,0.13,mat="trim",off=0.03)
    s.walls(-H,H,-H,H,0.20,EAVE)
    # Simple low-pitch gable, wide eaves, ridge to the north gable door.
    s.roof_gable(-H,H,-H,H,EAVE,TOTAL,axis="v",over=0.55)
    # 10 round-log courses: pale concrete chinking bands between courses.
    for k in range(1,10):
        h=0.20+(EAVE-0.20)*k/10
        s.band(-H,H,-H,H,h-0.035,h+0.035,mat="trim",off=0.035)
    # Square-notched corner log ends, modest projection, alternating.
    for u in (-H,H):
        for v in (-H,H):
            for k in range(10):
                h=0.20+(EAVE-0.20)*k/10
                if k%2==0:
                    s.box(u-0.20,u+0.20,v-0.13,v+0.13,h+0.02,h+0.20,"wall")
                else:
                    s.box(u-0.13,u+0.13,v-0.20,v+0.20,h+0.02,h+0.20,"wall")
    # North gable: only door (boarded, concrete slab) + boarded window.
    boarded(s,(0.72,H),(1.68,H),0.20,2.18)
    s.box(0.45,1.95,H,H+1.05,0,0.13,"trim")
    boarded(s,(-1.85,H),(-0.75,H),1.02,2.08)
    # South gable and west eave-side boarded windows; east side blank.
    boarded(s,(-0.55,-H),(0.55,-H),1.02,2.08)
    boarded(s,(-H,-0.55),(-H,0.55),1.02,2.08)
    # Exposed ridgepole/purlin ends, modest projection past the gables.
    for v in (-H-0.28,H+0.28):
        s.box(-0.10,0.10,v-0.24,v+0.24,TOTAL-0.20,TOTAL-0.02,"wall")
        for u in (-1.55,1.55):
            s.box(u-0.09,u+0.09,v-0.22,v+0.22,3.02,3.20,"wall")
    # Stove pipe through the roof at the southwest corner.
    s.cyl(-2.0,-2.0,0.09,3.05,4.35,mat="roof",seg=8)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 17 ft (5.18 m) square single-room log cabin rebuilt inside the too-big 6.6x6.0 m named outline (footprintProblem too-big, anchor unverified); eave 2.62 m, ridge 3.9 m estimated from photos; stage-5 fix, pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                "heldReason":"pending-rejudge after stage-5 fix; footprintProblem too-big, documented square inside named outline; anchor unverified"}))
