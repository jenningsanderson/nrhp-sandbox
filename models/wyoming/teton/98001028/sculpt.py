#!/usr/bin/env python3
"""Double Diamond Dude Ranch Dining Hall (Climbers' Ranch Headquarters),
5 mi N of Moose, W side of Teton Park Rd and Cottonwood Cr (98001028).
Evidence read/seen: NPS nomination Section 7 + continuation sheet +
Photos fetched cache-first to shared Wyoming NPS cache 2026-12-31
(exteriors view to NW/SE/NE/SW, interiors). One-storey saddle-notched
log building on concrete piers, dark-brown stain, deep teal-green
6-in butt-joint door/window trim, quarter-pole chinking; U-shaped
footprint opening south, only a short gabled mudroom/entry centred in
the west elevation of the west wing disrupting it; intersecting gable
roof in new rolled roofing with exposed log purlins and eave braces;
large exterior fieldstone fireplace over a wide cut-limestone base,
chimney sharply offset west on the north elevation at the west-wing
junction. North: small four-light window east of chimney, large
2-by-2 sliding sash near the east wing. East: 4-by-4-by-4 and 6-by-6
sashes divided by protruding interior bearing-wall log ends. South of
east wing: plank door under the 3.5-ft gable extension, deck (1995);
2-by-2 sashes south of both wings. West mudroom flanked by 2-by-2
sashes, plank door north, 6-by-6 sash south.
Match scrutinised / REASSIGNED: supplied top candidate 0c26d67c
(202.4 m, unnamed 5.1x6.9 m rectangle) and the other small rectangles
are dude-ranch cabins, not a U-plan dining hall -- rejected. The
largest, most complex candidate 35034e1c v2 (232.6 m from the NRHP
point, 93.6 m2, Esri+Microsoft ML, height 2.72 m) at the centre-west
of the Climbers' Ranch cluster is the only footprint big/complex
enough for the hall; its plus/diamond ML outline (rotated ~42 deg)
does not trace the documented U, so identity is PROVISIONAL and
footprintProblem: unsure-match. The NRHP point and nomination UTM
both fall ~100-200 m south of the building cluster. Local frame u to
the NE (ANG 42, outline axis), v to the NW = north bar; U opens to
-v (south-east in plan, 'south' in the nomination's loose cardinal
labels); origin = footprint ring vertex-mean, never the NRHP point.
Stage-5 fix (judge 2.60, unsure-match): identity STAYS provisional
(no imagery/GERS change, no invented footprint); chimney enlarged
to dominant fieldstone mass, wings widened/courtyard narrowed and
wing roofs run into bar roof closing junction, teal confined to
opening trim (dark plank doors), dark chinking. No arguments;
candidate = rounds/stage-5.gltf. Pending re-judge."""
FOOTPRINTS=[{'gersId': '35034e1c-883a-4b8d-a8b0-19933f354421', 'version': 2, 'outline': [[-110.7356108, 43.7041683], [-110.7356356, 43.7041888], [-110.7356901, 43.7041528], [-110.7356681, 43.7041351], [-110.735686, 43.7041237], [-110.7356393, 43.7040859], [-110.7356214, 43.7040973], [-110.7355966, 43.7040769], [-110.7355403, 43.7041139], [-110.7355603, 43.7041302], [-110.7355387, 43.7041444], [-110.7355874, 43.7041836], [-110.7356108, 43.7041683]]}]
import sys
from pathlib import Path
REF="98001028"; NAME="Double Diamond Dude Ranch Dining Hall"
GERS="35034e1c-883a-4b8d-a8b0-19933f354421"
ANG=42; EAVE=2.8; TOTAL=5.9
WALL=[0.29, 0.19, 0.12, 1]; ROOF=[0.3, 0.29, 0.27, 1]; ACCENT=[0.08, 0.3, 0.28, 1]
TEXTURE="clapboard"
ANCHOR=[-110.7356145, 43.7041334]
WKB="0103000000010000000d0000006725523f14af5bc0a1b0d52f22da45407ef156a714af5bc0d01acddb22da45406cdfed8b15af5bc084b1cfad21da4540788da72f15af5bc09c3b551921da45400188bb7a15af5bc054ebb3b920da4540c0c9dbb614af5bc091099d7c1fda454037cfc76b14af5bc0d8593edc1fda45401f03c30314af5bc03daf1d311fda4540f6589f1713af5bc05b947e6720da45401a2f826b13af5bc01f903af020da4540505ce91013af5bc0add4586721da454061962cdd13af5bc095302eb022da45406725523f14af5bc0a1b0d52f22da4540"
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

# U plan inside the 12.2 x 12.4 m ML envelope: north bar + two wings.
BAR=(-5.4,5.4,0.2,5.4); WEST=(-5.4,-0.85,-5.4,0.2); EAST=(0.85,5.4,-5.4,0.2)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # Massing: concrete piers, U of log wings, intersecting
    # low-pitch gables (bar ridge along u, wing ridges along v),
    # gabled west mudroom, massive stone chimney at the NW junction.
    for (u0,u1,v0,v1) in (BAR,WEST,EAST):
        s.box(u0,u1,v0,v1,0,0.35,"trim")
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0.3,EAVE,mat="wall")
    s.roof_gable(*BAR,EAVE,4.6,axis="u",over=0.55)
    s.roof_gable(WEST[0],WEST[1],WEST[2],2.8,EAVE,4.6,axis="v",over=0.55)  # into bar roof
    s.roof_gable(EAST[0],EAST[1],EAST[2],2.8,EAVE,4.6,axis="v",over=0.55)
    s.prism([(-6.5,-3.2),(-5.4,-3.2),(-5.4,-0.2),(-6.5,-0.2)],0.3,2.5,mat="wall")
    s.roof_gable(-6.5,-5.4,-3.2,-0.2,2.5,3.6,axis="u",over=0.4)
    s.box(-4.9,-2.1,4.85,6.5,0,1.2,"trim")             # wide cut-limestone base
    s.box(-4.6,-2.4,5.0,6.35,0,5.0,"wall")             # dominant fieldstone chimney
    for k in range(9):                                  # stone courses/joints
        hh=0.45+k*0.52
        s.box(-4.64,-2.36,6.32,6.42,hh,hh+0.1,"roof")
        for u in (-4.1,-3.5,-2.9): s.box(u-0.05,u+0.05,6.34,6.43,hh,hh+0.48,"roof")
    s.box(-4.35,-2.65,5.2,6.15,5.0,5.9,"trim")         # chimney cap/stack
    # Openings: teal ONLY as 6-in butt-joint trim/frame; glass dark
    # roof-mat, doors dark tongue-and-groove planks with teal frame.
    pane_v(s,-1.3,5.4,0.8,1.35,2.15,cols=2,rows=2,mat="roof",frame="accent")  # N 4-light
    pane_v(s,3.6,5.4,1.7,1.0,2.35,cols=2,rows=2,mat="roof",frame="accent")    # N 2-by-2
    pane_u(s,5.4,3.2,1.5,1.0,2.35,cols=3,rows=4,mat="roof",frame="accent",sgn=1)  # E 4-by-4-by-4
    pane_u(s,5.4,-2.6,1.25,1.05,2.35,cols=3,rows=4,mat="roof",frame="accent",sgn=1)  # E 6-by-6
    door_v(s,3.1,-5.4,1.0,0.35,2.45,mat="wall",frame="roof")  # east-wing south door
    for du in (-0.56,0.56): s.box(3.1+du-0.05,3.1+du+0.05,-5.52,-5.4,0.35,2.52,"accent")  # teal jambs
    s.box(1.6,4.6,-6.6,-5.4,0.18,0.34,"wall")           # 1995 deck, plank tone
    for u in [1.9+x*0.45 for x in range(6)]: s.box(u,u+0.06,-6.6,-5.4,0.34,0.4,"roof")
    pane_v(s,-3.1,-5.4,1.6,1.0,2.35,cols=2,rows=2,mat="roof",frame="accent")  # W-wing S 2-by-2
    s.box(-0.85,0.85,0.02,0.24,0.3,EAVE,"wall")  # courtyard back wall, solid to ground
    s.box(-0.85,0.85,-5.4,0.2,0,0.12,"trim")  # courtyard ground plane (closes void)
    pane_v(s,0,0.02,1.5,1.0,2.35,cols=2,rows=2,mat="roof",frame="accent",sgn=-1)  # courtyard bar
    for v in (-4.4,0.9):                                # mudroom flanks (west)
        pane_u(s,-5.4,v,1.4,1.0,2.3,cols=2,rows=2,mat="roof",frame="accent",sgn=-1)
    door_u(s,-6.5,-1.7,1.0,0.35,2.4,mat="wall",frame="roof",sgn=-1)  # mudroom door
    for dv in (-0.56,0.56): s.box(-6.62,-6.5,-1.7+dv-0.05,-1.7+dv+0.05,0.35,2.47,"accent")
    s.steps(((-6.65,-0.9),(-6.65,-2.5)),0.5,w=1.4,top=0.35,n=2)
    pane_v(s,-5.95,-3.2,1.1,1.05,2.3,cols=3,rows=4,mat="roof",frame="accent")  # mudroom S 6-by-6
    pane_u(s,-0.85,-2.6,1.4,1.0,2.3,cols=2,rows=2,mat="roof",frame="accent",sgn=1)   # courtyard W
    pane_u(s,0.85,-2.6,1.4,1.0,2.3,cols=2,rows=2,mat="roof",frame="accent",sgn=-1)  # courtyard E
    # Materials: log coursing with quarter-pole chink lines,
    # protruding corner/bearing-wall log ends, exposed purlin ends and
    # eave braces, stone coursing on the chimney (massing), no teal wall stripe.
    for (u0,u1,v0,v1) in (BAR,WEST,EAST):
        for k in range(7):
            hh=0.62+k*0.33
            s.band(u0,u1,v0,v1,hh,hh+0.06,mat="roof",off=0.03)  # quarter-pole chinking relief
    for (u,v) in ((-5.4,5.4),(5.4,5.4),(-5.4,-5.4),(5.4,-5.4),(-0.85,-5.4),(0.85,-5.4)):
        for k in range(6):
            hh=0.55+k*0.42
            s.box(u-0.15,u+0.15,v-0.15,v+0.15,hh,hh+0.23,"wall")
    for k in range(6):                                 # bearing-wall log ends, east
        hh=0.6+k*0.42
        s.box(5.35,5.75,0.35,0.65,hh,hh+0.22,"wall")
    for u in [x*1.35-5.0 for x in range(8)]:           # purlin ends, north eave
        s.box(u-0.08,u+0.08,5.75,6.25,EAVE-0.1,EAVE+0.08,"wall")
        s.brackets(((u+0.4,5.55),(u-0.4,5.55)),EAVE-0.05,n=1)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5: U-plan log dining hall; eave 2.8 m, ridge 4.6 m, enlarged stone chimney 5.9 m; identity provisional/unsure-match, pending re-judge (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
