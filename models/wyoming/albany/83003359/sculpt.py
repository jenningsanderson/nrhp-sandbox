#!/usr/bin/env python3
"""Cooper Mansion, 1411 Grand Ave., Laramie (83003359). Evidence read/seen:
NPS nomination Section 7 + addendum + Photos fetched to shared Wyoming NPS
cache 2026-12-30 (front looking north: white Mission/Pueblo mansion, east
and west tower-like projections flanking a recessed centre with three
arched openings and bell above a columned arbor/pergola; east side/rear
with vine lattices and tile shed roofs; west side with porte-cochere;
squash court-garage looking north with gable, balcony, exterior stair and
garage doors). 1921 Wilbur Hitchcock design, stark white stucco over brick,
two levels atop tall foundation, C-shaped plan 64 ft N/S sides x 46 ft E/W
sides (19.5x14.0 m), flat main roof with red clay tile shed/apron roofs
over windows and arched openings, multipaned windows with red brick sills,
cypress beams/vine lattices, west porte-cochere main entrance, south
second-level arched porch, north first-level arcade over brick patio;
1923 squash court-garage, 1.5-story stuccoed brick, clay-tile gable roof,
south balcony/staircase and two garage openings, blue shutters.
Match: named 'Cooper House' footprint 8524e148 v2 (OpenStreetMap + Microsoft
ML, height 6.32 m) plus named 'Cooper Carriage House' 4f4fb37e v1 to the
north (the squash court-garage, second contributing building); NRHP point
sits 36 m east. Mansion outline (24.0x16.4 m) exceeds the documented
19.5x14.0 m plan, absorbing porte-cochere/arbor/patio projections, i.e.
too-big; the model subdivides it to the documented plan. Local frame u
east / v north; origin = mansion footprint ring vertex-mean, never the
NRHP point; garage placed at its true offset north. No arguments; writes
rounds/stage-1..3.gltf and candidate.gltf (= stage 3, byte-identical
copy). No generic generator, no photo textures, no Mapillary.
Pending-judge, publishable false."""
FOOTPRINTS=[
 {'gersId': '8524e148-51a2-427a-a55c-f02ab0a93416', 'version': 2, 'outline': [[-105.5782554, 41.3105341], [-105.5783215, 41.3105363], [-105.5783236, 41.3105], [-105.5783722, 41.3105015], [-105.5783753, 41.3104472], [-105.5783267, 41.3104456], [-105.5783296, 41.3103955], [-105.5780963, 41.310388], [-105.5780881, 41.3105314], [-105.5781623, 41.3105338], [-105.5781631, 41.3105193], [-105.5781734, 41.3105196], [-105.5781742, 41.3105047], [-105.5782461, 41.310507], [-105.5782453, 41.3105214], [-105.5782561, 41.3105218], [-105.5782554, 41.3105341]]},
 {'gersId': '4f4fb37e-7fdb-4984-b316-c926156c385a', 'version': 1, 'outline': [[-105.5783201, 41.3107819], [-105.578232, 41.3107808], [-105.5782297, 41.3108871], [-105.5783852, 41.310889], [-105.5783866, 41.3108255], [-105.5783192, 41.3108246], [-105.5783201, 41.3107819]]},
]
import math, sys
from pathlib import Path
REF="83003359"; NAME="Cooper Mansion"
GERS="8524e148-51a2-427a-a55c-f02ab0a93416"
ANG=0; EAVE=8.6; TOTAL=10.2
WALL=[0.94,0.92,0.87,1]; ROOF=[0.58,0.27,0.16,1]; ACCENT=[0.20,0.22,0.24,1]; TEXTURE="stucco"
ANCHOR=(-105.578244325,41.3104942)
WKB="0103000000010000001100000011efef2202655ac07ae5d594bfa74440b7442e3803655ac0455c4aa7bfa744405220fd4003655ac039b4c876bea7444099fad40c04655ac0f2ed5d83bea744401c94d51904655ac04091ddbbbca74440d5b9fd4d03655ac0f39771aebca74440c393275a03655ac0aca92c0abba74440129c9f87ff645ac0128942cbbaa744403ced3a65ff645ac0c8b02f7ebfa74440ee91729c00655ac0bca65192bfa744404190cd9f00655ac06f23af18bfa74440b21a01cb00655ac02d62331bbfa7444006195cce00655ac08de0359ebea744408822eefb01655ac0ec1681b1bea74440352493f801655ac0a4da4c2abfa744409a8ddf2502655ac0f7d8a72dbfa7444011efef2202655ac07ae5d594bfa74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented 64x46 ft plan subdivided inside the too-big outline
# (x -11.0..13.1, y -11.7..4.7): towers x -6.5..-1.0 and 6.0..12.5,
# full depth y -10.5..3.5; recessed centre x -1..6, y -7..0, south
# arbor and north patio in the indents; porte-cochere west.
GX,GY=-5.7,37.3   # squash court-garage centre, true offset north

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(3.0,-3.5)
    # Stage 1 massing: west/east towers, recessed centre, flat roofs with
    # parapets, south arbor, west porte-cochere, squash court-garage.
    for x0,x1,top in ((-6.5,-1.0,9.3),(6.0,12.5,9.6)):
        s.walls(x0,x1,-10.5,3.5,0,top)
        s.box(x0-0.15,x1+0.15,-10.65,3.65,top,top+0.35,"wall")
    s.walls(-1.0,6.0,-7.0,0.0,0,8.6)
    s.box(-1.15,6.15,-7.15,0.15,8.6,8.95,"wall")
    s.box(-1.2,6.2,-10.7,-6.9,4.35,4.65,"trim")          # south arbor roof
    for u in (-0.7,1.6,3.9,5.9):
        s.column(u,-10.35,0,4.35,r=0.30,mat="trim")      # fat Tuscan columns
    s.box(-11.0,-6.4,-6.5,-1.5,4.1,4.4,"trim")           # porte-cochere roof
    for v in (-6.1,-4.0,-1.9):
        s.column(-10.6,v,0,4.1,r=0.26,mat="trim")
    # Squash court-garage (second contributing building), north.
    s.walls(GX-6.2,GX+6.6,GY-5.6,GY+6.2,0,4.6)
    s.roof_gable(GX-0.5,GX+6.6,GY-5.6,GY+6.2,4.6,8.2,axis="v",over=0.4)
    s.roof_shed_u(GX-6.2,GX-0.5,GY-5.6,GY+6.2,3.4,5.6,over=0.3)
    if stage<2: return s
    # Stage 2 openings/features. South front: tower windows both floors,
    # centre French doors, three arched openings + bell above arbor.
    for cx in (-4.9,-2.6,7.8,10.6):
        s.win(((cx-0.75,-10.5),(cx+0.75,-10.5)),0.5,1.4,1.5,4.1,"rect")
        s.win(((cx-0.75,-10.5),(cx+0.75,-10.5)),0.5,1.4,5.4,7.9,"rect")
    for cx in (0.6,2.5,4.4):
        s.win(((cx-0.7,-7.0),(cx+0.7,-7.0)),0.5,1.3,0.7,3.9,"door")
        s.win(((cx-0.7,-7.0),(cx+0.7,-7.0)),0.5,1.25,5.2,8.2,"arch")
    s.cone(2.5,-7.25,0.32,6.6,7.35,mat="accent",seg=10)  # bell in middle arch
    # East side: tall multipane windows, arched side door; west entrance.
    if stage>=5:
        # East side per photo 3: tall upper window south, paired upper
        # windows north, paired lower windows, arched side door.
        s.win(((12.5,-8.3),(12.5,-6.9)),0.5,1.35,5.4,7.9,"rect")
        for v in (0.2,1.7):
            s.win(((12.5,v-0.5),(12.5,v+0.5)),0.5,0.95,5.6,7.6,"rect")
        for v in (-6.9,-5.3):
            s.win(((12.5,v-0.65),(12.5,v+0.65)),0.5,1.25,1.5,3.9,"rect")
        s.win(((12.5,-1.3),(12.5,0.3)),0.5,1.5,0.6,3.9,"arch")
    else:
        for v in (-8.2,-4.6,-0.8,1.8):
            s.win(((12.5,v-0.75),(12.5,v+0.75)),0.5,1.4,1.5,4.1,"rect")
            s.win(((12.5,v-0.75),(12.5,v+0.75)),0.5,1.4,5.4,7.9,"rect")
    s.win(((-6.5,-4.9),(-6.5,-3.1)),0.5,1.6,0.6,3.9,"arch")   # main entrance
    for v in (-8.6,0.6,2.4):
        s.win(((-6.5,v+0.7),(-6.5,v-0.7)),0.5,1.3,5.4,7.9,"rect")
    # North rear: arcade arches over patio, tower windows.
    for cx in (0.6,2.5,4.4):
        s.win(((cx+0.7,0.0),(cx-0.7,0.0)),0.5,1.25,0.7,3.9,"arch")
        s.win(((cx+0.7,0.0),(cx-0.7,0.0)),0.5,1.3,5.4,7.9,"rect")
    for cx in (-4.9,-2.6,7.8,10.6):
        s.win(((cx+0.75,3.5),(cx-0.75,3.5)),0.5,1.4,1.5,4.1,"rect")
        s.win(((cx+0.75,3.5),(cx-0.75,3.5)),0.5,1.4,5.4,7.9,"rect")
    s.chimney(-3.2,1.8,8.8,10.2,w=0.85,mat="wall")
    # Garage south: two garage doors, balcony + exterior stair, windows.
    if stage>=5:
        s.B.c=(GX,GY)  # outward normals about the garage, not mansion
        # Garage south per photo 2: two garage doors under the west
        # shed slope, balcony under the east gable, exterior stair
        # descending westward along the facade, blue shutters.
        for cx in (GX-4.6,GX-1.4):
            s.win(((cx-1.35,GY-5.6),(cx+1.35,GY-5.6)),0.5,2.6,0.12,2.95,"rect",mat="trim")
            s.box(cx-1.35,cx+1.35,GY-5.78,GY-5.62,2.95,3.12,"accent")
            for dx in (-0.85,0,0.85):                     # door panel lines
                s.box(cx+dx-0.04,cx+dx+0.04,GY-5.74,GY-5.66,0.2,2.9,"accent")
        s.box(GX+2.4,GX+6.5,GY-7.1,GY-5.5,3.1,3.38,"trim")   # balcony
        for u in (GX+2.7,GX+6.2):                         # balcony posts
            s.column(u,GY-6.85,0,3.1,r=0.16,mat="trim")
        s.rail(((GX+2.5,GY-7.02),(GX+6.4,GY-7.02)),3.38,4.32,n=11)
        s.rail(((GX+6.42,GY-7.02),(GX+6.42,GY-5.7)),3.38,4.32,n=4)
        for i in range(10):                                # exterior stair
            hh=3.1*(i+1)/10; u=GX+0.1+i*0.26
            s.box(u,u+0.30,GY-6.9,GY-5.95,0,hh,"trim")
            s.box(u,u+0.30,GY-7.02,GY-6.9,hh,hh+0.72,"trim")
            s.box(u,u+0.30,GY-7.02,GY-6.9,hh+0.72,hh+0.84,"accent")
        s.win(((GX+3.6,GY-5.6),(GX+5.3,GY-5.6)),0.5,1.6,3.55,5.6,"door")
        for cx in (GX-4.6,GX+1.0):
            s.win(((cx-0.55,GY-5.6),(cx+0.55,GY-5.6)),0.5,1.05,3.6,5.3,"rect")
            for dx in (-0.95,0.95):                        # blue shutters
                s.box(cx+dx-0.32,cx+dx+0.32,GY-5.72,GY-5.60,3.55,5.35,"accent")
        for dx in (-1.35,1.35):                            # balcony-door shutters
            s.box(GX+4.45+dx-0.32,GX+4.45+dx+0.32,GY-5.72,GY-5.60,3.55,5.6,"accent")
        s.B.c=(3.0,-3.5)
    else:
        for cx in (GX-4.2,GX+1.2):
            s.win(((cx-1.3,GY-5.6),(cx+1.3,GY-5.6)),0.5,2.5,0.15,2.9,"door")
        s.box(GX+2.6,GX+6.4,GY-7.0,GY-5.5,3.1,3.35,"trim")
        s.rail(((GX+2.7,GY-6.95),(GX+6.3,GY-6.95)),3.35,4.25,n=9)
        s.steps(((GX+6.3,GY-7.0),(GX+2.7,GY-7.0)),0.25,w=1.1,top=3.1,n=9)
        for cx in (GX-4.2,GX+3.2,GX+5.4):
            s.win(((cx-0.55,GY-5.6),(cx+0.55,GY-5.6)),0.5,1.05,3.6,5.4,"rect")
    if stage<3: return s
    if stage<5:
        # Stage 3 materials/refinement (as judged): red tile shed roofs
        # over south/east windows and centre arches, tile parapet caps,
        # viga ends, arbor beam ends, vine lattices, brick sills.
        for cx in (-4.9,-2.6,7.8,10.6):
            s.roof_shed_v(cx-1.05,cx+1.05,-11.35,-10.45,4.35,4.95,over=0.05,mat="roof")
            s.roof_shed_v(cx-1.05,cx+1.05,-11.35,-10.45,8.15,8.75,over=0.05,mat="roof")
            s.box(cx-0.85,cx+0.85,-10.68,-10.5,1.32,1.5,"roof")   # brick sill
        s.roof_shed_v(-1.1,6.1,-7.95,-6.95,8.45,9.15,over=0.05,mat="roof")
        for v in (-8.2,-4.6,-0.8,1.8):
            s.roof_shed_u(12.45,13.35,v-1.05,v+1.05,4.95,4.35,over=0.05,mat="roof")
        for x0,x1,top in ((-6.5,-1.0,9.3),(6.0,12.5,9.6)):
            s.band(x0,x1,-10.5,3.5,top+0.35,top+0.55,mat="roof",off=0.18)
            for i in range(7):                                    # viga ends south
                u=x0+0.6+i*(x1-x0-1.2)/6
                s.box(u-0.11,u+0.11,-10.95,-10.5,top-0.55,top-0.32,"accent")
        for i in range(9):                                        # arbor beams
            u=-0.9+i*0.85
            s.box(u-0.10,u+0.10,-11.15,-6.9,4.65,4.88,"accent")
        for v in (-9.6,-6.4,-3.2,0.0,2.8):                        # east lattices
            s.box(12.5,12.62,v-0.35,v+0.35,0.6,8.4,"trim")
        for v in (-9.6,1.2,3.0):                                  # west lattices
            s.box(-6.62,-6.5,v-0.35,v+0.35,0.6,8.2,"trim")
        s.band(-6.5,12.5,-10.5,3.5,0,0.9,mat="trim",off=0.06)     # tall foundation
        return s
    # Stage 5: tile sheds selective per photos 3/6 (continuous shed over
    # each tower's upper south windows, lower shed only east tower and
    # over east paired windows/arched door), recessed roof planes,
    # north viga ends, lattice grid patterning instead of slabs.
    for x0,x1 in ((-6.1,-1.4),(6.4,12.1)):
        s.roof_shed_v(x0,x1,-11.25,-10.45,8.15,8.75,over=0.05,mat="roof")
    s.roof_shed_v(6.4,12.1,-11.25,-10.45,4.35,4.95,over=0.05,mat="roof")
    s.roof_shed_u(12.45,13.05,-7.9,-4.3,4.55,4.0,over=0.05,mat="roof")
    s.roof_shed_u(12.45,13.05,-1.7,0.7,4.55,4.0,over=0.05,mat="roof")
    for cx in (-4.9,-2.6,7.8,10.6):
        s.box(cx-0.85,cx+0.85,-10.68,-10.5,1.32,1.5,"roof")   # brick sill
    s.roof_shed_v(-1.1,6.1,-7.95,-6.95,8.45,9.15,over=0.05,mat="roof")
    for x0,x1,top in ((-6.5,-1.0,9.3),(6.0,12.5,9.6)):
        s.band(x0,x1,-10.5,3.5,top+0.35,top+0.55,mat="roof",off=0.18)
        for i in range(7):                                    # viga ends south
            u=x0+0.6+i*(x1-x0-1.2)/6
            s.box(u-0.11,u+0.11,-10.95,-10.5,top-0.55,top-0.32,"accent")
        s.box(x0+0.45,x1-0.45,-10.05,3.05,top+0.30,top+0.38,"accent")
        s.box(x0+0.65,x1-0.65,-9.85,2.85,top+0.38,top+0.44,"trim")
        for i in range(7):                                    # viga ends north
            u=x0+0.6+i*(x1-x0-1.2)/6
            s.box(u-0.11,u+0.11,3.5,3.95,top-0.55,top-0.32,"accent")
    s.box(-0.55,5.55,-6.55,-0.45,8.90,8.98,"accent")          # centre roof plane
    s.box(-0.35,5.35,-6.35,-0.65,8.98,9.04,"trim")
    for i in range(9):                                        # arbor beams
        u=-0.9+i*0.85
        s.box(u-0.10,u+0.10,-11.15,-6.9,4.65,4.88,"accent")
    def lattice_e(v0,v1):
        for i in range(5):
            v=v0+(v1-v0)*i/4
            s.box(12.52,12.60,v-0.045,v+0.045,0.6,8.3,"trim")
        for i in range(9):
            h=0.6+7.7*i/8
            s.box(12.52,12.60,v0,v1,h-0.045,h+0.045,"trim")
    lattice_e(-10.3,-8.6); lattice_e(-3.6,-1.9); lattice_e(2.2,3.4)
    def lattice_w(v0,v1):
        for i in range(5):
            v=v0+(v1-v0)*i/4
            s.box(-6.60,-6.52,v-0.045,v+0.045,0.6,8.1,"trim")
        for i in range(9):
            h=0.6+7.5*i/8
            s.box(-6.60,-6.52,v0,v1,h-0.045,h+0.045,"trim")
    lattice_w(-10.3,-8.7); lattice_w(1.0,3.3)
    s.band(-6.5,12.5,-10.5,3.5,0,0.9,mat="trim",off=0.06)     # tall foundation
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: centre parapet 8.6 m, towers 9.3/9.6 m, chimney 10.2 m (Overture height 6.32 m reads low); mansion footprint too-big vs documented 64x46 ft plan, subdivided; squash court-garage modelled at true north offset (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"mansion footprint too-big vs 64x46ft plan; subdivided; pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"mansion footprint too-big vs 64x46ft plan; subdivided; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"mansion footprint too-big vs 64x46ft plan; subdivided; stage-5 judge fixes, pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
