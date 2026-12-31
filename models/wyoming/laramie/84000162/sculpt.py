#!/usr/bin/env python3
"""Masonic Temple, 1820 Capitol Ave., Cheyenne (84000162).
Evidence read/seen: NPS nomination Section 7 + continuation sheet +
Photos in shared Wyoming NPS cache (fetched 2026-12-31; east front,
east+north facades 1984; c.1901/1903 historic views and interiors not
modelled as current state). Three-story buff-brick Second Renaissance
Revival temple, basically rectangular with the 1929 stage addition on
the west/southwest giving a modified U plan (inside walls of the
addition red brick); north and east facades seen from the street. Main
entrance on the slightly advanced east face: recessed double glass
doors under a decorative raised semicircular brick arch with a large
semi-elliptical stone feature inscribed "Masonic Temple" in place of a
fanlight (lettering abstracted); single door at the south end of the
east facade. First-floor paired windows with jack arches, some glass
block; molded brick watertable between first and second stories.
Second story: adjacent raised semicircular brick arches with voussoirs
enclosing recessed coupled round-head windows with an oculus between
arch and windows, some stained glass; smaller coupled windows over the
entry; single round-head windows flanking the south-end pairs; four
painted Masonic symbols on the north facade (abstracted as discs);
molded brick belt course. Third story paired 1-over-1 double-hung
windows grouped by a brick label with a pilaster-like mullion, brick
corbelling mirroring the second-story arches; dentil/modillion cornice
removed mid-century, not modelled. Post-1903-fire moderately pitched
hipped roof, main east-west hip intersected by a north-south hip ending
at a west parapet; asphalt shingles since 1980 (clay tile before).
Match: top candidate 4b669ae2 v1 named "Masonic Building" (OSM,
point-in-footprint, 1302.3 m2, floors 3, dist 0.0 m, score 105.0);
outline 33.3x40.8 m with the southwest step tracks the modified plan.
footprintProblem: none. Local frame ANG=26 (Cheyenne grid): u NE, v NW;
east front u=17.8, north v=26.5, south v=-14.3/-12.0, west u=-15.5.
Stages 1 massing/hips, 2 openings/features, 3 brick bands/corbelling.
No generator, no photo textures, no Mapillary. Stage 5 fix (judge
stage-3 HELD 3.2): true buff brick, brick-toned arch surrounds with
clean coupled round-head sashes + oculus, steeper intersecting hips,
real corbelled cornice, pale semi-elliptical entry stone. Pending re-judge."""
FOOTPRINTS=[{'gersId': '4b669ae2-bd0b-4697-b08c-88bbf14016ae', 'version': 1, 'outline': [[-104.8169185, 41.1349351], [-104.8171201, 41.1352443], [-104.8174778, 41.1351177], [-104.8172618, 41.1347868], [-104.8171225, 41.1348393], [-104.8171345, 41.1348574], [-104.8169185, 41.1349351]]}]
REF="84000162"; NAME="Masonic Temple"
GERS="4b669ae2-bd0b-4697-b08c-88bbf14016ae"
WALL=[0.87,0.74,0.56,1]; ROOF=[0.32,0.29,0.27,1]; ACCENT=[0.22,0.30,0.32,1]  # true buff brick (stage 5)
TEXTURE="brick"; ANG=26; EAVE=13.2; TOTAL=19.4
ANCHOR=(-104.8171725, 41.1349634)
WKB="01030000000100000007000000d53f886448345ac08fcaa88d45914440df991ab24b345ac036bc6aaf4f914440300d688e51345ac02d4e6b894b91444049d16f044e345ac05cf7a0b140914440d9942bbc4b345ac097db076a42914440bb7b80ee4b345ac0d24fdd0143914440d53f886448345ac08fcaa88d45914440"
NOTE="Three-story buff brick, floors=3 in Overture; stage-5 eave 13.2 m, hip top 19.4 m estimated from photos; asphalt hip roof (1980), cornice dentils removed, not modelled; pending re-judge (see README)."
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
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    seg=((u-w/2,v),(u+w/2,v)) if face in "SN" else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
MAIN=(-15.5,17.8,-12.0,26.5); SWADD=(-15.5,-2.3,-14.3,-12.0)
EAST_BAYS=[-8.0,-3.0,2.0,7.0,12.0,23.0]; ENTRY_V=18.0
NORTH_BAYS=[-11.0,-5.0,1.0,7.0,13.0]
def bay(s,u,v,face):
    # One temple bay: paired 1F, coupled round-head 2F + oculus, paired 3F.
    # 2F sashes/oculus sit 0.14 m proud of the arch surround plane --
    # coplanar arch fans were the diagonal-blob artifact in stage 3.
    ou,ov=(0.14,0) if face=="E" else (0,0.14) if face=="N" else (0,0)
    for d in (-0.68,0.68):
        uu,vv=(u,v+d) if face in "EW" else (u+d,v)
        win(s,uu,vv,1.0,1.1,3.7,face=face)
        win(s,uu+ou,vv+ov,0.92,5.15,8.55,kind="arch",face=face)  # clean round-head sash
        win(s,uu,vv,1.0,10.5,12.5,face=face)
    win(s,u+ou,v+ov,0.62,8.85,9.47,kind="disc",face=face)  # oculus, clear of the sashes
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(1.0,7.0)
    # Stage 1 massing: main block + southwest addition step, slightly
    # advanced entry bay, intersecting moderately pitched hips, parapet.
    for (u0,u1,v0,v1) in (MAIN,SWADD):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.box(17.8,18.35,15.2,20.8,0,EAVE,"wall")
    # Moderately pitched hips (stage 5, raised): main E-W hip intersected
    # by the N-S hip over the east/entry portion, west parapet behind.
    s.roof_hip(*MAIN,EAVE,19.4,8.0,over=0.5)
    s.roof_hip(0.0,17.8,-12.0,26.5,EAVE,18.9,6.5,over=0.5)  # intersecting N-S hip, lower
    s.box(-15.8,-15.2,-12.0,26.5,EAVE,14.35,"wall")  # west parapet, brick
    s.box(-15.85,-15.15,-12.0,26.5,14.35,14.55,"trim")  # parapet cap
    if stage<2: return s
    # Stage 2 openings: east and north temple bays, entry arch + stone
    # inscription panel, south-end single door and flanking singles.
    # Raised semicircular arch surrounds in brick (wall), not pale stone:
    # voussoir read comes from the thin trim outline of the arch primitive.
    for v in EAST_BAYS:
        win(s,17.8,v,3.0,4.85,9.8,kind="arch",mat="wall",face="E")
    for u in NORTH_BAYS:
        win(s,u,26.5,3.0,4.85,9.8,kind="arch",mat="wall",face="N")
    win(s,18.35,ENTRY_V,4.15,0.05,5.95,kind="arch",mat="wall",face="E")  # entry arch, brick
    for v in EAST_BAYS: bay(s,17.8,v,"E")
    for u in NORTH_BAYS: bay(s,u,26.5,"N")
    # Recessed double glass doors (rectangular, below the stone) -- the
    # stage-3 dark arch + overlapping box made the diagonal artifact.
    win(s,18.35,ENTRY_V,2.5,0.2,3.55,kind="door",face="E")
    # Pale semi-elliptical inscribed stone in place of a fanlight:
    # half-disc (lower half behind the door head band), lettering abstracted.
    import math as _m
    _ell=[(-0.5,3.62)]+[(0.5*_m.cos(_m.pi*i/12),3.62+1.08*_m.sin(_m.pi*i/12)) for i in range(13)]+[(0.5,3.62)]
    s.B.poly(s.T(18.42,ENTRY_V-2.0),s.T(18.42,ENTRY_V+2.0),0.5,3.45,_ell,"trim",0.14)
    s.box(18.3,18.58,ENTRY_V-1.75,ENTRY_V+1.75,3.45,3.72,"trim")  # stone sill band
    s.steps(((18.6,ENTRY_V+2.0),(18.6,ENTRY_V-2.0)),0.5,w=3.4,top=0.3,n=2)
    for d in (-0.68,0.68):  # smaller coupled windows over the entry
        win(s,18.35,ENTRY_V+d,0.95,6.1,8.9,kind="arch",face="E")
        win(s,18.35,ENTRY_V+d,0.95,10.5,12.5,face="E")
    win(s,17.8,-10.6,1.15,0.2,2.9,kind="door",face="E")
    for v in (-10.6,-5.6): win(s,17.8,v,0.95,5.1,8.9,kind="arch",face="E")
    for u in (-8.0,-2.0,4.0,10.0):  # painted Masonic symbols, abstracted
        win(s,u,26.5,0.8,8.2,9.0,kind="disc",mat="trim",face="N")
    # South and west faces: plainer paired windows (addition mirrored).
    for u in (-11.0,-5.0,1.0,7.0,13.0):
        v=-14.3 if u<-2.3 else -12.0
        for d in (-0.68,0.68):
            win(s,u+d,v,1.0,1.1,3.7,face="S")
            win(s,u+d,v,1.0,5.1,8.9,kind="arch",face="S")
            win(s,u+d,v,1.0,10.5,12.5,face="S")
    for v in (-6.0,0.0,6.0,12.0,18.0,23.0):
        for d in (-0.68,0.68):
            win(s,-15.5,v+d,1.0,5.1,8.9,kind="arch",face="W")
            win(s,-15.5,v+d,1.0,10.5,12.5,face="W")
    if stage<3: return s
    # Stage 3 materials: watertable, belt course, corbelled cornice with
    # arch discs, raised arch surrounds and brick labels over the bays.
    for rect in (MAIN,SWADD):
        s.band(*rect,0,0.8,mat="wall",off=0.12)
        s.band(*rect,4.05,4.45,mat="wall",off=0.22)   # molded brick watertable
        s.band(*rect,9.85,10.2,mat="wall",off=0.2)    # molded brick belt course
        s.band(*rect,12.55,12.85,mat="wall",off=0.34) # corbel table, lower step
        s.band(*rect,12.85,EAVE,mat="wall",off=0.48)  # corbel table, upper step
    # Real brick corbelling mirroring the second-story arches: stepped
    # corbel blocks under the cornice on east + north (photo rhythm).
    v=-11.0
    while v<26.0:
        s.box(17.8,18.45,v-0.4,v+0.4,11.9,12.65,"wall"); v+=1.55
    u=-14.5
    while u<17.0:
        s.box(u-0.4,u+0.4,26.5,27.15,11.9,12.65,"wall"); u+=1.55
    for v in EAST_BAYS+[ENTRY_V]:  # brick labels over third-story pairs
        s.box(17.68,18.02,v-1.55,v+1.55,12.5,12.78,"wall")
    for u in NORTH_BAYS:
        s.box(u-1.55,u+1.55,26.38,26.72,12.5,12.78,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # are the judged package, preserved byte-for-byte.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
