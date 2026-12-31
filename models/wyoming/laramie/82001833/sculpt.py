#!/usr/bin/env python3
"""William Sturgis House, 821 E. 17th St., Cheyenne (82001833).
Evidence read/seen: NPS nomination Section 7 + Photos in shared Wyoming
NPS cache (fetched 2026-12-31; south+east, north bay detail, east+north,
west+south). 2-1/2 story Shingle-style residence, L-shaped plan with the
corner of the L on the southwest; first story stucco over brick, second
and third stories fishscale shingles and clapboard; large turn-of-the-
century addition on the east facade; Keylock asphalt shingle roofs,
basically gabled with various gables/dormers intersecting the main
north-south gable, brick corbelled chimneys; original mostly double-hung
windows, irregular fenestration. West facade primary: slightly advanced
southwest section flanked by segmented arches over double-hung windows,
entry amid double-hung windows, two gables framing the facade, single-
story north-end section with large picture window and eyelid dormer.
North facade: bay window with pointed roof at the west corner, glassed-
in porch at the east corner curving to the east facade, oriel window
with conical roof and base between. East facade: large gable addition,
inside of the L with irregular fenestration and three entrances. South
facade: large second-story pent-shaped dormer, one-story bay projection.
Match: top candidate 47d09a3d v2 named "William Sturgis House"
(OSM+Microsoft ML, 352.6 m2, height 5.88 m, dist 3.3 m, score 52.1);
outline 19.2x22.7 m with NE notch tracks the L plan + east addition.
footprintProblem: none. Local frame ANG=26 (Cheyenne grid): u NE, v NW;
west primary face u=-9.5/-6.4, south v=-11.3, north v=11.0.
Stages 1 massing/roofs, 2 openings/features, 3 stucco/shingle bands.
No generator, no photo textures, no Mapillary. Stage 5 fix (judge
stage-3 HELD 2.8): steep intersecting gables, stucco/fishscale palette
split, glazed oriel/bay, tall brick corbelled chimneys. Pending re-judge."""
FOOTPRINTS=[{'gersId': '47d09a3d-bd07-42fe-936a-dd87a6088ebc', 'version': 2, 'outline': [[-104.8058599, 41.1370681], [-104.8059317, 41.1371699], [-104.8060645, 41.1371168], [-104.8060133, 41.1370441], [-104.8060517, 41.1370288], [-104.8059781, 41.1369244], [-104.8057803, 41.1370035], [-104.8058334, 41.1370787], [-104.8058599, 41.1370681]]}]
REF="82001833"; NAME="William Sturgis House"
GERS="47d09a3d-bd07-42fe-936a-dd87a6088ebc"
WALL=[0.74,0.66,0.54,1]; ROOF=[0.28,0.26,0.24,1]; ACCENT=[0.40,0.25,0.20,1]  # stucco / brick+glazing; trim=pale fishscale
TEXTURE="clapboard"; ANG=26; EAVE=7.6; TOTAL=12.8
ANCHOR=(-104.8059391, 41.1370543)
WKB="010300000001000000090000001aea663593335ac095698f728b914440d2938d6294335ac0703f85c88e914440dd7d8e8f96335ac0b8dd150b8d91444007e9ceb895335ac00cce3ba98a914440a798de5996335ac0194ee3288a914440b4322b2595335ac020031ebd86914440b51089e791335ac001f8a7548991444091c140c692335ac036bd7acb8b9144401aea663593335ac095698f728b914440"
NOTE="2-1/2 story shingle style, stucco first story, pale fishscale above; stage-5 eave 7.6 m, ridge 12.4 m, chimneys 12.8 m estimated from photos vs Overture height 5.88 m; pending re-judge (see README)."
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
MAIN=(-6.4,6.4,-2.0,11.0); SW=(-9.5,-6.4,-11.3,2.0); EAST=(-6.4,9.5,-11.3,-2.0)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0.0,0.0)
    # Stage 1 massing: main N-S block, southwest wing, one-story south/
    # east addition, intersecting gables, north bay + oriel, glass porch.
    # Palette split (stage 5): warm stucco first story (wall), pale
    # fishscale/clapboard upper stories (trim) -- the Shingle-style read.
    for rect,top in ((MAIN,EAVE),(SW,6.8)):
        pts=[(rect[0],rect[2]),(rect[1],rect[2]),(rect[1],rect[3]),(rect[0],rect[3])]
        s.prism(pts,0,3.55,mat="wall"); s.prism(pts,3.55,top,mat="trim")
    s.prism([(EAST[0],EAST[2]),(EAST[1],EAST[2]),(EAST[1],EAST[3]),(EAST[0],EAST[3])],0,3.6,mat="wall")
    s.roof_gable(*MAIN,EAVE,12.4,axis="v",over=0.5,gable="trim")  # steep main N-S gable
    # Two steep cross-gables framing the west primary facade, their pale
    # fishscale triangles breaking the eaves (photos W+S, E+N).
    s.roof_gable(-9.8,-0.5,-9.6,-3.8,6.8,10.4,axis="u",over=0.45,gable="trim")
    s.roof_gable(-7.3,0.5,6.2,11.0,EAVE,11.3,axis="u",over=0.45,gable="trim")
    s.roof_gable(*SW,6.8,10.1,axis="v",over=0.45,gable="trim")
    s.roof_hip(*EAST,3.6,5.4,3.2,over=0.4)
    s.cyl(-6.1,10.7,1.65,0,3.55,mat="wall",seg=14)                # north-west bay
    s.cyl(-6.1,10.7,1.65,3.55,7.4,mat="trim",seg=14)
    s.cone(-6.1,10.7,2.0,7.4,10.1,mat="roof",seg=14)              # pointed bay roof
    s.cyl(-2.6,11.3,1.4,3.9,7.0,mat="trim",seg=14)                # oriel, fishscale-clad
    s.cone(-2.6,11.3,1.7,7.0,8.9,mat="roof",seg=14)               # conical oriel roof
    for i,(r,h0,h1) in enumerate(((1.38,3.35,3.95),(1.08,2.85,3.4),(0.74,2.4,2.9),(0.38,2.0,2.45))):
        s.cyl(-2.6,11.3,r,h0,h1,mat="trim" if i%2==0 else "wall",seg=14)  # stepped conical base
    s.box(4.4,6.45,8.6,11.25,0,3.4,"wall")                        # glassed-in porch, NE
    s.roof_hip(4.4,6.45,8.6,11.25,3.4,4.5,0.9,over=0.3)
    s.box(-9.6,-6.3,-11.65,-8.4,3.35,4.55,"trim")                 # eyelid dormer mass, S end
    s.roof_shed_v(-9.6,-6.3,-11.65,-8.4,4.55,5.05,over=0.3)
    if stage<2: return s
    # Stage 2 openings. West primary facade: segmented-arch pair, entry
    # amid double-hungs, upper rectangular windows, picture window S end.
    for v in (-8.6,-5.6):
        win(s,-9.5,v,1.05,0.9,3.3,kind="arch",face="W")
        win(s,-9.5,v,0.95,4.3,6.4,face="W")
    win(s,-9.5,-1.2,1.25,0.25,2.9,kind="door",face="W")
    for v in (-2.9,0.6,3.2,5.6,8.8):
        u=-9.5 if v<2 else -6.4
        win(s,u,v,0.95,0.9,3.2,face="W"); win(s,u,v,0.95,4.4,6.9,face="W")
    win(s,-7.95,-11.3,2.7,0.65,3.25)                              # large picture window
    win(s,-7.95,-11.65,1.9,3.55,4.45,kind="arch")                 # eyelid dormer window
    # South facade: one-story bay projection windows + pent dormer above.
    for u in (-3.5,0.5,4.5,7.8): win(s,u,-11.3,1.15,0.9,3.1)
    s.box(-2.9,2.9,-6.4,-2.0,5.2,8.6,"trim")                     # large pent dormer, breaking S eave
    s.roof_shed_v(-2.9,2.9,-6.4,-2.0,8.6,9.5,over=0.35)
    for u in (-1.7,0.0,1.7): win(s,u,-6.4,1.05,5.75,8.25)
    # North facade: bay/oriel/glass-porch glazing, upper windows.
    # Glazed curved fronts: window planes on/just outside the cylinder
    # surface, angled side lights tangent to the bay/oriel curve.
    for du in (-0.95,0.0,0.95):
        win(s,-6.1+du,12.42,0.72,1.0,3.2,face="N"); win(s,-6.1+du,12.42,0.72,4.35,6.95,face="N")
        win(s,-2.6+du,12.76,0.68,4.3,6.7,face="N")
    s.win(((-7.85,11.35),(-7.05,12.25)),0.5,0.7,4.35,6.95)       # bay angled lights
    s.win(((-5.15,12.25),(-4.35,11.35)),0.5,0.7,4.35,6.95)
    s.win(((-4.15,11.9),(-3.45,12.65)),0.5,0.62,4.3,6.7)         # oriel angled lights
    s.win(((-1.75,12.65),(-1.05,11.9)),0.5,0.62,4.3,6.7)
    for u in (4.85,5.65,6.15): win(s,u,11.25,0.72,0.65,3.05,face="N")  # glass porch, N
    for v in (9.3,10.4): win(s,6.45,v,0.85,0.65,3.05,face="E")   # glass porch curving E
    win(s,1.8,11.0,0.95,4.4,6.9,face="N"); win(s,1.8,11.0,0.95,0.9,3.2,face="N")
    # East facade: addition doors/windows, inside-of-L entrances, upper
    # main windows and dormers intersecting the main gable.
    for v in (-9.5,-6.5,-3.5):
        win(s,9.5,v,1.15,0.85,3.05,face="E")
    win(s,9.5,-8.0,1.15,0.2,2.8,kind="door",face="E")
    for u in (-4.0,0.0,4.0):
        win(s,u,-2.0,1.1,0.2,2.8,kind="door",face="N")
    for v in (0.5,4.0,7.5):
        win(s,6.4,v,0.95,4.4,6.9,face="E"); win(s,6.4,v,0.95,0.9,3.2,face="E")
    s.dormer(5.2,2.2,"E",7.9,w=1.3,h=1.7,depth=1.6)
    s.dormer(5.2,6.0,"E",7.9,w=1.3,h=1.7,depth=1.6)
    s.dormer(-5.2,4.5,"W",7.9,w=1.3,h=1.7,depth=1.6)
    s.chimney(0.5,8.6,9.5,12.8,w=1.3,mat="accent")                # tall brick corbelled stacks
    s.chimney(-7.9,-4.5,8.2,11.2,w=1.15,mat="accent")
    if stage<3: return s
    # Stage 3 materials: stucco first-story band, fishscale course lines
    # above, eave trim, chimney corbel caps.
    for rect,top in ((MAIN,EAVE),(SW,6.8)):
        s.band(*rect,3.42,3.68,mat="wall",off=0.14)               # stucco/fishscale division
        h=4.05
        while h<top-0.25:                                         # fishscale coursing lines
            s.band(*rect,h,h+0.09,mat="wall",off=0.07); h+=0.52
        s.band(*rect,top-0.42,top,mat="wall",off=0.2)             # eave trim shadow
    s.band(*EAST,0,0.7,mat="trim",off=0.1)
    s.band(*EAST,3.3,3.6,mat="trim",off=0.18)
    for (u,v,h,w) in ((0.5,8.6,12.8,1.3),(-7.9,-4.5,11.2,1.15)):  # stepped corbel caps, brick
        s.box(u-w/2-0.16,u+w/2+0.16,v-w/2-0.16,v+w/2+0.16,h-0.85,h-0.55,"accent")
        s.box(u-w/2-0.28,u+w/2+0.28,v-w/2-0.28,v+w/2+0.28,h-0.55,h-0.22,"accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # are the judged package, preserved byte-for-byte.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
