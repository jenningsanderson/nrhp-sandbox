#!/usr/bin/env python3
"""Hotel Wolf, 101 E. Bridge St., Saratoga (74002024).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30. L-shaped 2-1/2 story brick-and-frame hotel, short leg facing Bridge St north, long leg facing WY130 west; steeply gabled roof, dormers, many plain rectangular windows; frame extension south end of west leg made it approx 95 ft deep x 60 ft wide; one central rear chimney; NE saloon entrance; wooden front porch with decorative east gable; painted Hotel Wolf sign on NW brick. Photos: east+north looking SW, rear looking north (HOTEL on south gable), north+west looking SE, 1900 north front.
Match: named candidate 0m point-in-footprint The Hotel Wolf, 545.0 m2, floors 3, bbox 22.8x28.9 m vs documented approx 60x95 ft (18.3x29.0 m): depth and L plan track, width wider (porch/saloon side). footprintProblem: none.
Local frame u at 0 deg from east, v 90 deg CCW; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); judged
rounds/stage-1..3.gltf retained untouched (build(1..3) unchanged).
Stage 5 (judge fix, pending re-judge): legs narrowed to documented
60 ft overall width with readable L courtyard, steepened gables,
larger dormers, deep wooden north/NE porch with posts/sign band/
decorative east gablet, brick-toned bands, dark painted-sign panels,
frame south extension distinguished, varied window trim/sills.
No generic generator, no photo textures, no Mapillary.
HELD pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '75097e7c-d2d4-4176-983f-7d04e2342492', 'version': 2, 'outline': [[-106.8073547, 41.4544232], [-106.807358, 41.4545554], [-106.8072702, 41.4545579], [-106.8072677, 41.4546818], [-106.8075413, 41.4546798], [-106.8075413, 41.4544205], [-106.8073547, 41.4544232]]}]
import sys
from pathlib import Path
REF="74002024"; NAME="Hotel Wolf"
GERS="75097e7c-d2d4-4176-983f-7d04e2342492"
ANG=0; EAVE=7.4; TOTAL=11.0
WALL=[0.5, 0.32, 0.26, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.15, 0.14, 1]
TEXTURE="brick"
ANCHOR=(-106.8073889, 41.4545531)
WKB="0103000000010000000700000067310cb3abb35ac09745178a2aba44407e8ae3c0abb35ac02f9c10df2eba44404402a150aab35ac0b85109f42eba44407fa72446aab35ac0108b620333ba4440d66ab4c1aeb35ac06f939bf232ba4440d66ab4c1aeb35ac0e41071732aba444067310cb3abb35ac09745178a2aba4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-1, 0)

    # Stage 1: L massing - long west leg (ridge N-S) + north front leg (ridge E-W)
    s.prism([(-12.7,-14.7),(2.9,-14.7),(2.9,14.0),(-12.7,14.0)],0,EAVE,mat="wall")
    s.prism([(2.9,0.5),(10.1,0.5),(10.1,14.2),(2.9,14.2)],0,EAVE,mat="wall")
    s.roof_gable(-12.7,2.9,-14.7,14.0,EAVE,11.0,axis="v",over=0.35)
    s.roof_gable(2.9,10.1,0.5,14.2,EAVE,10.4,axis="u",over=0.35)
    s.chimney(-4.0,-4.0,9.0,11.3,w=0.9,mat="wall")
    if stage<2: return s
    # Stage 2: porch wrapping NE front, windows all faces, dormers
    s.box(1.8,10.6,14.2,15.6,3.35,3.6,"roof")
    s.box(10.1,11.2,4.0,14.2,3.35,3.6,"roof")
    for u in (2.4,5.2,8.0,10.4): s.column(u,15.3,0,3.35,r=0.13)
    for v in (5.0,8.5,12.0): s.column(10.9,v,0,3.35,r=0.13)
    for u in (-10.5,-7.5,-4.5,-1.5,1.2,4.5,7.5):
        s.win(((u+0.5,14.05),(u-0.5,14.05)),0.5,0.95,4.3,6.6,"rect")
        if u<2: s.win(((u+0.5,14.05),(u-0.5,14.05)),0.5,0.95,0.9,3.0,"rect")
    s.win(((7.0,14.25),(5.6,14.25)),0.5,1.3,0.2,3.1,"door")
    for v in range(-12,13,4):
        s.win(((-12.7,v+0.5),(-12.7,v-0.5)),0.5,0.95,4.3,6.6,"rect")
        s.win(((-12.7,v+0.5),(-12.7,v-0.5)),0.5,0.95,0.9,3.0,"rect")
    for v in (3.5,7.5,11.5):
        s.win(((10.1,v-0.5),(10.1,v+0.5)),0.5,0.95,4.3,6.6,"rect")
        s.win(((10.1,v-0.5),(10.1,v+0.5)),0.5,0.95,0.9,3.0,"rect")
    for v in range(-12,0,4):
        s.win(((2.9,v-0.5),(2.9,v+0.5)),0.5,0.95,4.3,6.6,"rect")
        s.win(((2.9,v-0.5),(2.9,v+0.5)),0.5,0.95,0.9,3.0,"rect")
    for u in (-8.5,-4.5): s.win(((u-0.5,-14.7),(u+0.5,-14.7)),0.5,0.95,4.3,6.6,"rect")
    for v in (-9,-3,3,9): s.dormer(-10.6,v,"W",7.7,w=1.3,h=1.5,depth=1.8)
    for u in (4.5,7.5): s.dormer(u,12.2,"N",7.7,w=1.3,h=1.5,depth=1.8)
    for u in (-8,-3): s.dormer(u,12.0,"N",7.7,w=1.3,h=1.5,depth=1.8)
    if stage<3: return s
    # Stage 3: brick bands, porch sign band, gable sign panel abstracted
    s.band(-12.7,2.9,-14.7,14.0,3.55,3.85,mat="trim",off=0.1)
    s.band(2.9,10.1,0.5,14.2,3.55,3.85,mat="trim",off=0.1)
    s.band(-12.7,2.9,-14.7,14.0,EAVE-0.45,EAVE,mat="trim",off=0.18)
    s.box(2.2,10.4,15.45,15.68,2.75,3.35,"trim")
    s.box(-7.5,-2.5,-14.95,-14.68,8.2,9.3,"trim")
    s.brackets(((10.4,14.3),(2.2,14.3)),3.35,n=10)
    return s

def build5():
    # Judge fix: overall u -12.7..5.6 = 18.3 m (documented 60 ft), west/north
    # faces on footprint edges; courtyard u -2.7..5.6, v -14.7..3.0 readable.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-3.5,0)
    E5=6.9
    # Brick main west leg + frame south extension (dark frame, mat roof)
    s.prism([(-12.7,-9.5),(-2.7,-9.5),(-2.7,14.0),(-12.7,14.0)],0,E5,mat="wall")
    s.prism([(-12.7,-14.7),(-2.7,-14.7),(-2.7,-9.5),(-12.7,-9.5)],0,E5,mat="roof")
    # North/east short leg
    s.prism([(-2.7,3.0),(5.6,3.0),(5.6,14.0),(-2.7,14.0)],0,E5,mat="wall")
    # Steep gables: west rise 4.7/5.0 half-span ~43 deg; north 4.1/5.5 ~37 deg
    s.roof_gable(-12.7,-2.7,-14.7,14.0,E5,11.6,axis="v",over=0.4)
    s.roof_gable(-2.7,5.6,3.0,14.0,E5,11.0,axis="u",over=0.4)
    s.chimney(-7.7,-3.0,9.5,12.0,w=0.9,mat="wall")
    # Deep wooden porch: north front (deck, posts, shed roof, sign band)
    s.box(-12.7,5.6,14.0,15.9,0,0.28,"roof")
    s.box(-12.9,5.8,13.9,16.1,3.45,3.68,"roof")
    for u in (-12.2,-9.2,-6.2,-3.2,-0.2,2.8,5.2):
        s.column(u,15.75,0.28,3.45,r=0.14,mat="trim")
        s.box(u-0.22,u+0.22,15.55,15.95,3.05,3.45,"trim")  # porch brackets/caps
    s.box(-12.7,5.6,15.88,16.08,2.72,3.45,"accent")  # dark sign band
    for i,u in enumerate([x*0.62-5.6 for x in range(19)]):  # abstract lettering ticks
        if i%4!=3: s.box(u,u+0.3,16.08,16.16,2.92,3.28,"trim")
    # East saloon porch/awning + distinct NE saloon door
    s.box(5.6,7.3,3.0,14.0,0,0.28,"roof")
    s.box(5.5,7.5,2.9,14.1,3.45,3.68,"roof")
    for v in (3.6,6.4,9.2,12.0,13.6): s.column(7.15,v,0.28,3.45,r=0.14,mat="trim")
    s.box(7.28,7.48,3.0,14.0,2.72,3.45,"accent")
    s.win(((5.6,13.2),(5.6,11.7)),0.5,1.4,0.28,3.1,"door")  # NE saloon door, east face
    s.win(((3.4,14.0),(1.9,14.0)),0.5,1.4,0.28,3.1,"door")  # hotel front door
    # Decorative east gablet over porch NE corner + east-gable trim disc/brackets
    s.walls(3.9,5.7,14.0,15.9,3.68,4.55,sides="EWN")
    s.roof_gable(3.9,5.7,14.0,15.9,4.55,5.45,axis="v",over=0.15)
    for v in (4.2,6.2,8.5,10.8,12.8): s.box(5.55,5.85,v-0.1,v+0.1,6.35,6.9,"wall")
    # Windows: varied sizes; tall narrow upper, larger ground, sills on fronts
    for u in (-11.2,-8.7,-6.2,-3.7,-1.2,1.4,4.0):
        s.win(((u+0.42,14.0),(u-0.42,14.0)),0.5,0.84,4.15,6.45,"rect")
        s.box(u-0.58,u+0.58,13.92,14.14,3.98,4.14,"trim")
    for u in (-11.0,-7.8,-4.6,4.2):
        s.win(((u+0.65,14.0),(u-0.65,14.0)),0.5,1.25,0.85,3.05,"rect")
    for v in (-12.5,-9.0,-5.5,-2.0,1.5,5.0,8.5,12.0):
        s.win(((-12.7,v+0.42),(-12.7,v-0.42)),0.5,0.84,4.15,6.45,"rect")
        s.win(((-12.7,v+0.55),(-12.7,v-0.55)),0.5,1.05,0.85,3.05,"rect")
        s.box(-12.86,-12.62,v-0.7,v+0.7,3.98,4.14,"trim")
    for v in (5.0,8.5,11.8):
        s.win(((5.6,v-0.42),(5.6,v+0.42)),0.5,0.84,4.15,6.45,"rect")
    for v in (5.2,8.8):
        s.win(((5.6,v-0.65),(5.6,v+0.65)),0.5,1.25,0.85,3.05,"rect")
    for v in (-12.0,-8.0,-4.0,0.0):  # courtyard east face of west leg
        s.win(((-2.7,v-0.42),(-2.7,v+0.42)),0.5,0.84,4.15,6.45,"rect")
        s.win(((-2.7,v-0.5),(-2.7,v+0.5)),0.5,0.95,0.9,2.95,"rect")
    for u in (-0.5,2.5):  # courtyard south face of north leg
        s.win(((u-0.42,3.0),(u+0.42,3.0)),0.5,0.84,4.15,6.45,"rect")
        s.win(((u-0.55,3.0),(u+0.55,3.0)),0.5,1.05,0.85,3.05,"rect")
    for u in (-10.0,-5.4):  # rear/south gable end
        s.win(((u-0.42,-14.7),(u+0.42,-14.7)),0.5,0.84,4.15,6.45,"rect")
        s.win(((u-0.55,-14.7),(u+0.55,-14.7)),0.5,1.05,0.85,3.05,"rect")
    # Enlarged dormers at photo scale
    for v in (-9,-3,3,9): s.dormer(-11.3,v,"W",7.25,w=1.65,h=1.95,depth=2.1)
    for v in (-6,0,6): s.dormer(-4.1,v,"E",7.25,w=1.65,h=1.95,depth=2.1)
    for u in (-9.5,-5.0,0.5,3.8): s.dormer(u,12.55,"N",7.25,w=1.65,h=1.95,depth=2.1)
    # Brick-toned bands (mat wall, not cream) + dark painted-sign panels
    s.band(-12.7,-2.7,-14.7,14.0,3.55,3.82,mat="wall",off=0.13)
    s.band(-2.7,5.6,3.0,14.0,3.55,3.82,mat="wall",off=0.13)
    s.band(-12.7,-2.7,-14.7,14.0,E5-0.42,E5,mat="wall",off=0.2)
    s.band(-2.7,5.6,3.0,14.0,E5-0.42,E5,mat="wall",off=0.2)
    s.box(-12.88,-12.68,7.6,13.6,6.5,6.86,"accent")  # NW painted sign band, west face above windows
    for i in range(8): s.box(-12.95,-12.88,8.05+i*0.68,8.4+i*0.68,6.58,6.79,"trim")
    s.box(-10.2,-5.2,-14.92,-14.7,8.3,9.45,"accent")  # south-gable HOTEL panel
    for i in range(6): s.box(-9.7+i*0.78,-9.32+i*0.78,-14.98,-14.92,8.58,9.18,"trim")
    # Frame-extension siding lines (horizontal, south block only)
    for h in (1.1,2.0,2.9,3.8,4.7,5.6):
        s.band(-12.7,-2.7,-14.7,-9.5,h,h+0.09,mat="accent",off=0.05)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.4 m, total 11.0 m estimated from nomination/photos (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,6.9,11.6,
 "Stage 5: eave 6.9 m, total 11.6 m, steepened gables per judge/photo (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
