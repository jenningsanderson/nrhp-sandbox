#!/usr/bin/env python3
"""South Torrington Union Pacific Depot, U.S. 85, Torrington (74002025),
now Homesteaders Museum. Evidence: nomination Section 7 + Photos (1974/75,
west/main face and SW corner). Spanish Mission passenger/freight depot
(1926, Gilbert Stanley Underwood), N-S axis, documented 115 ft long x 23 ft
wide (35.1 x 7.0 m); north and south ends one story, south-central portion
two stories (agent living quarters); reinforced concrete with red-brick trim
(quoins, random pattern), colored-slate roof; bay window mid-west face;
Greek-reminiscent front-door framing with 'Union Pacific System' plaque;
100 ft elevated wooden loading dock attached at north end; tracks/brickyard
west. Photos: steep gable roof along axis, dormers on west slope of
2-story section, brick base/wainscot, tall chimneys, pedimented entry.
Match: top candidate f29ecd03 named 'Homesteaders Museum' (the depot's
current use; NRHP point 4.7 m from it) but its 4,637 m2 / ~208 m outline is
the museum GROUNDS, not the building - footprintProblem: identity accepted,
geometry rejected as building footprint. Adjacent E-W/square candidates
a7b15df5/e910b732 are other museum buildings (wrong axis/size), rejected.
Model built at documented 115x23 ft, centred on the NRHP point, offset
+72.5 m u / -12.8 m v from the grounds-polygon vertex-mean anchor.
Local u north, v west (main face +v). No arguments; writes candidate.gltf."""
FOOTPRINTS=[
 {'gersId': 'f29ecd03-ab93-4c8d-a39a-0919c99c1757', 'version': 1, 'outline': [[-104.1837688, 42.0485096], [-104.1840607, 42.0484951], [-104.1839111, 42.0472085], [-104.1838434, 42.0466297], [-104.183717, 42.0466365], [-104.183613, 42.0471997], [-104.1837688, 42.0485096]]},
]
import math, sys
from pathlib import Path
REF="74002025"; NAME="South Torrington Union Pacific Depot"
GERS="f29ecd03-ab93-4c8d-a39a-0919c99c1757"
ANG=90.0; EAVE=3.9; TOTAL=8.8
WALL=[0.78,0.70,0.58,1]; ROOF=[0.36,0.38,0.36,1]  # concrete/stucco tan / colored slate
ACCENT=[0.46,0.28,0.21,1]; TEXTURE="ashlar"  # softened red-brick trim/base; dark sash
ANCHOR=(-104.183819,42.04744651666667)
WKB="010300000001000000070000009c8136dec20b5ac062c5049035064540a6be87a6c70b5ac01442621635064540c5f70f33c50b5ac0efcb99ed0a06454078a51b17c40b5ac0da4246f6f705454008aef204c20b5ac06326512ff8054540b587bd50c00b5ac0c5f0c7a30a0645409c8136dec20b5ac062c5049035064540"
CU,CV=72.45,-12.83  # NRHP point offset from grounds anchor, in uv
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u+CU,v+CV)
# documented 35.1 long (u south -17.55..north +17.55) x 7.0 wide (v west +3.5)
U0,U1,V0,V1=-17.55,17.55,-3.5,3.5
TWO0,TWO1=-11.0,1.0  # south-central two-story section

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: one-story north freight + south ends, two-story
    # south-central block, steep slate gables along u, chimneys, north dock.
    s.walls(U0,TWO0,V0,V1,0,EAVE)
    s.roof_gable(U0,TWO0,V0,V1,EAVE,6.4,axis="u",over=0.45,gable="wall")
    s.walls(TWO0,TWO1,V0,V1,0,6.1)
    s.roof_gable(TWO0,TWO1,V0,V1,6.1,TOTAL,axis="u",over=0.45,gable="wall")
    s.walls(TWO1,U1,V0,V1,0,EAVE)
    s.roof_gable(TWO1,U1,V0,V1,EAVE,6.4,axis="u",over=0.45,gable="wall")
    s.chimney(-13.5,0,5.6,8.3,w=0.9,mat="wall")
    s.chimney(9.0,0,5.6,7.6,w=0.8,mat="wall")
    # 100 ft elevated wooden loading dock: OPEN platform on posts, thin deck,
    # no solid sides (stage-5 fix; was a 14 m solid slab).
    s.box(U1,U1+30.0,-2.6,2.6,1.0,1.18,"accent")           # wooden deck ~30 m
    for du in (1.0,4.0,7.0,10.0,13.0,16.0,19.0,22.0,25.0,28.5):
        for v in (-2.3,2.3):
            s.box(U1+du-0.11,U1+du+0.11,v-0.11,v+0.11,0,1.0,"accent")  # posts
        s.box(U1+du-0.09,U1+du+0.09,-2.6,2.6,0.82,1.0,"accent")        # cross beam
    # Openings/features: west main face entry+bay window, dormers,
    # freight doors north, waiting-room windows, east windows, end doors.
    # pedimented entry on west face of two-story section (u=-7)
    s.win(((-8.6,V1),(-5.4,V1)),0.5,1.7,0.25,3.15,"door")
    for u in (-8.35,-5.65):
        s.box(u-0.22,u+0.22,V1,V1+0.34,0.25,3.6,"trim")
    s.box(-8.8,-5.2,V1,V1+0.42,3.6,4.05,"trim")           # plaque entablature
    s.roof_gable(-8.9,-5.1,V1-0.05,V1+0.55,4.05,4.75,axis="v",over=0.05,gable="trim")
    s.steps(((-8.6,V1),(-5.4,V1)),0.5,w=2.4,top=0.25,n=2)
    # bay window west, north of entry (agent office lookout)
    s.walls(-3.4,-0.6,V1,V1+0.95,0.55,3.35)
    s.box(-3.65,-0.35,V1-0.1,V1+1.15,3.35,3.62,"roof")
    s.win(((-3.4,V1+0.95),(-0.6,V1+0.95)),0.5,2.0,1.15,3.1,"rect")
    # west windows: south end, waiting room, freight end
    for u in (-15.5,-13.0,4.5,8.0,11.5):
        s.win(((u-1.2,V1),(u+1.2,V1)),0.5,1.15,1.35,3.25,"rect")
    s.win(((14.2,V1),(17.2,V1)),0.5,2.2,0.35,3.3,"door")  # freight door west
    # upper windows west two-story + dormers on west slope
    for u in (-9.5,-4.5):
        s.win(((u-1.1,V1),(u+1.1,V1)),0.5,1.05,4.35,5.85,"rect")
    for u in (-8.6,-4.2):  # two dormers visible in west photo (third removed stage 5)
        s.dormer(u,V1-0.35,"N",5.55,w=1.05,h=1.25,depth=1.5)  # window faces +v (west)
    # east face windows/doors
    for u in (-15.0,-9.0,-4.0,5.0,9.5,13.0):
        s.win(((u+1.2,V0),(u-1.2,V0)),0.5,1.15,1.35,3.25,"rect")
    s.win(((15.6,V0),(12.8,V0)),0.5,2.0,0.35,3.3,"door")  # freight door east (dock spur)
    for u in (-8.5,-3.5):
        s.win(((u+1.1,V0),(u-1.1,V0)),0.5,1.05,4.35,5.85,"rect")
    # south + north end doors/windows
    s.win(((U0,V1),(U0,V0)),0.5,1.2,0.25,2.9,"door")
    s.win(((U1,V0),(U1,V1)),0.5,2.0,1.05,3.4,"door")      # onto loading dock
    # Materials/refinement: red-brick base/wainscot + quoin bands at
    # section breaks/corners, eave trim, brick lintel bands.
    s.band(U0,U1,V0,V1,0,0.9,mat="accent",off=0.05)       # brick base (dark trim mat)
    # brick-red quoins: use wall-dark boxes at corners/breaks
    for u in (U0+0.25,U1-0.25):  # corner quoins only, narrower/less regular
        for v in (V0+0.25,V1-0.25):
            s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.9,3.9,"accent")
    s.band(TWO0,TWO1,V0,V1,4.0,4.18,mat="accent",off=0.05) # belt course 2-story
    s.band(U0,U1,V0,V1,3.62,3.9,mat="trim",off=0.12)       # eave trim one-story
    s.band(TWO0,TWO1,V0,V1,5.82,6.1,mat="trim",off=0.12)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story eave 3.9 m/ridge 6.4 m, two-story eave 6.1 m/ridge 8.8 m from Photos; plan documented 115x23 ft.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprintProblem: f29ecd03 is Homesteaders Museum grounds polygon (4637m2), not depot footprint; model at documented 115x23ft centred on NRHP point; anchor unverified"}))
