#!/usr/bin/env python3
"""Pahaska Tepee, 2 mi. E of Yellowstone east entrance on U.S. 14
(73001938). Evidence read/seen: NPS nomination Section 7 + Photos fetched
to shared Wyoming NPS cache 2026-12-30 (1972 side/rear view with external
stair and stone chimney, east-front view through trees, Elwell painting
of the east front looking west). Original 1901-05 hunting lodge: two-story
log structure 83.5x60 ft overall including porch, peak 29 ft above grade,
fronting east; middle of the front protrudes 30 ft beyond the front wall
line at either end over a 43.5 ft length (T plan), one-story ends, dining
hall the full length at the back, massive native-stone fireplace/chimney,
wrap porch, corrugated-metal gable roofs, log walls. The nomination
stresses the original lodge is only one building in a large modern resort
complex (modern central dining/gift building, 52 cabin units, dormitory,
warehouse, barns).
Match: wyoming-matches.json nearest candidate a17fe2de (12.4 m, 78 m2) is
a small cabin and the named 'Pahaska Tepee Lodge' 7af0bd80 (95 m west,
684 m2, 32.8x35.5 m) is the modern central lodge building, not the
original; candidate ad28592e (34.5 m, 317 m2, 18.1x18.5 m, OSM+Microsoft
ML) sits at (-109.96300,44.50284), matching the published NRHP
coordinates 44.502847,-109.962997 for the original lodge. Its rectangle
fills the T-plan notches and is short against the documented 25.5 m
length, i.e. footprintProblem: wrong-shape (single value). Stage 5 fix round (judge mean
3.00 HELD): model at DOCUMENTED length instead of compressed inside the
rectangle -- 83.5 ft (25.45 m) overall, centre protruding 30 ft (9.14 m)
beyond the end front line over 43.5 ft (13.26 m), 60 ft (18.29 m) wide
including porch, peak 29 ft; ends therefore extend ~3.4 m beyond the
18.5 m outline at each end, centred on the anchor, honestly flagged
wrong-shape rather than silently compressed; notches NOT filled.
Massive shouldered native-stone chimney (fireplace 30 ft inside the
front door), strong horizontal log courses + corner stacks, lighter
porch roofs. Modern complex members unmodelled. Local frame u east
(front) / v north; origin = footprint ring vertex-mean, never the NRHP
point. No arguments; writes candidate.gltf (= stage 5) +
rounds/stage-5.gltf; rounds/stage-1..3.gltf preserved unchanged.
No generic generator, no photo textures, no Mapillary.
Pending-rejudge, publishable false."""
FOOTPRINTS=[
 {'gersId': 'ad28592e-47ed-4a23-9877-8f6dd71f9b98', 'version': 2, 'outline': [[-109.9628913, 44.5029252], [-109.9631116, 44.50292], [-109.9631039, 44.5027576], [-109.9628837, 44.5027628], [-109.9628913, 44.5029252]]},
]
import math, sys
from pathlib import Path
REF="73001938"; NAME="Pahaska Tepee"
GERS="ad28592e-47ed-4a23-9877-8f6dd71f9b98"
ANG=0; EAVE=6.0; TOTAL=9.72
WALL=[0.45,0.32,0.21,1]; ROOF=[0.42,0.41,0.39,1]; ACCENT=[0.14,0.13,0.12,1]; TEXTURE="clapboard"
ANCHOR=(-109.9629976,44.5028414)
WKB="0103000000010000000500000096c6d402a07d5bc0c92a5bda5f4046407d19d69ea37d5bc08e40bcae5f4046409a498a7ea37d5bc061e86c5c5a4046407f56f4e29f7d5bc09cd20b885a40464096c6d402a07d5bc0c92a5bda5f404640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: x -9.1..9.1, y -9.3..9.3 rectangle. Documented
# T fitted inside: two-story centre x -8.6..5.8, y -6.6..6.6 (front
# protrusion), one-story ends x -8.6..-0.5, y 6.6..9.0 / -9.0..-6.6,
# wrap porch east of centre (x 5.8..8.7) and east of ends (x -0.5..2.8).
CX0,CX1,CY= -8.6,5.8,6.6
EX1,EY= -0.5,9.0

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    if stage>=5:
        # Documented T: length 25.45 (y +-12.73), centre 13.26 long
        # (y +-6.63) protruding 9.14 beyond end front line, width incl.
        # porch 18.29 (back x -8.6 to porch front x 9.69).
        cx0,cx1,cy,ex1,ey,porch_x,endporch_x=-8.6,6.7,6.63,-2.44,12.73,9.69,0.4
    else:
        cx0,cx1,cy,ex1,ey,porch_x,endporch_x=CX0,CX1,CY,EX1,EY,8.7,2.8
    # Stage 1 massing: two-story centre (gable east), one-story ends,
    # porch decks and shed porch roofs.
    s.prism([(cx0,-cy),(cx1,-cy),(cx1,cy),(cx0,cy)],0,EAVE,mat="wall")
    s.roof_gable(cx0,cx1,-cy,cy,EAVE,8.84,axis="u",over=0.45)
    for sgn in (1,-1):
        y0,y1=(cy,ey) if sgn>0 else (-ey,-cy)
        s.prism([(cx0,y0),(ex1,y0),(ex1,y1),(cx0,y1)],0,3.3,mat="wall")
        s.roof_gable(cx0,ex1,y0,y1,3.3,4.7,axis="v",over=0.4)
        s.box(ex1,endporch_x,y0,y1,0,0.35,"trim")           # end porch deck
        if stage>=5:  # lighter, relieved porch roof (judge fix)
            s.roof_shed_u(ex1,endporch_x,y0,y1,3.30,2.78,over=0.22,mat="trim")
        else:
            s.roof_shed_u(ex1,endporch_x,y0,y1,3.15,2.55,over=0.25)
    s.box(cx1,porch_x,-cy,cy,0,0.4,"trim")                  # front porch deck
    if stage>=5:
        s.roof_shed_u(cx1,porch_x,-cy,cy,3.65,3.12,over=0.22,mat="trim")
    else:
        s.roof_shed_u(cx1,porch_x,-cy,cy,3.5,2.9,over=0.25)
    if stage<2: return s
    # Stage 2 openings/features. East front: centre door, flanking
    # windows, triple upper window in the gable (photo/painting).
    s.win(((cx1,-0.9),(cx1,0.9)),0.5,1.7,0.4,2.9,"door")
    for v in (-4.6,-2.6,2.6,4.6):
        s.win(((cx1,v-0.6),(cx1,v+0.6)),0.5,1.15,1.1,2.7,"rect")
    for v in (-4.4,4.4):
        s.win(((cx1,v-0.6),(cx1,v+0.6)),0.5,1.15,4.3,5.8,"rect")
    for v in (-1.3,0,1.3):
        s.win(((cx1,v-0.5),(cx1,v+0.5)),0.5,0.95,6.35,7.75,"rect")
    # End fronts (east, behind porch): door + window each.
    for sgn in (1,-1):
        yc=sgn*(cy+ey)/2
        s.win(((ex1,yc-0.4),(ex1,yc-1.6)),0.5,1.05,0.35,2.6,"door")
        s.win(((ex1,yc+1.6),(ex1,yc+0.4)),0.5,1.1,1.1,2.6,"rect")
        # North/south end gable windows.
        y=sgn*ey
        s.win(((-5.2,y),(-3.9,y)) if sgn>0 else ((-3.9,y),(-5.2,y)),
              0.5,1.1,1.2,2.7,"rect")
    # Centre north/south walls: two floors of windows; south upper door
    # reached by the external stair in the 1972 photo.
    for sgn in (1,-1):
        y=sgn*cy
        for u in (-6.5,-3.5,0.5,3.5):
            seg=((u-0.55,y),(u+0.55,y)) if sgn>0 else ((u+0.55,y),(u-0.55,y))
            s.win(seg,0.5,1.05,1.1,2.7,"rect")
            s.win(seg,0.5,1.05,4.3,5.8,"rect")
    s.win(((1.6,-cy),(0.4,-cy)),0.5,1.05,3.6,5.9,"door")   # south upper door
    for i in range(9):                                     # external stair treads
        u=1.4+i*0.42; z=3.35-i*0.37
        s.box(u,u+0.44,-cy-1.15,-cy-0.15,z-0.14,z,"trim")
    s.rail(((1.3,-cy-1.2),(5.2,-cy-1.2)),0.4,1.3,n=8)
    # Back (west, dining hall) windows and rear door.
    for v in ((-10,-6,-2,2,6,10) if stage>=5 else (-6,-3,0,3,6)):
        s.win(((cx0,v+0.6),(cx0,v-0.6)),0.5,1.15,1.2,2.8,"rect")
    s.win(((cx0,1.6),(cx0,0.4)),0.5,1.1,0.2,2.7,"door")
    # Porch log columns + rails (front and ends).
    for v in (-6.3,-3.2,0,3.2,6.3):
        s.column(porch_x-0.25,v,0.4,3.10 if stage>=5 else 2.95,r=0.14,mat="wall")
    s.rail(((porch_x-0.1,-cy+0.13),(porch_x-0.1,-1.1)),0.4,1.25,n=12)
    s.rail(((porch_x-0.1,1.1),(porch_x-0.1,cy-0.13)),0.4,1.25,n=12)
    s.steps(((porch_x,-1.0),(porch_x,1.0)),0.5,w=1.9,top=0.4,n=2)
    for sgn in (1,-1):
        for v in (sgn*(cy+0.35),sgn*(ey-0.35)):
            s.column(endporch_x-0.25,v,0.35,2.72 if stage>=5 else 2.6,r=0.13,mat="wall")
    # Massive native-stone chimney through the centre ridge (photo).
    if stage>=5:
        # Fireplace 30 ft inside front door (x 6.7-9.14=-2.44): broad
        # shouldered stone stack, clearly above the 8.84 ridge.
        s.box(-4.05,-0.85,-1.35,1.35,4.6,7.55,"trim")        # massive base
        s.box(-3.75,-1.15,-1.12,1.12,7.55,9.28,"trim")       # shouldered upper
        s.box(-3.95,-0.95,-1.30,1.30,9.28,9.55,"trim")       # stone cap
        s.box(-2.95,-1.95,-0.55,0.55,9.55,9.72,"accent")     # flue
        for z in (5.4,6.2,7.0,7.9,8.6):                      # stone courses
            w=1.42 if z<7.55 else 1.19
            s.box(-4.12 if z<7.55 else -3.82,-0.78 if z<7.55 else -1.08,
                  -w,w,z,z+0.09,"accent")
    else:
        s.box(-2.9,-1.5,-0.75,0.75,5.5,9.35,"trim")
        s.box(-3.0,-1.4,-0.85,0.85,9.35,9.6,"trim")
    if stage<3: return s
    # Stage 3 materials/refinement: log-end corner stacks, eave trim,
    # stone foundation, porch beam.
    for (u,v) in [(cx1,-cy),(cx1,cy),(cx0,-cy),(cx0,cy)]:
        for z in (0.7,1.9,3.1,4.3,5.5):
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,z,z+0.34,"wall")
    s.band(cx0,cx1,-cy,cy,5.75,6.0,mat="trim",off=0.10)
    s.band(cx0,cx1,-cy,cy,0,0.55,mat="trim",off=0.07)
    for sgn in (1,-1):
        y0,y1=(cy,ey) if sgn>0 else (-ey,-cy)
        s.band(cx0,ex1,y0,y1,0,0.5,mat="trim",off=0.07)
    s.box(porch_x-0.4,porch_x-0.08,-cy,cy,2.72,2.95,"wall")  # porch beam
    s.box(cx1-0.15,cx1+0.15,-1.95,1.95,6.15,6.35,"trim")   # gable window sill band
    if stage>=5:
        # Strong horizontal log courses (judge fix): proud accent bands
        # every log course on centre + ends, corner stacks at end corners.
        z=0.62
        while z<5.7:
            s.band(cx0,cx1,-cy,cy,z,z+0.09,mat="accent",off=0.045); z+=0.44
        for sgn in (1,-1):
            y0,y1=(cy,ey) if sgn>0 else (-ey,-cy)
            z=0.62
            while z<3.15:
                s.band(cx0,ex1,y0,y1,z,z+0.09,mat="accent",off=0.045); z+=0.44
            for (u,v) in [(ex1,y0),(ex1,y1),(cx0,y1)]:
                for zz in (0.55,1.45,2.35):
                    s.box(u-0.26,u+0.26,v-0.26,v+0.26,zz,zz+0.36,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights documented: centre eave 6.0 m, peak 8.84 m (29 ft), massive stone chimney 9.72 m; stage 5 at documented 83.5 ft T-plan length centred on anchor, extending beyond wrong-shape rectangle outline, flagged (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"wrong-shape","status":"pending-rejudge",
                "heldReason":"stage-5 fix pending independent re-judge; judge stage3 mean 3.00 HELD; footprint wrong-shape rectangle fills T notches and is short vs documented 83.5 ft; stage5 modelled at documented T length centred on anchor extending ~3.4 m beyond outline each end, flagged, notches not filled; massive stone chimney + log courses; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
