#!/usr/bin/env python3
"""Huff Memorial Library, 320 S. King St., Jackson (03001253).
Evidence read/seen: NPS nomination Section 7 (pp.9-13) + Photos fetched
to shared Wyoming NPS cache 2026-12-31 (west front, east rear, north
side, west front+south side, west front+north side). Single-story
saddle-notched log building, partial basement, 1938-40 original north
wing facing Hansen St., 1945 south-projecting wing, 1971 south wing,
1978 west entrance/foyer; H configuration, gable roofs (wood shingle)
on east-west axis over north/south wings, north-south gable over the
connecting section, decorative gable over the west entrance, recessed
north entry with concrete stoop/steps, paired doors, double-hung
windows, plaques (lettering abstracted), south elevation four recessed
vertical fixed lights with basement windows below, east vertical-plank
section with four metal windows and service exit, chimney.
Match: top candidate 0ae9e0ef v2 (point-in-footprint, 798.9 m2) but
outline bbox 29.0x45.5 m against documented approx 70 ft north x 90 ft
west (21.3x27.4 m): footprintProblem too-big, single allowed value;
Stage 5 (judge mean 2.50): rebuilt at documented approx 70x90 ft
(21.3x27.4 m) overall inside the outline, south-anchored so the H fits
the outline's southern/western edges; placement within the too-big
outline is estimated and footprintProblem too-big stands. South
side windows removed (central four lights only), west entrance
enlarged. Held pending re-judge. Local
frame u=east, v=north; origin = footprint ring vertex-mean, never
NRHP point. No arguments; writes candidate.gltf and rounds/stage-5.gltf
(byte-identical; rounds/stage-1..3 preserved untouched). No generic generator,
no photo textures, no Mapillary (panoramas found were >200 m away)."""
FOOTPRINTS=[{'gersId': '0ae9e0ef-3576-4208-b1d9-87d7f88d90d3', 'version': 2, 'outline': [[-110.7609347, 43.478145], [-110.7609311, 43.4784046], [-110.7609705, 43.4784049], [-110.7609702, 43.4784264], [-110.7610653, 43.4784271], [-110.7610656, 43.4784056], [-110.7610985, 43.4784059], [-110.761104, 43.4780177], [-110.7608182, 43.4780156], [-110.7608177, 43.4780482], [-110.760749, 43.478048], [-110.7607456, 43.4781142], [-110.7607631, 43.4781141], [-110.7607627, 43.4781437], [-110.7609347, 43.478145]]}]
import sys
from pathlib import Path
REF="03001253"; NAME="Huff Memorial Library"
GERS="0ae9e0ef-3576-4208-b1d9-87d7f88d90d3"
ANG=0; EAVE=3.6; TOTAL=6.4
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.3, 0.26, 0.23, 1]; ACCENT=[0.16, 0.2, 0.24, 1]
TEXTURE="clapboard"
ANCHOR=(-110.76091401428572, 43.47822292857143)
WKB="0103000000010000000f00000010b97427b3b05bc07adff8da33bd454098405b18b3b05bc0c3a0a75c3cbd454021ae9cbdb3b05bc082df2b5f3cbd4540c28e5abcb3b05bc081c586133dbd4540b5673b4bb5b05bc0930266193dbd454014877d4cb5b05bc0941c0b653cbd454038a27bd6b5b05bc0525b8f673cbd4540b5368dedb5b05bc05f341aaf2fbd4540e7ccd13eb1b05bc0297d7c9d2fbd4540f3edb83cb1b05bc0b274f4ae30bd4540bedd921cb0b05bc088f546ad30bd4540dc24500eb0b05bc069609ad832bd45403ba0b657b0b05bc0d4a0c3d732bd454011210956b0b05bc0eb2411d033bd454010b97427b3b05bc07adff8da33bd4540"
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
    s.B.c=(-8.0,-9.0)
    def winx(y,x,w,h0,h1,kind="rect"):
        s.win(((x-w/2-0.7,y),(x+w/2+0.7,y)),0.5,w,h0,h1,kind)
    def winy(x,y,w,h0,h1,kind="rect"):
        s.win(((x,y-w/2-0.7),(x,y+w/2+0.7)),0.5,w,h0,h1,kind)
    # Stage-5 massing at documented overall dimensions inside the
    # too-big outline: total v -22.7..4.7 = 27.4 m (90 ft west),
    # u -15.1..6.2 = 21.3 m (70 ft) to the south-wing east end.
    # North wing east end is truncated at the outline edge (-1.6);
    # placement is estimated, anchor/FOOTPRINTS unchanged.
    NORTH=(-15.1,-1.6,-4.5,4.7)    # ~30 ft west gable
    SOUTH=(-15.1,6.2,-22.7,-13.6)
    CONN=(-13.9,-4.0,-13.6,-4.5)   # spine, recessed west and east
    for (u0,u1,v0,v1) in (NORTH,SOUTH,CONN):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(*NORTH,EAVE,6.4,axis="u",over=0.45)
    s.roof_gable(*SOUTH,EAVE,6.4,axis="u",over=0.45)
    s.roof_gable(*CONN,3.45,5.7,axis="v",over=0.4)
    # Enlarged decorative entrance gable/bay on the west front.
    s.box(-14.7,-13.8,-11.7,-6.4,0,3.35,"wall")
    s.roof_gable(-14.7,-13.8,-11.7,-6.4,3.35,5.05,axis="u",over=0.35)
    s.chimney(-6.0,0.1,5.2,7.3,w=0.85,mat="accent")
    # West front: large paired nine-light doors, 8-over-8 flankers on
    # the recessed connector, symmetrical wing windows + gable lights.
    winy(-14.7,-9.05,2.6,0.3,2.85,"door")
    for y in (-12.75,-5.35): winy(CONN[0],y,1.5,0.95,2.95)
    for y in (-2.1,2.3): winy(NORTH[0],y,1.5,0.95,2.95)
    for y in (-20.4,-15.9): winy(SOUTH[0],y,1.5,0.95,2.95)
    winy(NORTH[0],0.1,1.1,4.2,5.4)
    winy(SOUTH[0],-18.15,1.1,4.2,5.4)
    s.steps(((-14.7,-11.2),(-14.7,-6.9)),0.5,w=3.8,top=0.3,n=2)
    # North elevation: recessed paired entry, six-light flankers,
    # paired double-hung windows, stoop/four steps, plaques, ramp.
    winx(NORTH[3],-8.35,2.2,0.45,2.8,"door")
    for x in (-11.0,-5.7): winx(NORTH[3],x,0.85,1.0,2.9)
    for x in (-13.2,-3.5): winx(NORTH[3],x,1.7,1.0,2.9)
    s.steps(((-10.9,NORTH[3]),(-5.8,NORTH[3])),0.5,w=3.4,top=0.45,n=4)
    s.box(-5.15,-4.15,NORTH[3],NORTH[3]+0.12,1.5,2.15,"accent")
    s.box(-9.05,-7.65,NORTH[3],NORTH[3]+0.12,3.0,3.45,"accent")
    s.box(-13.2,-11.0,NORTH[3]+0.2,NORTH[3]+1.35,0,0.42,"trim")
    s.rail(((-13.1,NORTH[3]+1.25),(-11.1,NORTH[3]+1.25)),0.42,1.25,n=5)
    # South elevation ONLY: four recessed vertical fixed lights in
    # the centre, basement windows beneath, no side windows.
    for x in (-7.6,-5.5,-3.4,-1.3):
        winx(SOUTH[2],x,1.0,1.05,3.1)
        winx(SOUTH[2],x,0.85,0.18,0.75)
    # East rear: south-wing window, connector four metal windows +
    # service exit, north-wing window.
    winy(SOUTH[1],-18.15,1.4,1.0,2.9)
    for y in (-12.5,-10.7,-8.9,-7.1): winy(CONN[1],y,1.15,1.25,2.75)
    winy(CONN[1],-5.3,1.05,0.15,2.45,"door")
    winy(NORTH[1],0.1,1.4,1.0,2.9)
    # Materials: log courses, concrete foundation, exposed purlins
    # on the south wing west gable only (larger, log-tone), extruding
    # log crowns framing the south centre.
    for (u0,u1,v0,v1) in (NORTH,SOUTH,CONN):
        s.band(u0,u1,v0,v1,0,0.55,mat="trim",off=0.09)
        for k in range(1,6):
            s.band(u0,u1,v0,v1,0.55*k+0.25,0.55*k+0.34,mat="accent",off=0.035)
    for y,h in ((-21.3,4.35),(-19.7,4.95),(-18.15,5.35),(-16.6,4.95),(-15.0,4.35)):
        s.box(SOUTH[0]-0.65,SOUTH[0]+0.1,y-0.14,y+0.14,h,h+0.28,"wall")
    for x in (-8.9,0.0):
        for k in range(6):
            s.box(x-0.28,x+0.28,SOUTH[2]-0.34,SOUTH[2]+0.05,0.45+0.52*k,0.78+0.52*k,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Single-story log H-plan rebuilt stage 5 at documented approx 70x90 ft inside too-big outline (placement estimated); eave 3.6 m, wing ridges 6.4 m photo-estimated; pending re-judge (stage-3 mean 2.50).", photo_credit="NRHP nomination Photos PDF")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
