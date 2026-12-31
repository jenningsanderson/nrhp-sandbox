#!/usr/bin/env python3
"""St. Mary's Catholic Cathedral, 2107 Capitol Ave, Cheyenne (74002026).
Evidence read/seen: NPS nomination Section 7 + continuation sheets and
Photos (west front looking east, west portal detail, 1915 SW view,
interior nave, delineation of proposed east extension) fetched to shared
Wyoming NPS cache 2026-12-31. White sandstone Early English Gothic
cathedral, cross plan, original about 70 x 135 ft, lengthened to about
210 ft by the 1962 one-and-a-half-story white brick/stone east addition
(parish rooms, two-car garage); massive square 106 ft tower on the
southwest corner, west main entrance with narthex, pointed-arch
openings, large stained-glass windows with modest tracery (four in each
nave side wall, great west window), abbreviated transepts, hexagonal
sanctuary/apse, plain buttress piers/pilasters, steep slate gabled
roof, crosses/finials on roof gables, south double-door entrances.
Rectory south of the apse is a separate building, not modelled.
Match: top candidate c0b7fe96 v2 named "Cathedral of Saint Mary"
(point-in-footprint, 1806.6 m2, height 8.21 m); uv outline 76 x 36 m.
footprintProblem: merged/oversize east footprint -- outline runs well
past the documented 210 ft total length and far south-east, evidently
merging the 1962 addition with rectory/garage/parking-side structures;
the cathedral + a simplified low east addition are modelled inside it
and the merged remainder is left unmodelled, not sculpted around.
Local frame u NE along nave axis (ANG 26.0), v NW; west front at low u,
tower at low u/low v (southwest); origin = footprint ring vertex-mean,
never NRHP point. Stages 1-3, candidate == stage 3. No generic
generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': 'c0b7fe96-b585-47e9-94d1-8ea2eef6f288', 'version': 2, 'outline': [[-104.8180633, 41.137711], [-104.8182765, 41.137632], [-104.8181773, 41.1374801], [-104.8181306, 41.1374974], [-104.8181551, 41.137535], [-104.8179828, 41.1375988], [-104.8179672, 41.1375749], [-104.8176654, 41.1376867], [-104.8176209, 41.1376184], [-104.8174728, 41.1376733], [-104.8174418, 41.1376257], [-104.8172964, 41.1376796], [-104.8174751, 41.1379533], [-104.8175841, 41.137913], [-104.8175951, 41.1379298], [-104.8180871, 41.1377475], [-104.8180633, 41.137711]]}]
import math, sys
from pathlib import Path
REF="74002026"
NAME="St. Mary's Catholic Cathedral"
GERS="c0b7fe96-b585-47e9-94d1-8ea2eef6f288"
ANG=26.0; EAVE=11.0; TOTAL=32.3
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.45, 0.52, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-104.817812, 41.1376785)
WKB="01030000000100000011000000b4e32b265b345ac055a69883a091444076a565a45e345ac00971e5ec9d914440187552045d345ac0e7acaaf298914440d7b672405c345ac07c24ca83999144408f6335a75c345ac0168733bf9a91444031ac87d459345ac003fc64d69c914440d84c199359345ac00f20e80d9c914440870442a154345ac00eccc0b79f914440ab819ce653345ac0f7a9cf7a9d914440a7576f7951345ac0268458479f914440895869f750345ac0684b0cb89d914440de488f954e345ac0c6a9317c9f914440d6f2148351345ac009f02774a8914440b2ce424c53345ac0bc581822a7914440acf7657a53345ac0691206afa7914440e3f1fe895b345ac08acdc7b5a1914440b4e32b265b345ac055a69883a0914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def winS(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind,mat)
def winN(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind,mat)
def winW(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind,mat)
def winE(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind,mat)
def block(s,u0,u1,v0,v1,h,mat="wall"): s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat=mat)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented tower 106 ft (32.3 m), original 70 x 135 ft lengthened to about 210 ft with 1962 east addition; nave eave 11.0 m, ridge 19.6 m estimated from photos (see README).')

NAVE=(-37.0,6.0,-1.5,17.0); TRANS=(4.0,11.0,-4.0,19.5)
TOWER=(-37.2,-30.4,-6.0,0.6); ADD=(15.0,31.0,-12.0,6.0)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.B.c=s.T(-8.0,6.0)
    # Stage 1: nave + aisles, transepts, hexagonal apse, SW tower,
    # simplified 1962 east addition inside the merged outline.
    block(s,*NAVE,11.0); s.roof_gable(*NAVE,11.0,19.6,axis="u",over=0.4)
    block(s,*TRANS,10.5); s.roof_gable(*TRANS,10.5,17.6,axis="v",over=0.4)
    apse=[(11.0,1.0),(15.0,2.6),(17.6,5.6),(17.6,10.4),(15.0,13.4),(11.0,15.0)]
    s.prism(apse,0,10.0,mat="wall",cap="roof")
    s.pyramid(13.6,8.0,4.4,6.8,10.0,16.4,mat="roof")
    block(s,*TOWER,29.0)
    s.box(TOWER[0]-0.3,TOWER[1]+0.3,TOWER[2]-0.3,TOWER[3]+0.3,29.0,30.2,"wall")
    if stage>=5:
        for u in (TOWER[0]+0.45,TOWER[1]-0.45):
            for v in (TOWER[2]+0.45,TOWER[3]-0.45):
                s.box(u-0.42,u+0.42,v-0.42,v+0.42,30.2,31.0,"wall")
                s.cone(u,v,0.5,31.0,TOTAL,mat="trim",seg=8)
        s.band(*TOWER,30.2,30.75,mat="wall",off=0.32)
    else:
        for u in (TOWER[0]+0.5,TOWER[1]-0.5):
            for v in (TOWER[2]+0.5,TOWER[3]-0.5):
                s.box(u-0.55,u+0.55,v-0.55,v+0.55,30.2,31.6,"wall")
    if stage>=5:
        # 1962 addition connected to transept/apse (delineation
        # photo): 1.5-2 storey, south face aligned with transept;
        # merged remainder beyond stays unmodelled.
        ADD5=(13.0,30.0,-4.0,11.0)
        block(s,*ADD5,6.8); s.roof_hip(*ADD5,6.8,9.6,5.0,over=0.4)
        s.band(*ADD5,6.25,6.8,mat="trim",off=0.2)
    else:
        block(s,*ADD,5.8); s.roof_hip(*ADD,5.8,8.2,5.0,over=0.4)
    # Crosses on the west and transept gables (six roof crosses in text).
    for (u,v,h) in ((-36.6,7.75,19.6),(7.5,-3.6,17.6),(7.5,19.1,17.6)):
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,h,h+1.5,"trim")
        s.box(u-0.5,u+0.5,v-0.09,v+0.09,h+0.95,h+1.13,"trim")
    if stage<2: return s
    # Stage 2: west portal + great window, nave stained glass, tower.
    if stage>=5:
        # One tall pointed great west window with tracery, gabled
        # portal below, flanking buttress piers (1915/1974 photos).
        winW(s,-37.0,7.75,4.7,6.0,16.0,"gothic")
        for dv in (-1.55,0.0,1.55):
            s.box(-37.28,-37.02,7.75+dv-0.13,7.75+dv+0.13,6.0,14.6,"trim")
        s.box(-37.28,-37.02,5.6,9.9,10.7,10.95,"trim")
        s.box(-38.7,-37.0,5.1,10.4,0,5.7,"wall")
        s.roof_gable(-38.7,-37.0,5.1,10.4,5.7,7.6,axis="u",over=0.25)
        winW(s,-38.7,7.75,2.5,0.7,5.1,"gothic","roof")
        s.steps(((-38.9,10.8),(-38.9,4.7)),0.5,w=5.6,top=0.8,n=5)
        for v in (0.9,14.6):
            s.box(-37.85,-36.9,v-0.65,v+0.65,0,11.8,"wall")
            s.cone(-37.4,v,0.7,11.8,13.9,mat="trim",seg=8)
    else:
        winW(s,-37.0,7.75,4.8,6.2,15.2,"gothic")
        winW(s,-37.0,7.75,2.6,0.9,5.4,"gothic")
        s.steps(((-37.2,10.6),(-37.2,4.9)),0.5,w=5.2,top=0.9,n=5)
    winW(s,-37.0,14.8,1.1,1.2,3.6,"rect"); winW(s,-37.0,1.2,1.1,1.2,3.6,"rect")
    for u in (-27.0,-18.5,-10.0,-1.5):
        winS(s,u,-1.5,2.3,3.4,10.2,"gothic")
        winN(s,u,17.0,2.3,3.4,10.2,"gothic")
    winS(s,7.5,-4.0,2.6,3.2,10.0,"gothic"); winN(s,7.5,19.5,2.6,3.2,10.0,"gothic")
    winS(s,4.9,-4.0,1.2,3.4,8.6,"gothic"); winS(s,10.1,-4.0,1.2,3.4,8.6,"gothic")
    winN(s,4.9,19.5,1.2,3.4,8.6,"gothic"); winN(s,10.1,19.5,1.2,3.4,8.6,"gothic")
    # South double-door entrances to narthex/nave; north side door.
    winS(s,-28.5,-1.5,1.9,0.4,3.4,"gothic"); winN(s,7.5,19.5,1.4,0.4,3.2,"gothic")
    # Apse windows on the angled faces (approximated on east face).
    winE(s,17.6,8.0,2.2,3.6,9.2,"gothic")
    # Tower: paired belfry lancets, slit lights, lower gothic window.
    for du in (-1.05,1.05) if stage>=5 else (-1.15,1.15):
        bw,b0,b1=(1.0,23.9,28.3) if stage>=5 else (1.35,22.4,27.8)
        winS(s,-33.8+du,-6.0,bw,b0,b1,"gothic","roof")
        winW(s,-37.2,-2.7+du,bw,b0,b1,"gothic","roof")
        winE(s,-30.4,-2.7+du,bw,b0,b1,"gothic","roof")
    winS(s,-33.8,-6.0,1.7,4.2,9.4,"gothic")
    for h in (12.5,17.5,20.3):
        winS(s,-35.4,-6.0,0.45,h,h+2.2,"rect","roof")
        winS(s,-32.2,-6.0,0.45,h,h+2.2,"rect","roof")
        winW(s,-37.2,-2.7,0.45,h,h+2.2,"rect","roof")
    # 1962 addition openings (plain, subordinate).
    if stage>=5:
        for u in (16.5,20.0,23.5,27.0):
            winS(s,u,-4.0,1.5,3.9,6.0,"rect"); winN(s,u,11.0,1.5,1.5,5.8,"rect")
        for u in (19.0,23.0,27.0):  # three garage doors, south
            winS(s,u,-4.0,2.9,0.25,3.1,"rect","roof")
        winS(s,15.2,-4.0,1.3,0.8,3.0,"rect")
        for v in (0.0,4.0,8.0): winE(s,30.0,v,1.5,1.8,5.6,"rect")
    else:
        for u in range(18,30,4):
            winS(s,u,-12.0,1.5,1.4,4.2,"rect"); winN(s,u,6.0,1.5,1.4,4.2,"rect")
        winE(s,31.0,-3.0,3.6,0.3,3.4,"rect","roof")
    if stage<3: return s
    # Stage 3: buttress piers, pinnacles, string courses, parapets.
    for u in (-31.0,-22.7,-14.2,-5.7,2.0):
        s.box(u-0.55,u+0.55,-2.35,-1.35,0,10.6,"wall")
        s.box(u-0.55,u+0.55,16.85,17.85,0,10.6,"wall")
        ph=11.9 if stage>=5 else 12.6
        s.cone(u,-1.85,0.58,10.6,ph,mat="trim",seg=8)
        s.cone(u,17.35,0.58,10.6,ph,mat="trim",seg=8)
    for (u,v) in ((-36.8,16.6),(4.2,-3.7),(10.8,-3.7),(4.2,19.2),(10.8,19.2)):
        s.box(u-0.6,u+0.6,v-0.6,v+0.6,0,11.4,"wall")
        s.cone(u,v,0.75,11.4,14.2,mat="trim",seg=8)
    for (u0,u1,v0,v1) in (NAVE,TRANS):
        s.band(u0,u1,v0,v1,0,0.9,mat="trim",off=0.14)
        s.band(u0,u1,v0,v1,3.05,3.35,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,10.35,10.9,mat="trim",off=0.26)
    for h in (9.8,15.8,21.6,28.4):
        s.band(*TOWER,h,h+0.4,mat="trim",off=0.22)
    for u in (TOWER[0]+0.4,TOWER[1]-0.4):
        s.box(u-0.4,u+0.4,TOWER[2]-0.25,TOWER[2]+0.35,0,29.0,"wall")
    if stage<5: s.band(*ADD,5.25,5.8,mat="trim",off=0.2)
    return s

if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stage-5 fix candidate only; judged rounds/stage-1..3 not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
    print("candidate.gltf == rounds/stage-5.gltf")
