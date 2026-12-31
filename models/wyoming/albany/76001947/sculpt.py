#!/usr/bin/env python3
"""Libby Lodge (Snowy Range Lodge), Centennial vicinity (76001947).
Evidence read/seen: NPS nomination Section 7 + Photos (SE two-story porch
view; west/pond view with gable end + lower wing), fetched cache-first
sequentially to shared Wyoming NPS cache 2026-12-30 (200s, no 429).
Two-to-three-story log lodge, basic rectangle with southeast face at an
oblique angle to the E-W central portion; short leg north ~20 ft from NW
corner, three smaller one-story additions (two north, one west); full
three-story cobblestone chimney on east face like a pilaster/buttress;
log porch along south + southeast faces, second porch from second story
of SE face; main entrance south to lobby/dining, kitchen in NW leg,
15 dormitory rooms + suite on second floor, third floor on SE portion.
Photos: dark horizontal logs, white corner boards/window trim, steep
gable roof with south dormer, rustic log porch posts/rails, stone base.
Match: sole candidate e8c43692 v2 named 'Snowy Range Lodge' (score 34.0,
6.0 m, 326.1 m2, height 4.44 m); outline's oblique SE face + NW leg match
Section 7 form. Identity/form firm, footprintProblem: none (single value).
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (=stage 3) + rounds/stage-1..3.gltf. No generic generator,
no photo textures, no Mapillary. PENDING-JUDGE."""
FOOTPRINTS=[
 {'gersId': 'e8c43692-6a51-417d-b260-ab05e03a2252', 'version': 2, 'outline': [[-106.1728869, 41.3223683], [-106.1729318, 41.3222299], [-106.172702, 41.3221878], [-106.172679, 41.3221493], [-106.172574, 41.3221847], [-106.1726235, 41.3222675], [-106.1728368, 41.3223066], [-106.1728207, 41.3223562], [-106.1728869, 41.3223683]]},
]
import math, sys
from pathlib import Path
REF="76001947"; NAME="Libby Lodge"
GERS="e8c43692-6a51-417d-b260-ab05e03a2252"
ANG=0; EAVE=6.4; TOTAL=9.4
WALL=[0.44,0.32,0.21,1]; ROOF=[0.38,0.33,0.27,1]; ACCENT=[0.15,0.11,0.08,1]; TEXTURE="clapboard"
ANCHOR=(-106.1727568,41.3222563)
WKB="01030000000100000009000000095a3794108b5ac031e24c5d43a944400f5c8a50118b5ac08d2551d43ea944400b7db08c0d8b5ac0c91528733da944402f6d382c0d8b5ac0f3f631303ca94440f488d1730b8b5ac0c3e226593da9444059c16f430c8b5ac02788ba0f40a94440e6e214c20f8b5ac07924b95741a9444099a48d7e0f8b5ac0d854ccf742a94440095a3794108b5ac031e24c5d43a94440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local u east / v north. Main E-W block + oblique SE portion (prism),
# NW leg north, one-story west addition; east cobblestone chimney.
MX0,MX1,MY0,MY1=-11.0,8.0,-7.0,4.0
SE=[(3.0,-7.0),(14.8,-8.2),(11.0,1.4),(6.0,3.2)]
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: 2-3 story log main + SE oblique third-floor portion
    s.walls(MX0,MX1,MY0,MY1,0,EAVE,mat="wall")
    s.roof_gable(MX0,MX1,MY0,MY1,EAVE,TOTAL,axis="u",over=0.55)
    # Stage 5 (judge fix 1): SE oblique portion raised to show its third
    # floor; prism walls are the oblique faces themselves (no wedge).
    s.prism(SE,0,7.6,mat="wall")
    s.roof_hip(4.0,13.6,-7.9,2.3,7.6,9.15,inset=2.9,over=0.4)
    # NW leg (kitchen/washroom/storeroom), lower
    s.walls(-13.2,-6.8,3.2,12.0,0,4.3,mat="wall")
    s.roof_gable(-13.2,-6.8,3.2,12.0,4.3,6.3,axis="v",over=0.45)
    # One-story west addition + small north addition
    s.walls(-14.6,-11.0,-3.5,3.2,0,3.0,mat="wall")
    s.roof_gable(-14.6,-11.0,-3.5,3.2,3.0,4.3,axis="v",over=0.4)
    s.walls(-4.5,0.5,4.0,7.2,0,3.0,mat="wall")
    s.roof_shed_v(-4.5,0.5,4.0,7.2,3.7,3.0,over=0.35)
    # Second one-story north addition (Section 7: two north, one west; fix 4)
    s.walls(0.9,4.9,4.0,6.9,0,3.0,mat="wall")
    s.roof_shed_v(0.9,4.9,4.0,6.9,3.7,3.0,over=0.35)
    # Stage 5 (judge fix 2): east chimney massive + battered in three
    # tapering tiers, cobblestone grey-brown (roof mat), full 3 stories.
    s.box(11.3,13.7,-1.1,1.7,0,3.4,mat="roof")
    s.box(11.6,13.45,-0.85,1.45,3.4,6.8,mat="roof")
    s.box(11.9,13.25,-0.6,1.2,6.8,9.9,mat="roof")
    s.box(11.75,13.4,-0.75,1.35,9.9,10.15,mat="trim")  # cap slab
    s.chimney(-8.5,0.5,8.0,10.0,w=0.75,mat="trim")
    s.cyl(5.5,-1.0,0.16,8.6,10.1,mat="accent",seg=8)  # stovepipe, photo
    if stage<2: return s
    # Stage 2 openings: regular white-trimmed sash (dark sash, trim surround
    # from win()), main entrance south, dormer, gable windows
    south=((MX1,MY0),(MX0,MY0)); north=((MX0,MY1),(MX1,MY1))
    west=((MX0,MY1),(MX0,MY0)); east=((MX1,MY0),(MX1,MY1))
    for t in (0.12,0.30,0.68,0.86):
        s.win(south,t,1.05,0.9,2.7); s.win(south,t,1.05,3.9,5.7)
    s.win(south,0.50,1.25,0.15,2.85,kind="door")
    for t in (0.18,0.42,0.66,0.88):
        s.win(north,t,1.0,0.9,2.7); s.win(north,t,1.0,3.9,5.7)
    for t in (0.30,0.70):
        s.win(west,t,1.0,0.9,2.7); s.win(west,t,1.0,3.9,5.7)
    s.win(west,0.5,0.85,7.0,8.4)  # gable window, pond photo
    # Oblique SE face windows (both floors + third floor)
    se=((14.8,-8.2),(11.0,1.4)); ss=((3.0,-7.0),(14.8,-8.2))
    for t in (0.22,0.50,0.78):
        s.win(se,t,1.15,0.9,2.7); s.win(se,t,1.15,3.9,5.7); s.win(se,t,1.0,6.15,7.35)
    for t in (0.35,0.70):
        s.win(ss,t,1.15,0.9,2.7); s.win(ss,t,1.15,3.9,5.7); s.win(ss,t,1.0,6.15,7.35)
    # White floor bands on SE oblique + south faces (photo trim, fix 3)
    for seg in (se,ss):
        for z in (3.05,5.95):
            s.B.strip(s.T(*seg[0]),s.T(*seg[1]),z,z+0.22,"trim",0.10)
    # NW leg + additions
    lw=((-13.2,12.0),(-13.2,3.2)); ln=((-13.2,12.0),(-6.8,12.0))
    for t in (0.25,0.55,0.85): s.win(lw,t,0.95,0.9,2.6)
    s.win(ln,0.5,0.95,0.9,2.6); s.win(ln,0.5,0.8,4.6,5.6)
    s.win(((-14.6,3.2),(-14.6,-3.5)),0.5,0.95,0.9,2.5)
    s.dormer(-1.5,-6.1,"S",6.0,w=2.5,h=2.2,depth=2.1)  # south dormer enlarged to photo proportion (fix 4)
    # Two-level log porch along south + SE faces: decks, posts, rails, roofs
    s.box(-9.5,7.5,-9.8,-7.0,0,0.35,mat="trim")          # stone-base deck
    s.box(-9.5,7.5,-9.8,-7.0,3.25,3.45,mat="wall")       # upper deck
    s.roof_shed_v(-9.5,7.5,-9.9,-6.9,5.55,6.25,over=0.3)
    for u in (-9.2,-5.5,-1.8,1.9,5.6,7.2):
        s.column(u,-9.45,0.35,3.25,r=0.17,mat="wall")
        s.column(u,-9.45,3.45,5.55,r=0.16,mat="wall")
    s.rail(((-9.2,-9.45),(7.2,-9.45)),0.35,1.25,n=16)
    s.rail(((-9.2,-9.45),(7.2,-9.45)),3.45,4.35,n=16)
    s.steps(((-9.5,-10.15),(7.5,-10.15)),0.56,w=2.4,top=0.35,n=2)
    # Stage 5 (judge fix 1): SE porch as OPEN two-level strip along the
    # oblique face only -- thin decks, posts, rails, shed roof. The old
    # capped prism was the solid dark wedge swallowing this face.
    deck=[(14.8,-8.2),(16.0,-8.55),(13.0,1.95),(11.0,1.4)]
    s.prism(deck,0.0,0.35,mat="trim",cap="trim")       # stone-base lower deck
    s.prism(deck,3.25,3.45,mat="wall",cap="wall")      # upper deck slab only
    outer=((16.0,-8.55),(13.0,1.95))
    for tt in (0.03,0.30,0.55,0.80,0.97):
        u=outer[0][0]+(outer[1][0]-outer[0][0])*tt
        v=outer[0][1]+(outer[1][1]-outer[0][1])*tt
        s.column(u,v,0.35,3.25,r=0.18,mat="wall")
        s.column(u,v,3.45,5.6,r=0.17,mat="wall")
        s.cyl(u,v,0.25,3.25,3.48,mat="trim",seg=10)
    s.rail(outer,0.35,1.25,n=10)
    s.rail(outer,3.45,4.35,n=10)
    # Shed roof over upper SE porch, sloping out from the oblique wall
    s.B.roof_quad("roof",(s.T(16.25,-8.7),5.55),(s.T(13.25,2.1),5.55),
                  (s.T(10.9,1.5),6.25),(s.T(14.7,-8.3),6.25))
    s.B.strip(s.T(16.25,-8.7),s.T(13.25,2.1),5.30,5.58,"trim",0.06)
    if stage<3: return s
    # Stage 3 materials: horizontal log courses, white corner boards,
    # stone foundation/chimney coursing, eave band. Clapboard texture
    # carries the dark log wall colour.
    for z in (0.7,1.25,1.8,2.35,2.9,3.45,4.0,4.55,5.1,5.65,6.1):
        s.band(MX0,MX1,MY0,MY1,z,z+0.09,mat="accent",off=0.05)
    for z in (0.7,1.4,2.1,2.8,3.5):
        s.band(-13.2,-6.8,3.2,12.0,z,z+0.09,mat="accent",off=0.05)
        s.band(-14.6,-11.0,-3.5,3.2,z,z+0.09,mat="accent",off=0.05)
    s.band(MX0,MX1,MY0,MY1,0,0.5,mat="trim",off=0.10)     # stone foundation
    s.band(-13.2,-6.8,3.2,12.0,0,0.5,mat="trim",off=0.10)
    s.band(MX0,MX1,MY0,MY1,6.12,6.42,mat="accent",off=0.14)
    for x in (MX0,MX1):
        for y in (MY0,MY1):
            s.box(x-0.22,x+0.22,y-0.22,y+0.22,0,EAVE,mat="trim")  # white corner boards (fix 3)
    # White corner boards on SE oblique prism vertices + additions
    for x,y in SE:
        s.box(x-0.20,x+0.20,y-0.20,y+0.20,0,7.6,mat="trim")
    for x,y in ((-13.2,12.0),(-6.8,12.0),(-14.6,-3.5),(-14.6,3.2),
                (-4.5,7.2),(0.5,7.2),(0.9,6.9),(4.9,6.9)):
        s.box(x-0.17,x+0.17,y-0.17,y+0.17,0,3.6,mat="trim")
    # Log courses on SE oblique faces too
    for z in (0.7,1.8,2.9,4.0,5.1,6.2,7.1):
        s.B.strip(s.T(14.8,-8.2),s.T(11.0,1.4),z,z+0.09,"accent",0.05)
        s.B.strip(s.T(3.0,-7.0),s.T(14.8,-8.2),z,z+0.09,"accent",0.05)
    for z in (0.85,1.7,2.55,4.25,5.1,5.95,7.65,8.5,9.35):  # cobblestone coursing, light mortar lines
        s.box(11.25,13.75,-1.15,1.75,z,z+0.13,mat="trim") if z<3.4 else None
        s.box(11.55,13.5,-0.9,1.5,z,z+0.13,mat="trim") if 3.4<=z<6.8 else None
        s.box(11.85,13.3,-0.65,1.25,z,z+0.13,mat="trim") if z>=6.8 else None
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-to-three-story log lodge; stage 5 open two-level SE porch on oblique third-floor portion, battered cobblestone east chimney, white corner boards; eave 6.4 m, ridge 9.4 m; named Snowy Range Lodge footprint, none. Pending re-judge.")
if __name__=="__main__":
    import shutil
    # Stage 5 fix round: stages 1-3 retained untouched on disk;
    # candidate == rounds/stage-5.gltf. Pending re-judge.
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":None,"status":"pending-re-judge",
                "heldReason":"Stage-5 fix of HELD 3.10: SE wedge replaced by open two-level porch on oblique third-floor prism, massive battered cobblestone chimney, white corner boards/trim strengthened, NW leg + 3 additions legible, dormer enlarged; pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
