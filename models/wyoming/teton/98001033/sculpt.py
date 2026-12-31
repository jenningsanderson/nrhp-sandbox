#!/usr/bin/env python3
"""Jenny Lake CCC Camp NP-4, 1/4 mi S of Jenny Lake, W side of
Cottonwood Cr, Moose (98001033) -- two contributing buildings:
Messhall #69 (elongated L-plan, cross-gable) and Bathhouse #70
(rectangular), both 1935, board-and-batten dark brown, standing-seam
metal gable roofs.
Evidence read/seen: NPS nomination Section 7 + continuation sheets +
Photos fetched cache-first to shared Wyoming NPS cache 2026-12-31
(bathhouse views to N/W/S/E, messhall views to NW/E/SW, interiors).
Bathhouse #70 (modelled): one-storey pole/wood-frame rectangle on a
concrete-wall foundation, 12-in boards with 2.5-in battens stained
dark brown, standing-seam metal gable roof with partially enclosed
eaves (fascia, no soffit); six-light wood windows with narrow 2.5-in
butt-joint trim, once side-hinged casements. West elevation S to N:
two six-light windows, double door of two five-panel doors (sealed),
a pair of six-light windows, two six-light windows. North: five-panel
door offset west flanked east by two six-light windows. East:
five-panel door sharply offset north, three six-light windows, double
five-panel doors, a six-light window. South: two six-light windows,
hollow-core door just off centre with concrete stoop, a third window.
Messhall #69 (L-plan, ribbon casements, tall metal chimney) is the
large L footprint southeast inside the nomination boundary and is
UNMODELLED here.
Match: top candidate 383ef1ad v2 (1.4 m from NRHP point, 95.5 m2,
6.9x13.7 m rectangle, OSM+Microsoft ML, height 2.85 m) sits inside
the nomination UTM boundary with the L-shaped messhall footprint
afd7746d; the parallel rectangle ee76e9ba west is OUTSIDE that
boundary and rejected. 383ef1ad is therefore Bathhouse #70;
footprintProblem: one-of-several. Local frame u to the SSE along the
long axis (ANG -70), v to the ENE = east elevation; north gable at
u=-6.85, south gable at u=+6.85; origin = footprint ring
vertex-mean, never the NRHP point.
Stage-5 fix (judge 3.10, one-of-several): invented pale bands and
blue/transom doors removed (dark five-panel doors, narrow dark
trim), six-light grids restored, standing-seam roof relief,
vertical board-and-batten read, concrete-grey foundation/stoop.
Messhall #69 still unmodelled (no footprint invented here;
FOOTPRINTS/anchor unchanged). No arguments; candidate =
rounds/stage-5.gltf. Pending re-judge."""
FOOTPRINTS=[{'gersId': '383ef1ad-6b42-4eb7-882f-fbf7f4fbaf66', 'version': 2, 'outline': [[-110.7252839, 43.7495611], [-110.7253644, 43.7495403], [-110.7253065, 43.7494233], [-110.725226, 43.7494442], [-110.7252839, 43.7495611]]}]
import sys
from pathlib import Path
REF="98001033"; NAME="Jenny Lake CCC Camp NP-4"
GERS="383ef1ad-6b42-4eb7-882f-fbf7f4fbaf66"
ANG=-70; EAVE=3.0; TOTAL=5.7
WALL=[0.32, 0.22, 0.14, 1]; ROOF=[0.52, 0.54, 0.55, 1]; ACCENT=[0.09, 0.12, 0.15, 1]  # dark glass only
TEXTURE="clapboard"
ANCHOR=[-110.7252952, 43.7494922]
WKB="010300000001000000050000002eb4290d6bae5bc0496d3d9ef1df4540b1ebcd5e6cae5bc05bc4c1eff0df4540e144f46b6bae5bc0212e4a1aeddf45405f0d501a6aae5bc0a4969cc9eddf45402eb4290d6bae5bc0496d3d9ef1df4540"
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
    # Massing: concrete-wall foundation, board-and-batten
    # rectangle 13.7 x 6.9 m to the outline, steep standing-seam
    # metal gable roof with fascia (partially enclosed eaves).
    s.box(-6.95,6.95,-3.55,3.55,0,0.45,"roof")  # concrete-wall foundation
    s.prism([(-6.85,-3.45),(6.85,-3.45),(6.85,3.45),(-6.85,3.45)],0.35,EAVE,mat="wall")
    s.roof_gable(-6.85,6.85,-3.45,3.45,EAVE,TOTAL,axis="u",over=0.45)
    # Openings per Section 7: six-light windows (2x3), dark
    # five-panel doors, narrow dark trim only at openings.
    for u in (5.6,4.1,-3.6,-5.3,-1.55,-0.55):
        pane_v(s,u,-3.45,0.85,1.25,2.35,cols=2,rows=3,frame="wall")
    door_v(s,1.6,-3.45,1.8,0.4,2.5,mat="wall",frame="wall",double=True)  # sealed double, W
    door_v(s,-5.9,3.45,1.0,0.4,2.5,mat="wall",frame="wall")
    for u in (-4.2,-2.6,-1.0,5.6):
        pane_v(s,u,3.45,0.85,1.25,2.35,cols=2,rows=3,frame="wall")
    door_v(s,2.6,3.45,1.8,0.4,2.5,mat="wall",frame="wall",double=True)
    door_u(s,-6.85,-1.9,1.0,0.4,2.5,mat="wall",frame="wall",sgn=-1)
    for v in (0.2,1.9):
        pane_u(s,-6.85,v,0.85,1.25,2.35,cols=2,rows=3,frame="wall",sgn=-1)
    for v in (-2.2,-0.9,2.2):
        pane_u(s,6.85,v,0.85,1.25,2.35,cols=2,rows=3,frame="wall",sgn=1)
    door_u(s,6.85,0.7,1.0,0.4,2.5,mat="wall",frame="wall",sgn=1)
    s.box(6.85,7.7,0.05,1.35,0,0.32,"roof")             # concrete stoop
    # Materials: vertical board-and-batten strips on all
    # elevations and gables, ridge cap, dark fascia, standing seams.
    # No pale horizontal bands; trim narrow/local to openings.
    for i,u in enumerate([x*0.62-6.5 for x in range(22)]):  # 12-in boards + battens
        for v in (-3.5,3.5):
            s.box(u-0.28,u+0.28,v-0.04,v+0.04,0.4,EAVE,"wall")
            s.box(u+0.24,u+0.36,v-0.07,v+0.07,0.4,EAVE,"roof")  # batten relief
    for i,v in enumerate([x*0.62-3.1 for x in range(11)]):
        for u in (-6.9,6.9):
            top=max(EAVE+0.05,5.55-abs(v)*0.72)
            s.box(u-0.04,u+0.04,v-0.28,v+0.28,0.4,top,"wall")
            s.box(u-0.07,u+0.07,v+0.24,v+0.36,0.4,top,"roof")
    s.box(-7.25,7.25,-0.14,0.14,TOTAL-0.06,TOTAL+0.08,"roof")  # ridge cap
    s.band(-6.85,6.85,-3.45,3.45,EAVE-0.22,EAVE,mat="wall",off=0.1)  # dark fascia, no soffit
    for u in [x*0.62-6.5 for x in range(22)]:           # standing seams, continuous strips
        for sgn in (-1,1):
            s.B.roof_quad("wall",(s.T(u-0.035,sgn*3.92),EAVE+0.02),(s.T(u+0.035,sgn*3.92),EAVE+0.02),
                          (s.T(u+0.035,0),TOTAL+0.02),(s.T(u-0.035,0),TOTAL+0.02))
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5: CCC Bathhouse #70 (matched building of 2); eave 3.0 m, ridge 5.7 m; dark doors/six-light windows; messhall #69 unmodelled, pending re-judge (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
