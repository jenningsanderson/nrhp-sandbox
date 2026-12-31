#!/usr/bin/env python3
"""Centennial Depot, WY 130, Centennial (82001828). Evidence read/seen:
NPS nomination Section 7 + addendum + Photos fetched to shared Wyoming NPS
cache 2026-12-30 (1982 views looking west/south: long one-story frame depot,
hipped shingle roof, CENTENNIAL sign on west end, white above / dark green
below, entrance steps and platform on the north side, projecting bay window
with its own hipped roof and a door beside it). 1907 Laramie, Hahn's Peak &
Pacific depot, moved Jan 1975 several hundred feet to a two-acre site south
of WY 130, now Nici Self Museum; shingle siding, railroad-tie foundation,
double-hung windows with protective bars, bay window for viewing trains,
three original entrances sealed, new door at the former loading dock.
Match: wyoming-matches.json NRHP point (-106.13761,41.29681) falls in an
unnamed 10.5x18.6 m N-S footprint (f061d1a3, score 90 point-in) that cannot
be the long E-W depot in the photos; the named 'Centennial Depot' footprint
59ec2f61 v2 (OpenStreetMap, 27.0x9.9 m E-W, 57.8 m east) matches the photo
form and is used instead, i.e. wrong-building for the supplied top match.
Local frame u east / v north; origin = footprint ring vertex-mean, never
the NRHP point. No arguments; writes rounds/stage-1..3.gltf, rounds/stage-5.gltf and
candidate.gltf (= stage 5, byte-identical copy). Stage 5 (2026-12-30
judge fix round, pending re-judge): legible CENTENNIAL lettering, broader
brick chimneys, green band raised to the photographed lower third,
protective window bars, north rhythm per photo 1; bay side stays
labelled inferred (south), checked in a south render. No generic generator, no
photo textures, no Mapillary. Pending-judge, publishable false."""
FOOTPRINTS=[
 {'gersId': '59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af', 'version': 2, 'outline': [[-106.1365937, 41.2968168], [-106.136917, 41.2968106], [-106.136914, 41.2967218], [-106.1365906, 41.296728], [-106.1365937, 41.2968168]]},
]
import math, sys
from pathlib import Path
REF="82001828"; NAME="Centennial Depot"
GERS="59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af"
ANG=0; EAVE=3.4; TOTAL=6.6
WALL=[0.92,0.90,0.84,1]; ROOF=[0.36,0.33,0.30,1]; ACCENT=[0.16,0.28,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-106.136753825,41.2967693)
WKB="01030000000100000005000000bd9580f3bd885ac0a273c817fea544400d51853fc3885ac0960dc6e3fda544405517f032c3885ac05081ddfafaa544403afc7fe6bd885ac05ce7df2efba54440bd9580f3bd885ac0a273c817fea54440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: x -13.65..13.65, y -5.25..5.25 (slight skew).
# Depot block inset to the rectangle inside it; bay projects south.
X0,X1,Y0,Y1=-13.2,13.2,-4.6,4.6
BAY=[(-2.6,Y0),(0.6,Y0),(0.2,-5.7),(-2.2,-5.7)]

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0.0,0.0)
    # Stage 1 massing: one-story frame block, hipped roof, south bay.
    s.walls(X0,X1,Y0,Y1,0,EAVE)
    s.roof_hip(X0,X1,Y0,Y1,EAVE,5.95 if stage>=5 else 6.3,inset=5.6,over=0.55)
    s.prism(BAY,0,3.0,mat="wall")
    s.pyramid(-1.0,-5.05,2.0,0.95,3.0,3.9,mat="roof")
    s.box(-7.6,-4.4,Y1,Y1+1.5,0,0.85,"trim")            # north entrance platform
    if stage<2: return s
    # Stage 2 openings/features. North (photo 1): door + steps west-centre,
    # waiting-room windows east, sealed door at east end.
    s.win(((-6.6,Y1),(-5.4,Y1)),0.5,1.1,0.85,3.0,"door")
    if stage>=5:  # photo 1 rhythm east of door: narrow, narrow, wide
        for u,w in ((0.2,0.7),(2.6,0.7),(5.8,1.35)):
            s.win(((u-w/2,Y1),(u+w/2,Y1)),0.5,w,1.25,2.85,"rect")
    else:
        for u in (-1.5,1.5,4.5,7.5):
            s.win(((u-0.5,Y1),(u+0.5,Y1)),0.5,0.95,1.25,2.85,"rect")
    s.win(((10.6,Y1),(11.7,Y1)),0.5,1.05,0.35,2.7,"door")
    s.steps(((-7.4,Y1+1.5),(-4.6,Y1+1.5)),0.5,w=1.6,top=0.85,n=4)
    s.rail(((-7.6,Y1+1.45),(-4.4,Y1+1.45)),0.85,1.75,n=7)
    # South (track/bay side, photo 2): bay windows, door east of bay,
    # agent's-quarters windows west, loading-dock door east.
    s.win(((-1.9,-5.7),(-0.1,-5.7)),0.5,1.5,1.15,2.75,"rect")
    s.win(((0.2,-5.7),(0.6,Y0)),0.5,0.8,1.15,2.75,"rect")
    s.win(((-2.6,Y0),(-2.2,-5.7)),0.5,0.8,1.15,2.75,"rect")
    s.win(((1.8,Y0),(2.9,Y0)),0.5,1.05,0.3,2.7,"door")
    for u in (-10.5,-7.5,-4.8,5.5,8.0):
        s.win(((u+0.5,Y0),(u-0.5,Y0)),0.5,0.95,1.25,2.85,"rect")
    s.win(((11.2,Y0),(10.0,Y0)),0.5,1.15,0.3,2.8,"door")
    # West end (CENTENNIAL sign end): two barred windows; east end window.
    for v in (-2.2,1.6):
        s.win(((X0,v+0.5),(X0,v-0.5)),0.5,0.95,1.25,2.62 if stage>=5 else 2.85,"rect")
    s.win(((X1,-0.6),(X1,0.6)),0.5,1.0,1.25,2.85,"rect")
    if stage>=5:  # brick stacks (roof mat, no green), broader, capped
        for u in (-4.5,6.5):
            s.chimney(u,0.6,4.7,6.6,w=0.92,mat="roof")
            s.box(u-0.56,u+0.56,0.04,1.16,6.42,6.6,"trim")
    else:
        s.chimney(-4.5,0.6,5.2,6.6,w=0.55,mat="accent")
        s.chimney(6.5,0.6,5.2,6.6,w=0.55,mat="accent")
    if stage<3: return s
    # Stage 3 materials/refinement: dark-green lower walls (photo paint
    # scheme white above/green below), tie foundation, sign band, trim.
    split=1.38 if stage>=5 else 1.15  # stage5: photographed lower third+
    s.band(X0,X1,Y0,Y1,0,split,mat="accent",off=0.05)
    s.band(X0,X1,Y0,Y1,split,split+0.17,mat="trim",off=0.07)
    s.band(X0,X1,Y0,Y1,3.18,3.4,mat="trim",off=0.08)    # eave frieze
    s.box(X0-0.10,X0+0.02,-2.85 if stage>=5 else -2.6,2.85 if stage>=5 else 2.6,2.72 if stage>=5 else 2.95,3.16 if stage>=5 else 3.35,"trim")  # CENTENNIAL sign board
    for u in (X0,X1):
        for v in (Y0,Y1):
            s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,EAVE,"trim")  # corner boards
    s.brackets(((X0,Y1),(X1,Y1)),3.35,n=14)
    s.brackets(((X1,Y0),(X0,Y0)),3.35,n=14)

    if stage>=5:
        # Green lower band carried round the bay faces too.
        for a,b in ((BAY[3],BAY[2]),(BAY[2],BAY[1]),(BAY[0],BAY[3])):
            s.seg(a,b,0,1.38,mat="accent",off=0.04)
        # Dark horizontal board west of the north door (photo 1).
        s.box(-11.2,-7.8,Y1,Y1+0.09,2.18,2.52,"accent")
        # Protective window bars (nomination text; visible in both
        # photos): three thin verticals proud of each barred window.
        def bars_n(u,w=0.95):
            for du in (-w/3,0,w/3):
                s.box(u+du-0.025,u+du+0.025,Y1+0.10,Y1+0.16,1.28,2.82,"accent")
        def bars_s(u,w=0.95,y=Y0):
            for du in (-w/3,0,w/3):
                s.box(u+du-0.025,u+du+0.025,y-0.16,y-0.10,1.28,2.82,"accent")
        for u,w in ((0.2,0.7),(2.6,0.7),(5.8,1.35)): bars_n(u,w)
        for u in (-10.5,-7.5,-4.8,5.5,8.0): bars_s(u)
        bars_s(-1.0,1.5,y=-5.7)                       # bay front
        for v in (-2.2,1.6):                          # west end pair
            for dv in (-0.32,0,0.32):
                s.box(X0-0.16,X0-0.10,v+dv-0.025,v+dv+0.025,1.28,2.82,"accent")
        # CENTENNIAL lettering: block letters in green on the west-end
        # board, reading left-to-right seen from the west (+y to -y).
        FONT={"C":("111","100","100","100","111"),"E":("111","100","110","100","111"),
              "N":("101","111","111","101","101"),"T":("111","010","010","010","010"),
              "I":("111","010","010","010","111"),"A":("010","101","111","101","101"),
              "L":("100","100","100","100","111")}
        for i,ch in enumerate("CENTENNIAL"):
            ybase=2.68-i*0.545
            for r,row in enumerate(FONT[ch]):
                for c,px in enumerate(row):
                    if px=="1":
                        yy=ybase-c*0.145
                        s.box(X0-0.17,X0-0.10,yy-0.13,yy,3.10-r*0.075-0.065,3.10-r*0.075,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave 3.4 m, hip ridge 6.3 m, chimneys 6.6 m; supplied point-in match is the wrong building, named E-W depot footprint used instead (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"supplied match wrong-building; named depot footprint used; pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"supplied match wrong-building; named depot footprint used; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"supplied match wrong-building; named depot footprint used; stage-5 judge fixes, pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
