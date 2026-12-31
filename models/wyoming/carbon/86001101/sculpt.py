#!/usr/bin/env python3
"""Jack Creek Guard Station, Saratoga vicinity (86001101).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (cabin front/east end facing west, south
side facing north, sawn-log dovetail corner detail, interior stove and
yellow-brick chimney, 1984-85). Single one-room log cabin, about
14x16 ft, gabled roof extending out the front (east) to form a porch
cover 7 ft deep with no porch floor except makeshift boards; Rocky
Mountain Cabin style, Forest Service plan A-4, built 1933-34; concrete
foundation; sawn-end logs with half-dovetail notching, axe-hewn flat at
the ends for neat squared corners, chinked outside with concrete; wood
shake roof; entire exterior stained typical Forest Service California
redwood; single door on the right (north) side of the east end; small
multi-paned sliding windows in the north, east and south walls; yellow
brick chimney inside against the back (west) wall, extending through
floor and ceiling (and roof, per interior photo). Cabin faces east.
Match: top candidate e91cef51 v1 named "Jack Creek Guard Station"
(OSM, 33.9 m2, score 97.4, point-in-footprint, name-sim 1.00); in the
cabin frame (u east at 6 deg, v north) the outline is 7.3x4.6 m --
documented 16 ft cabin + 7 ft porch = 7.0 m by 14 ft = 4.3 m.
footprintProblem: none. Origin = footprint ring vertex-mean, never
NRHP point. No arguments; writes rounds/stage-1..3.gltf,
rounds/stage-5.gltf and candidate.gltf (= stage 5, byte-identical
copy). Stage 5 (fix round after the stage-3 judge, mean 3.40 HELD,
footprint none): solid porch slab replaced by a few makeshift
boards, chimney recoloured/resized as yellow brick at the west wall
with a modest cap, log-course chinking bands at photo spacing with
squared hewn corner detail, door/window sizes checked against the
east-front photo (plain texture carries the redwood colour).
No generic generator, no photo textures, no Mapillary.
Pending-rejudge, publishable false."""
FOOTPRINTS=[{'gersId': 'e91cef51-a989-4482-b13f-95a94f0123fa', 'version': 1, 'outline': [[-107.1092814, 41.2730234], [-107.1093678, 41.2730166], [-107.1093622, 41.2729751], [-107.1092758, 41.2729819], [-107.1092814, 41.2730234]]}]
import sys
from pathlib import Path
REF="86001101"; NAME="Jack Creek Guard Station"
GERS="e91cef51-a989-4482-b13f-95a94f0123fa"
ANG=6; EAVE=2.6; TOTAL=4.5
WALL=[0.42,0.24,0.16,1]; ROOF=[0.36,0.28,0.20,1]; ACCENT=[0.16,0.20,0.22,1]
TEXTURE="clapboard"
ANCHOR=(-107.1093218, 41.27299925)
WKB="0103000000010000000500000054049376fec65ac07805476ef2a24440712e0fe3ffc65ac0ef213c35f2a244405fda26cbffc65ac0a88f1bd9f0a2444042b0aa5efec65ac031732612f1a2444054049376fec65ac07805476ef2a24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Cabin u -3.65..1.25 (16 ft), porch cover u 1.25..3.65 (7 ft deep),
# width v -2.15..2.15 (14 ft). Door north side of east wall.
CABIN=(-3.65,1.25,-2.15,2.15)

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    # Stage 1 massing: log cabin block, steep shake gable carried east
    # over the open porch on two posts.
    u0,u1,v0,v1=CABIN
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(u0,3.65,v0,v1,EAVE,4.5,axis="u",over=0.3)
    for v in (-1.95,1.95):
        s.column(3.4,v,0,2.75,r=0.13,mat="wall")
    if fix:
        # No porch floor: a few makeshift boards with gaps between.
        for bv0,bv1 in ((-1.9,-1.35),(-0.55,0.0),(0.75,1.3)):
            s.box(1.45,3.45,bv0,bv1,0,0.07,"wall")
        s.box(1.7,2.9,1.55,1.95,0,0.07,"trim")
    else:
        s.box(1.25,3.65,-2.15,2.15,0,0.14,"trim")   # makeshift porch boards
    if stage<2: return s
    # Stage 2 openings/features: east door (north side) and small
    # multi-paned east window, sliding windows north and south,
    # yellow-brick chimney at the west wall through the roof.
    s.win(((1.25,0.75),(1.25,1.75)),0.5,0.95,0.07 if fix else 0.14,2.2,"door")
    s.win(((1.25,-1.55),(1.25,-0.45)),0.5,1.0,1.15,2.1,"rect")
    s.win(((-1.75,2.15),(-0.65,2.15)),0.5,1.0,1.15,2.1,"rect")
    s.win(((-0.65,-2.15),(-1.75,-2.15)),0.5,1.0,1.15,2.1,"rect")
    if fix:
        # Multi-pane subdivision bars on the small sliding windows.
        s.box(1.25,1.34,-1.53,-0.47,1.58,1.65,"trim")
        s.box(-1.73,-0.67,2.15,2.24,1.58,1.65,"trim")
        s.box(-1.73,-0.67,-2.24,-2.15,1.58,1.65,"trim")
        # Yellow-brick chimney (accent colour) through the roof at the
        # west wall, modest cap, mortar-course bands.
        s.box(-3.5,-3.0,-0.25,0.25,3.2,4.95,"accent")
        for h in (3.9,4.25,4.6):
            s.box(-3.53,-2.97,-0.28,0.28,h,h+0.05,"trim")
        s.box(-3.56,-2.94,-0.31,0.31,4.95,5.05,"trim")
    else:
        s.chimney(-3.25,0,3.4,5.05,w=0.62,mat="trim")
    if stage<3: return s
    # Stage 3 materials/refinement: concrete foundation band, squared
    # hewn log corner posts, chinking shadow bands on the long walls,
    # porch beam and gable barge trim. (Antler skull on the east gable
    # in the photo is not modelled.)
    s.band(u0,u1,v0,v1,0,0.35,mat="trim",off=0.1)
    for u in (u0,u1):
        for v in (v0,v1):
            s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"wall")
    if fix:
        # Log courses at photo spacing + alternating squared hewn
        # dovetail corner blocks.
        for h in (0.5,0.82,1.14,1.46,1.78,2.1,2.42):
            s.band(u0,u1,v0,v1,h,h+0.08,mat="trim",off=0.065)
        for i,h in enumerate((0.35,0.67,0.99,1.31,1.63,1.95,2.27)):
            for u in (u0,u1):
                for v in (v0,v1):
                    if i%2:
                        s.box(u-0.22,u+0.22,v-0.13,v+0.13,h,h+0.24,"wall")
                    else:
                        s.box(u-0.13,u+0.13,v-0.22,v+0.22,h,h+0.24,"wall")
    else:
        for h in (0.85,1.45,2.05):
            s.band(u0,u1,v0,v1,h,h+0.09,mat="trim",off=0.045)
    s.box(3.28,3.52,-2.1,2.1,2.55,2.8,"wall")
    s.box(3.6,3.78,-2.3,2.3,2.6,2.82,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented cabin about 14x16 ft with 7 ft porch cover; eave 2.6 m, ridge 4.5 m estimated from photos; chimney to 5.05 m.")
# Stage-5 materials: California-redwood stain (plain clapboard texture
# carries it), shake-toned roof, yellow-brick accent for the chimney.
SPEC5=ModelSpec(REF,NAME,GERS,[0.48,0.28,0.18,1],[0.42,0.34,0.24,1],
 [0.56,0.43,0.22,1],TEXTURE,EAVE,TOTAL,
 "Stage-5 fix: documented 14x16 ft cabin + 7 ft porch cover, no porch floor (makeshift boards); yellow-brick chimney to 5.05 m (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    # Stage 3 keeps its original candidate slug/mesh name, byte-identical.
    print(write_model(SPEC,build(3).B.g,HERE/"rounds","candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    (HERE/"rounds"/"candidate.gltf").replace(HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
