#!/usr/bin/env python3
"""MANUAL bespoke: Blackmore Apartments (83001062), Bozeman, 1913-14.
Sculpted from nomination S7 (.cache-nrhp-text/83001062.txt; note cached
text contains unrelated continuation pages about another house, ignored)
+ Photos PDF pp.1,3,5 viewed, captions 2,4,6, cache-first, no NPS fetch.
NOT generic generator, no photo textures.
Evidence: U-shaped, 3 stories + daylight basement, concrete with red
brick running-bond veneer, rusticated recessed-course basement to
soldier course at 1st-floor sills, Prairie cornice on slightly
projecting brick parapet, continuous concrete coping, lesser brick /
bare concrete rear, 3 courtyard facades divided by projecting 3-story
cream wooden porches (lower 2 enclosed multipane glass, 3rd balcony,
balustrades kept, French doors), wing-center 3-level stair projections
multi-light + half-round top windows, sunrooms either side, recessed
corner entrances/balconies at wing-main junctions, 3/1 double-hung
singly+paired symmetrical (basement too), rear fire escapes.
Photos: p.1 looking NE into courtyard (cream porches, paired windows),
p.3 west side/courtyard mouth, p.5 south side (stepped parapet,
recessed balconies, basement windows, cream projection, fire escape).
Footprint: OSM U polygon 27.9(E-W)x39.2(N-S)m opening WEST; main body
east x~3..11.4, wings y 10..19.5 / -19.5..-10, courtyard ~19x20m.
Overture/USGS lidar height 10.5m = parapet, kept."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'79a74556-db9b-44e4-8c85-0fe5ec3db4bd','version':1,
  'outline':[[-111.0355594,45.6773877],[-111.035208,45.6773915],[-111.0352158,45.6777426],[-111.0355674,45.6777388],[-111.0355655,45.6776536],[-111.0353213,45.6776563],[-111.0353173,45.6774783],[-111.0355614,45.6774756],[-111.0355594,45.6773877]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model
REF, GERS = "83001062", "79a74556-db9b-44e4-8c85-0fe5ec3db4bd"
PARAPET = 10.5
FLOORS = [(2.15,3.95),(5.05,6.85),(7.95,9.65)]  # 3/1 sash bands
# U outline (x east, y north), simplified from OSM polygon corners
O = [(-15.9,-19.5),(11.4,-19.3),(11.2,19.5),(-16.1,19.3),(-16.0,10.0),
     (3.0,10.1),(3.1,-9.7),(-15.9,-9.9)]
def build():
    pts,_ = footprint(GERS)
    B = Builder(pts); g=B.g
    def box(mat,x0,x1,y0,y1,h0,h1):
        g.box(mat,[(x0+x1)/2,(h0+h1)/2,-(y0+y1)/2],[abs(x1-x0),h1-h0,abs(y1-y0)])
    # walls: rusticated basement (roof mat, proud), brick above, parapet
    for i in range(len(O)):
        a,b = O[i],O[(i+1)%len(O)]
        # interior ref: point inside nearest arm
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        ref=[7,0] if mx>2 else ([-6,14.5] if my>9 else ([-6,-14.5] if my<-9 else [7,0]))
        if mx<-15: ref=[-6,14.5 if my>0 else -14.5]
        B.wall(a,b,1.85,"roof",0,0.06,ref=ref)
        B.wall(a,b,9.85,"wall",1.85,0,ref=ref)
        B.strip(a,b,1.78,1.98,"trim",0.10,ref=ref)      # soldier course
        B.strip(a,b,9.62,9.85,"wall",0.16,ref=ref)      # projecting parapet
        B.strip(a,b,9.85,10.32,"wall",0.10,ref=ref)
        B.strip(a,b,10.32,PARAPET,"trim",0.18,ref=ref)  # concrete coping
        B.strip(a,b,9.30,9.45,"trim",0.07,ref=ref)      # Prairie cornice line
    # flat roofs over main body + wings, below parapet
    box("roof",3.0,11.3,-19.4,19.4,9.95,10.12)
    box("roof",-16.0,3.1,10.0,19.4,9.95,10.12)
    box("roof",-16.0,3.1,-19.4,-9.8,9.95,10.12)
    box("wall",5.5,7.0,12.5,14.0,10.12,11.15)           # roof chimney (p.1)
    box("trim",5.4,7.1,12.4,14.1,11.15,11.30)
    def win(a,b,t,w,h0,h1,ref): B.window(a,b,t,w,h0,h1,mullions=1,ref=ref)
    def face_windows(a,b,ts,ref,pairs=True):
        for h0,h1 in FLOORS:
            for t in ts: win(a,b,t,1.55 if pairs else 0.9,h0,h1,ref)
        for t in ts: B.window(a,b,t,1.1,0.45,1.45,ref=ref)  # basement 3/1
    # outer faces
    face_windows([-15.9,-19.5],[11.4,-19.3],[0.10,0.24,0.38,0.52,0.86],[0,-14])   # south (p.5)
    face_windows([11.2,19.5],[-16.1,19.3],[0.14,0.48,0.62,0.76,0.90],[0,14])    # north inferred mirror
    face_windows([11.4,-19.3],[11.2,19.5],[0.12,0.30,0.50,0.70,0.88],[7,0])      # east rear
    face_windows([-16.1,19.3],[-16.0,10.0],[0.30,0.70],[-6,14.5])                # NW wing end
    face_windows([-15.9,-9.9],[-15.9,-19.5],[0.30,0.70],[-6,-14.5])              # SW wing end
    # bare-concrete rear portion (text): pale panel on east face
    B.rect([11.4,-19.3],[11.2,19.5],0.50,7.0,1.9,9.6,"trim",0.03,ref=[7,0])
    # recessed corner balconies: dark notches + rails, south outer (p.5) + north
    for (a,b,ref) in [([-15.9,-19.5],[11.4,-19.3],[0,-14]),([11.2,19.5],[-16.1,19.3],[0,14])]:
        for h0,h1 in FLOORS[1:]:
            B.rect(a,b,0.68,1.9,h0-0.15,h1+0.25,"accent",0.05,ref=ref)
            B.rect(a,b,0.68,1.9,h0-0.15,h0+0.70,"trim",0.12,ref=ref)
            for dt in (-0.6,-0.3,0,0.3,0.6): B.rect(a,b,0.68+dt/27,0.07,h0-0.15,h0+0.70,"accent",0.15,ref=ref)
    # ---- cream courtyard porch stacks ----
    def porch_stack(cx,cy,face):
        """face: 'W' projects west from main, 'N' north from S wing, 'S' south from N wing."""
        d=1.15; w=3.5
        if face=='W': x0,x1,y0,y1 = cx-d,cx,cy-w/2,cy+w/2; front=([x0,y1],[x0,y0]); ref=[7,cy]
        elif face=='N': x0,x1,y0,y1 = cx-w/2,cx+w/2,cy,cy+d; front=([x0,y1],[x1,y1]); ref=[cx,-14]
        else: x0,x1,y0,y1 = cx-w/2,cx+w/2,cy-d,cy; front=([x1,y0],[x0,y0]); ref=[cx,14]
        for lvl,(h0,h1) in enumerate(FLOORS):
            base=h0-0.55
            box("trim",x0,x1,y0,y1,base,base+0.22)                    # slab
            if lvl<2:  # enclosed glass sunroom, cream frame
                box("trim",x0,x1,y0,y1,base+0.22,h1+0.35)
                B.rect(front[0],front[1],0.5,w-0.7,h0-0.1,h1+0.05,"accent",0.06,ref=ref)
                for t in (0.28,0.5,0.72):
                    B.rect(front[0],front[1],t,0.09,h0-0.1,h1+0.05,"trim",0.09,ref=ref)
                B.rect(front[0],front[1],0.5,w-0.7,(h0+h1)/2,(h0+h1)/2+0.09,"trim",0.09,ref=ref)
            else:      # open balcony: balustrade + French doors behind
                B.rect(front[0],front[1],0.5,w-0.4,base+0.22,base+1.05,"trim",0.04,ref=ref)
                for t in [i/9 for i in range(1,9)]:
                    B.rect(front[0],front[1],t,0.07,base+0.22,base+1.05,"accent",0.07,ref=ref)
        box("trim",x0-0.08,x1+0.08,y0-0.08,y1+0.08,9.95,10.18)        # porch cap
    # main-body courtyard (west) face: center stack + flanking windows
    porch_stack(3.05,0,'W')
    face_windows([3.1,-9.7],[3.0,10.1],[0.16,0.84],[7,0])
    for t in (0.30,0.70):  # recessed corner entrances/balconies at junctions
        for h0,h1 in FLOORS:
            B.rect([3.1,-9.7],[3.0,10.1],t,1.8,h0-0.4,h1+0.2,"accent",0.05,ref=[7,0])
            B.rect([3.1,-9.7],[3.0,10.1],t,1.8,h0-0.4,h0+0.45,"trim",0.11,ref=[7,0])
        B.door([3.1,-9.7],[3.0,10.1],t,w=1.2,h0=0.35,h1=2.6,ref=[7,0])
    # wing courtyard faces: center stair projection + sunrooms either side
    def wing_face(y,face,refy):
        a,b=([-15.9,y],[3.1,y]) if face=='N' else ([3.0,y],[-16.0,y])
        face_windows(a,b,[0.07,0.93],[ -6,refy])
        porch_stack(-12.2,y,face); porch_stack(-0.8,y,face)
        # central stair projection: cream, multi-light, half-round top, door
        cx=-6.5; d=0.95; w=2.3
        if face=='N': x0,x1,y0,y1=cx-w/2,cx+w/2,y,y+d; front=([x0,y1],[x1,y1])
        else: x0,x1,y0,y1=cx-w/2,cx+w/2,y-d,y; front=([x1,y0],[x0,y0])
        box("trim",x0,x1,y0,y1,0,10.05)
        for h0,h1 in FLOORS:
            B.window(front[0],front[1],0.5,1.5,h0,h1,mullions=0,ref=[cx,refy])
        B.disc(front[0],front[1],0.5,1.15,9.92,"trim",0.06,ref=[cx,refy]); B.disc(front[0],front[1],0.5,0.92,9.92,"accent",0.09,ref=[cx,refy])  # half-round top
        B.door(front[0],front[1],0.5,w=1.15,h0=0.3,h1=2.55,ref=[cx,refy])
        B.steps(front[0],front[1],0.5,w=1.8,top=0.32,nsteps=2,ref=[cx,refy])
    wing_face(-9.85,'N',-14)
    wing_face(10.05,'S',14)
    # rear fire escapes (east): platforms + rails at two stacks
    for cy in (-7,7):
        for h0,h1 in FLOORS:
            box("accent",11.35,12.25,cy-1.1,cy+1.1,h0-0.62,h0-0.48)
            box("accent",12.18,12.25,cy-1.1,cy+1.1,h0-0.48,h0+0.45)
    return B
if __name__=="__main__":
    write_model(REF,"Blackmore Apartments",GERS,build(),
      [0.52,0.27,0.20,1],[0.30,0.28,0.27,1],[0.18,0.22,0.26,1],9.85,11.30,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. U-plan 3-story+daylight basement red brick, Prairie parapet/coping 10.5m (lidar), cream 3-story courtyard porches (glass-enclosed lower, balcony top), wing stair projections half-round tops, recessed corner balconies, rear fire escapes. No generator, no photo textures.",
      texture="brick")
