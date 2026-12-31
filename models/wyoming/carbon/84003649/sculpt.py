#!/usr/bin/env python3
"""France Memorial United Presbyterian Church, 3rd and Cedar Sts.,
Rawlins (84003649).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (view south -- north facade with tower,
gable and low annex; view southwest -- tower and east side, winter
1983). Built 1882 of locally quarried rock-faced stone in regular
courses, walls two feet thick, interior 30x50 ft; Gothic Revival:
pointed arches, lancet windows with contrasting pointed stone arches,
steeply pitched gabled roof (slate replaced by tin 1899), boxed cornice
with small decorative brackets at the eaves on the primary facade,
stone watertable over a projecting foundation, stone quoins and sills;
dominant large square stone tower in three tiers, the third tier wood
with a ventilated lancet louvre on all four sides and a wood steeple
(white-painted belfry/spire in photos); lancet windows on the north and
east sides of the second tier; recessed wood double doors on the east
and north sides of the tower with the lancet motif. Stone additions
south (church school, rather large, double-hung windows) and west
(rather small, lancet windows), both flat-roofed, 1950s.
Match: top candidate 6402f2ce v1 named "France Memorial Presbyterian
Church" (OSM, 259.4 m2, score 112.7, point-in-footprint, name-sim
0.91); in the street-grid frame (u east-northeast at 16.3 deg, v
north-northwest) the outline is a clean 15.0x17.2 m rectangle -- nave
(9.1 m wide = documented 30 ft) plus tower and the flat-roofed
additions. footprintProblem: none. Origin = footprint ring
vertex-mean, never NRHP point. No arguments; writes
rounds/stage-1..3.gltf, rounds/stage-5.gltf and candidate.gltf
(= stage 5, byte-identical copy). Stage 5 (fix round after the
stage-3 judge, mean 3.10 HELD, footprint none): belfry/steeple
rebuilt slender and white with gabled lancet-louvre faces and a
narrow spire, stone tower slimmed, quoins/tier bands toned to stone,
gable-front lancet given tracery subdivision, stone lightened
(plain texture carries the colour), annexes lowered slightly.
No generic generator, no photo textures, no Mapillary.
Pending-rejudge, publishable false."""
FOOTPRINTS=[{'gersId': '6402f2ce-f434-402d-8542-fc980115f81a', 'version': 1, 'outline': [[-107.2378127, 41.7880209], [-107.2379863, 41.7879832], [-107.2379452, 41.7878779], [-107.2379281, 41.787834], [-107.2377545, 41.7878717], [-107.2378127, 41.7880209]]}]
import sys
from pathlib import Path
REF="84003649"; NAME="France Memorial United Presbyterian Church"
GERS="6402f2ce-f434-402d-8542-fc980115f81a"
ANG=16.3; EAVE=5.6; TOTAL=16.4
WALL=[0.52,0.44,0.36,1]; ROOF=[0.30,0.30,0.31,1]; ACCENT=[0.18,0.24,0.34,1]
TEXTURE="stone"
ANCHOR=(-107.23788536, 41.78791754)
WKB="01030000000100000006000000b444c25238cf5ac041086ddedde4444059d9e32a3bcf5ac012e62ca2dce444405f0f817e3acf5ac0dededa2ed9e444402a13c8363acf5ac0a35698bed7e44440847ea65e37cf5ac0d278d8fad8e44440b444c25238cf5ac041086ddedde44440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Frame: u east along the north facade, v north. Footprint u -6..9,
# v -7.9..9.3. Nave (9.1 m wide) on the east, ridge along v; tower at
# its north-east corner; flat-roofed stone additions west and south.
NAVE=(-0.5,8.6,-6.0,9.0)
TOWER=(5.0,9.0,5.3,9.3)
WESTADD=(-6.0,-0.5,-7.9,9.3)
SOUTHADD=(-0.5,8.6,-7.9,-6.0)

def build(stage=5):
    fix=stage>=5
    tower=(5.4,8.9,5.7,9.2) if fix else TOWER
    add_h=3.6 if fix else 3.9
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    # Stage 1 massing: steep-gabled nave, three-tier tower with wood
    # belfry and steeple, low flat-roofed additions west and south.
    u0,u1,v0,v1=NAVE
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(u0,u1,v0,v1,EAVE,9.2,axis="v",over=0.3)
    a,b,c,d=tower
    s.prism([(a,c),(b,c),(b,d),(a,d)],0,8.6,mat="wall")
    if fix:
        # Slender white wood belfry (2.6 m square) with a gabled
        # lancet-louvre face on each side and a narrow spire, per photos.
        cu,cv=(a+b)/2,(c+d)/2
        s.box(cu-1.3,cu+1.3,cv-1.3,cv+1.3,8.6,11.6,"trim")
        s.B.g.triangle("trim",P(T(cu+1.3,cv-1.3),11.6),P(T(cu+1.3,cv+1.3),11.6),P(T(cu+1.3,cv),12.35))
        s.B.g.triangle("trim",P(T(cu-1.3,cv+1.3),11.6),P(T(cu-1.3,cv-1.3),11.6),P(T(cu-1.3,cv),12.35))
        s.B.g.triangle("trim",P(T(cu+1.3,cv+1.3),11.6),P(T(cu-1.3,cv+1.3),11.6),P(T(cu,cv+1.3),12.35))
        s.B.g.triangle("trim",P(T(cu-1.3,cv-1.3),11.6),P(T(cu+1.3,cv-1.3),11.6),P(T(cu,cv-1.3),12.35))
        s.pyramid(cu,cv,1.15,1.15,11.9,16.6,mat="trim")
        s.cone(cu,cv,0.12,16.6,17.1,mat="roof",seg=8)
    else:
        s.box(a+0.25,b-0.25,c+0.25,d-0.25,8.6,11.4,"trim")      # wood belfry tier
        s.pyramid((a+b)/2,(c+d)/2,2.05,2.05,11.4,16.4,mat="trim")  # steeple
        s.cone((a+b)/2,(c+d)/2,0.14,16.4,17.0,mat="roof",seg=8)
    for (a,b,c,d) in (WESTADD,SOUTHADD):
        s.prism([(a,c),(b,c),(b,d),(a,d)],0,add_h,mat="wall",cap="roof")
    if stage<2: return s
    # Stage 2 openings/features. Tower: recessed pointed double doors
    # east and north, second-tier lancets north/east, belfry louvres
    # on all four sides. Nave: large north-gable lancet, east-side
    # lancets. Additions: paired lancet north (west add.), double-hung
    # windows west/south (church school).
    ta,tb,tc,td=tower; tcu,tcv=(ta+tb)/2,(tc+td)/2
    s.win(((tb,tcv-0.75),(tb,tcv+0.75)),0.5,1.4,0.25,3.1,"gothic")
    s.win(((tcu+0.75,td),(tcu-0.75,td)),0.5,1.4,0.25,3.1,"gothic")
    s.steps(((tb,tcv-1.0),(tb,tcv+1.0)),0.5,w=2.0,top=0.25,n=2)
    s.steps(((tcu+1.0,td),(tcu-1.0,td)),0.5,w=2.0,top=0.25,n=2)
    s.win(((tb,tcv-0.4),(tb,tcv+0.4)),0.5,0.75,5.2,7.6,"gothic")
    s.win(((tcu+0.4,td),(tcu-0.4,td)),0.5,0.75,5.2,7.6,"gothic")
    if fix:
        # Belfry louvres on the slender belfry faces, taller/narrower.
        s.win(((tcu+1.3,tcv-0.35),(tcu+1.3,tcv+0.35)),0.5,0.65,9.0,11.45,"gothic")
        s.win(((tcu+0.35,tcv+1.3),(tcu-0.35,tcv+1.3)),0.5,0.65,9.0,11.45,"gothic")
        s.win(((tcu-1.3,tcv+0.35),(tcu-1.3,tcv-0.35)),0.5,0.65,9.0,11.45,"gothic")
        s.win(((tcu-0.35,tcv-1.3),(tcu+0.35,tcv-1.3)),0.5,0.65,9.0,11.45,"gothic")
    else:
        s.win(((8.75,6.85),(8.75,7.75)),0.5,0.85,9.0,11.0,"gothic")
        s.win(((7.45,9.05),(6.55,9.05)),0.5,0.85,9.0,11.0,"gothic")
        s.win(((5.25,7.75),(5.25,6.85)),0.5,0.85,9.0,11.0,"gothic")
        s.win(((6.55,5.55),(7.45,5.55)),0.5,0.85,9.0,11.0,"gothic")
    s.win(((4.7,9.0),(2.3,9.0)),0.5,2.1,1.6,6.4,"gothic")
    if fix:
        # Tracery subdivision of the gable-front lancet.
        for u in (2.95,3.5,4.05):
            s.box(u-0.05,u+0.05,9.0,9.12,1.7,5.7,"trim")
        s.box(2.55,4.45,9.0,9.12,3.75,3.87,"trim")
    for v in (-3.6,0.2,4.0):
        s.win(((8.6,v-0.55),(8.6,v+0.55)),0.5,1.0,1.7,4.9,"gothic")
    for v in (-3.6,0.2):
        s.win(((-0.5,v+0.55),(-0.5,v-0.55)),0.5,1.0,4.3,5.3,"gothic")
    for u in (-4.3,-2.6):
        s.win(((u+0.4,9.3),(u-0.4,9.3)),0.5,0.75,1.4,3.3,"gothic")
    for v in (-5.5,-1.5,2.5,6.5):
        s.win(((-6.0,v+0.5),(-6.0,v-0.5)),0.5,0.95,1.2,3.1,"rect")
    for u in (1.5,4.5,7.0):
        s.win(((u-0.5,-7.9),(u+0.5,-7.9)),0.5,0.95,1.2,3.1,"rect")
    s.win(((-6.0,-7.2),(-6.0,-6.1)),0.5,1.0,0.15,2.5,"door")
    if stage<3: return s
    # Stage 3 materials/refinement: watertable band, tower tier bands
    # and corner quoins, boxed-cornice brackets on the primary (north)
    # facade, addition parapet bands.
    # Stage 5: quoins/bands in stone (wall), not cream trim.
    stone="wall" if fix else "trim"
    s.band(NAVE[0],NAVE[1],NAVE[2],NAVE[3],0,0.7,mat=stone,off=0.12)
    s.band(tower[0],tower[1],tower[2],tower[3],0,0.7,mat=stone,off=0.12)
    s.band(tower[0],tower[1],tower[2],tower[3],4.35,4.65,mat=stone,off=0.1)
    s.band(tower[0],tower[1],tower[2],tower[3],8.3,8.6,mat=stone,off=0.16)
    for u in (tower[0],tower[1]):
        for v in (tower[2],tower[3]):
            qw=0.24 if fix else 0.3
            s.box(u-qw,u+qw,v-qw,v+qw,0,8.6,stone)
    s.brackets(((4.6,9.05),(-0.4,9.05)),EAVE,n=9)
    s.band(WESTADD[0],WESTADD[1],WESTADD[2],WESTADD[3],add_h-0.35,add_h,mat=stone,off=0.1)
    s.band(SOUTHADD[0],SOUTHADD[1],SOUTHADD[2],SOUTHADD[3],add_h-0.35,add_h,mat=stone,off=0.1)
    s.band(WESTADD[0],WESTADD[1],WESTADD[2],WESTADD[3],0,0.6,mat=stone,off=0.1)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented interior 30x50 ft, walls 2 ft; nave eave 5.6 m, ridge 9.2 m, stone tower 8.6 m, belfry 11.4 m, steeple 16.4 m estimated from photos.")
# Stage-5 materials: lighter regular-coursed native stone; the plain
# stone texture carries the colour, no photo texture.
SPEC5=ModelSpec(REF,NAME,GERS,[0.72,0.65,0.55,1],ROOF,ACCENT,TEXTURE,EAVE,16.6,
 "Stage-5 fix: slim stone tower, slender white belfry with gabled louvre faces, narrow spire to 16.6 m (see README).")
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
