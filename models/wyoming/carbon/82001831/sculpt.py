#!/usr/bin/env python3
"""Ferris Mansion, 607 W. Maple St., Rawlins (82001831).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared Wyoming NPS cache 2026-12-30 (house view north, carriage house view east, front-porch detail looking east, house view looking west, interior). 2-1/2 story pressed-brick Queen Anne mansion (1899-1903, Barber and Klutz pattern-book design), multi-gabled tile roof, circular porch, round tower, half-timbered gabled ends, Rawlins sandstone trimmings, large porches; carriage house is the simpler 2-1/2 story brick gabled building. COMPLEX PARTIAL: mansion modelled only; carriage house (second contributing building) NOT modelled.
Match: REJECTED top candidate 5776744c (point-in-footprint, 75.6 m2, north of mansion) as the carriage house by size/position; reassigned to named candidate 819787a8 v1 "George Ferris Mansion" (240.7 m2, 7.6 m from NRHP point, name-sim 0.67), rotated-rectangle outline 12.5x21.4 m in local frame with SE tower arc and front-porch inset tracking the photos. footprintProblem: one-of-several. Local frame u ENE along front (18 deg), v NNW depth (front v=-5.1, rear v=16.28); origin = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); rounds/stage-1..3.gltf retained untouched (build(1..3) still reproduces them). Stage 5 (judge fix): full-height projecting SE round tower with circular porch at its base, restored half-timbered main gable, green glazed tile roof with cresting/finials, red-sandstone foundation/lintels/sills, 1/1 double-hung sash with leaded transoms, east half-timbered side porch; carriage house still unmodelled (one-of-several kept explicit). No generic generator, no photo textures (brick texture carries wall colour), no Mapillary. Stage-5 pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '819787a8-e285-487b-85c8-16550742ddc1', 'version': 1, 'outline': [[-107.2432527, 41.7912598], [-107.2432579, 41.7912717], [-107.2432506, 41.7912681], [-107.2432406, 41.7912666], [-107.2432306, 41.7912681], [-107.2432221, 41.7912723], [-107.2432164, 41.7912787], [-107.2432144, 41.7912861], [-107.2432164, 41.7912936], [-107.243222, 41.7912999], [-107.2432089, 41.7913032], [-107.2432684, 41.7914387], [-107.2434108, 41.791404], [-107.2433302, 41.7912203], [-107.2432952, 41.7912289], [-107.2433033, 41.7912474], [-107.2432957, 41.7912493], [-107.2432527, 41.7912598]]}]
import sys
from pathlib import Path
REF="82001831"; NAME="Ferris Mansion"
GERS="819787a8-e285-487b-85c8-16550742ddc1"
ANG=18; EAVE=8.6; TOTAL=15.6
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.36, 0.24, 0.2, 1]; ACCENT=[0.16, 0.14, 0.13, 1]
# Stage-5 palette: lighter red pressed brick (texture carries the colour),
# green glazed ceramic tile roof, dark red-brown accent doing double duty
# as red sandstone (foundation/lintels/sills) and dark glass/paneled doors.
WALL5=[0.7, 0.42, 0.32, 1]; ROOF5=[0.15, 0.4, 0.31, 1]; ACCENT5=[0.32, 0.17, 0.13, 1]
TEXTURE="brick"
ANCHOR=(-107.2432610, 41.7912857)
WKB="010300000001000000120000007acac57391cf5ac0dbd1490048e54440983f958991cf5ac00be01c6448e54440dfeef66a91cf5ac01defe94548e54440cd83054191cf5ac064b5543948e54440bc18141791cf5ac01defe94548e54440864a6df390cf5ac0885d256948e5444074f684db90cf5ac0bd42d59e48e54440a47a21d390cf5ac0c3a3e8dc48e5444074f684db90cf5ac05ec4d21b49e54440bcea01f390cf5ac0fee9ab5049e5444027e60fbc90cf5ac02e9c5a6c49e544409e899fb591cf5ac0f6a402dd4de54440915fe40a94cf5ac038f6ecb94ce5444044c8d4b892cf5ac03537f0b446e5444086d1072692cf5ac0359314fd46e544409120014892cf5ac0c405459847e544407ab0202892cf5ac0cf3d35a847e544407acac57391cf5ac0dbd1490048e54440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: main brick block, west cross-gabled front bay,
    # east cross-gable, round SE tower with conical roof, circular porch
    # and full front porch (deck + shed roof + pediment).
    s.prism([(-7.7,-2.9),(4.65,-2.9),(4.65,16.28),(-7.7,16.28)],0,EAVE,mat="wall")
    s.roof_gable(-7.7,4.65,-2.9,16.28,EAVE,12.2,axis="v",over=0.35)
    s.prism([(-7.2,-3.2),(-1.2,-3.2),(-1.2,4.0),(-7.2,4.0)],0,9.0,mat="wall")
    s.roof_gable(-7.2,-1.2,-3.2,4.0,9.0,12.6,axis="v",over=0.3)
    s.prism([(1.0,4.0),(4.9,4.0),(4.9,10.0),(1.0,10.0)],0,8.8,mat="wall")
    s.roof_gable(1.0,4.9,4.0,10.0,8.8,11.8,axis="u",over=0.3)
    if fix:
        # Stage 5: tower rebuilt at the SE front corner, projecting well
        # proud of the south wall (front v=-4.4 vs wall -2.9) and the east
        # wall, full three stories: brick to 8.2, plain wood-shingle band
        # 8.2-10.3 (accent), bell/conical green tile cap + finial above
        # the main ridge. Circular porch wraps its base.
        s.cyl(2.7,-2.4,2.0,0,8.2,mat="wall",seg=20)
        s.cyl(2.7,-2.4,2.04,8.2,10.3,mat="accent",seg=20)
        s.cyl(2.7,-2.4,2.22,10.3,10.55,mat="trim",seg=20)
        s.cone(2.7,-2.4,2.42,10.5,14.75,mat="roof",seg=20)
        s.cyl(2.7,-2.4,0.16,14.7,15.25,mat="trim",seg=8)
        s.cone(2.7,-2.4,0.3,15.2,TOTAL,mat="trim",seg=8)
        s.cyl(2.7,-2.4,2.62,0,0.7,mat="trim",seg=20)
        s.cone(2.7,-2.4,2.88,3.95,4.95,mat="roof",seg=20)
        s.cyl(2.7,-2.4,2.8,3.62,3.98,mat="trim",seg=20)
    else:
        s.cyl(1.8,-0.9,2.1,0,10.2,mat="wall",seg=16)
        s.cone(1.8,-0.9,2.5,10.2,14.8,mat="roof",seg=16)
        s.cone(1.8,-0.9,0.22,14.8,15.6,mat="trim",seg=8)
        s.cyl(1.8,-2.7,2.35,0,0.7,mat="trim",seg=16)
        s.cone(1.8,-2.7,2.65,3.9,5.0,mat="roof",seg=16)
    s.box(-7.7,-0.1,-5.15,-2.85,0,0.7,"trim")
    s.roof_shed_v(-7.7,-0.1,-5.2,-2.85,3.9,4.7,over=0.15)
    s.box(-5.2,-2.0,-5.3,-4.85,4.15,4.95,"trim")
    s.roof_gable(-5.2,-2.0,-5.3,-4.85,4.95,5.55,axis="v",over=0.12)
    if stage<2: return s
    # Stage 2 openings/features.
    def S(u,v,w,h0,h1,k="rect"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,k)
    def N(u,v,w,h0,h1,k="rect"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,k)
    def E(u,v,w,h0,h1,k="rect"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,k)
    def W(u,v,w,h0,h1,k="rect"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,k)
    S(-3.6,-3.2,1.4,0.7,3.3,"door")
    for u in (-6.3,-1.4): S(u,-3.2,1.1,1.2,3.4)
    if fix:
        # Stage 5: 1/1 double-hung sash (rect, meeting rail) with leaded
        # transoms over the front second-floor and gable windows; tower
        # sash on front, SE diagonal and east faces at every level.
        for u in (-6.3,-3.6,-1.6):
            S(u,-3.2,1.0,5.0,7.35); S(u,-3.2,1.0,7.48,7.95)
        S(-4.2,-3.2,0.85,9.7,11.15); S(-4.2,-3.2,0.85,11.25,11.62)
        for h0,h1 in ((1.35,3.35),(5.1,7.5)):
            S(2.7,-4.4,0.95,h0,h1); S(2.7,-4.4,0.95,h1+0.1,h1+0.48)
            E(4.7,-2.4,0.95,h0,h1)
            s.win(((3.55,-4.38),(4.68,-3.25)),0.5,0.9,h0,h1)
        S(2.7,-4.44,0.8,8.65,9.95); E(4.74,-2.4,0.8,8.65,9.95)
        s.win(((3.52,-4.42),(4.71,-3.22)),0.5,0.78,8.65,9.95)
    else:
        for u in (-6.3,-3.6,-1.6): S(u,-3.2,1.05,5.0,7.6,"arch")
        S(-4.2,-3.2,0.9,9.6,11.3,"arch")
        for h0,h1 in ((1.4,3.6),(5.2,7.8),(8.6,9.9)): S(1.8,-3.02,1.0,h0,h1,"arch")
        for h0,h1 in ((1.4,3.6),(5.2,7.8)): E(3.92,-0.9,1.0,h0,h1,"arch")
    for v in (3.0,6.0,9.0,12.0,14.5):
        if not (fix and v==6.0): E(4.65,v,1.05,1.2,3.4)  # stage-5 east side door here
        E(4.65,v,1.05,5.0,7.6)
    for v in (1.0,5.0,9.0,13.0):
        W(-7.7,v,1.05,1.2,3.4); W(-7.7,v,1.05,5.0,7.6)
    for u in (-5.0,-2.0,1.0):
        N(u,16.28,1.05,1.2,3.4); N(u,16.28,1.05,5.0,7.6)
    N(3.2,16.28,1.1,0.3,2.9,"door")
    for u in (-7.3,-5.5,-3.6,-1.7,-0.3): s.column(u,-4.95,0.7,4.0,r=0.13)
    import math as _m
    if fix:
        for a in (-80,-48,-16,16,48,80):
            s.column(2.7+2.42*_m.sin(_m.radians(a)),-2.4-2.42*_m.cos(_m.radians(a)),0.7,3.68,r=0.13)
    else:
        for a in (-70,-35,0,35,70):
            s.column(1.8+2.15*_m.sin(_m.radians(a)),-2.7-2.15*_m.cos(_m.radians(a)),0.7,3.95,r=0.12)
    s.steps(((-1.2,-5.15),(-6.0,-5.15)),0.5,w=2.4,top=0.7,n=4)
    s.chimney(-5.5,6.0,10.0,13.2,w=0.9,mat="wall")
    s.chimney(2.8,11.0,9.5,12.8,w=0.9,mat="wall")
    s.chimney(-1.0,14.0,10.0,13.0,w=0.8,mat="wall")
    s.dormer(3.6,12.5,"E",8.8,w=1.1,h=1.4,depth=1.6)
    s.dormer(-6.6,8.0,"W",8.8,w=1.1,h=1.4,depth=1.6)
    if stage<3: return s
    # Stage 3 materials/refinement: sandstone foundation, belt course and
    # cornice bands, tower bands, porch rails, half-timber gable strips,
    # corner quoins.
    # Stage 5: foundation/belt in red sandstone (accent), not pale cream.
    s.band(-7.7,4.65,-2.9,16.28,0,0.8,mat="accent" if fix else "trim",off=0.12)
    s.band(-7.7,4.65,-2.9,16.28,4.45,4.72,mat="accent" if fix else "trim",off=0.1)
    s.band(-7.7,4.65,-2.9,16.28,EAVE-0.4,EAVE,mat="trim",off=0.2)
    if fix:
        s.cyl(2.7,-2.4,2.1,4.45,4.72,mat="accent",seg=20)
        s.cyl(2.7,-2.4,2.1,8.02,8.24,mat="accent",seg=20)
        s.cyl(2.7,-2.4,2.66,0,0.8,mat="accent",seg=20)
    else:
        s.cyl(1.8,-0.9,2.18,4.45,4.72,mat="trim",seg=16)
        s.cyl(1.8,-0.9,2.18,8.2,8.6,mat="trim",seg=16)
    s.rail(((-7.3,-4.95),(-0.3,-4.95)),0.7,1.55,n=15)
    if not fix:
        s.box(-4.31,-4.09,-3.42,-3.18,9.0,11.6,"trim")
        s.box(-5.6,-2.8,-3.42,-3.18,9.85,10.07,"trim")
    for u,v in ((-7.7,-2.9),(-7.7,16.28),(4.65,16.28)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,EAVE,"accent" if fix else "trim")
    if not fix: return s
    # ---- Stage 5 judge fixes -------------------------------------------
    def stroke(a,b,c0,x0,h0,x1,h1,mat="accent",th=0.13):
        # Thin strip in the elevation plane of segment a->b; x = metres
        # along the segment from its centre c0 (hand-placed ornament).
        import math as _mm
        du,dh=x1-x0,h1-h0; L=_mm.hypot(du,dh) or 1
        pu,ph=-dh/L*th/2,du/L*th/2; cx,ch=(x0+x1)/2,(h0+h1)/2
        o=[(x0-c0+pu,h0+ph),(x1-c0+pu,h1+ph),(x1-c0-pu,h1-ph),(x0-c0-pu,h0-ph)]
        s.B.poly(s.T(*a),s.T(*b),0.5,1.0,o,mat,0.10)
    def front_stroke(u0,h0,u1,h1,mat="accent",th=0.13):
        stroke((-4.2,-3.2),(-3.2,-3.2),-3.7,u0,h0,u1,h1,mat,th)
    # Restored half-timbered main front gable: pale field over the whole
    # gable triangle, dark timber verticals/horizontals/diagonals either
    # side of the gable sash.
    s.B.g.triangle("trim",P(s.T(-7.05,-3.27),9.05),P(s.T(-1.35,-3.27),9.05),
                   P(s.T(-4.2,-3.27),12.45))
    for u,ht in ((-6.2,10.06),(-5.3,11.14),(-3.1,11.14),(-2.2,10.06)):
        front_stroke(u,9.05,u,ht)
    for h,ua,ub in ((9.85,-6.35,-4.75),(9.85,-3.65,-2.05),
                    (10.85,-5.55,-4.75),(10.85,-3.65,-2.85)):
        front_stroke(ua,h,ub,h)
    front_stroke(-6.9,9.1,-5.35,10.8); front_stroke(-1.5,9.1,-3.05,10.8)
    front_stroke(-5.35,9.1,-6.55,10.35); front_stroke(-3.05,9.1,-1.85,10.35)
    # Red-sandstone sills/lintels on the front sash and tower sash.
    for u in (-6.3,-1.4):
        s.box(u-0.66,u+0.66,-3.4,-3.16,1.02,1.2,"accent")
        s.box(u-0.66,u+0.66,-3.4,-3.16,3.4,3.58,"accent")
    for u in (-6.3,-3.6,-1.6):
        s.box(u-0.62,u+0.62,-3.4,-3.16,4.82,5.0,"accent")
        s.box(u-0.62,u+0.62,-3.4,-3.16,7.95,8.13,"accent")
    for h0,h1 in ((1.35,3.83),(5.1,7.98)):
        s.box(2.08,3.32,-4.62,-4.36,h0-0.18,h0,"accent")
        s.box(2.08,3.32,-4.62,-4.36,h1,h1+0.18,"accent")
        s.box(4.48,4.74,-3.02,-1.78,h0-0.18,h0,"accent")
        s.box(4.48,4.74,-3.02,-1.78,h1,h1+0.18,"accent")
    # Ceramic cresting along the ridges, finials at the ridge ends.
    for v in range(-2,17,2):
        s.box(-1.6,-1.45,float(v)-0.07,float(v)+0.07,12.18,12.52,"trim")
    for v in (-2.6,16.1):
        s.cone(-1.525,v,0.2,12.18,13.0,mat="trim",seg=8)
    for v in range(-3,4):
        s.box(-4.28,-4.12,float(v)-0.07,float(v)+0.07,12.58,12.9,"trim")
    s.cone(-4.2,-3.1,0.2,12.58,13.4,mat="trim",seg=8)
    for u in (1.6,2.6,3.6,4.6):
        s.box(u-0.07,u+0.07,6.92,7.08,11.78,12.08,"trim")
    # Circular-porch balustrade chords + swag frieze blocks under the
    # trim frieze band.
    import math as _m
    pts=[(2.7+2.42*_m.sin(_m.radians(a)),-2.4-2.42*_m.cos(_m.radians(a)))
         for a in (-80,-48,-16,16,48,80)]
    for p,q in zip(pts,pts[1:]): s.rail((p,q),0.7,1.5,n=4)
    for a in range(-64,65,16):
        u=2.7+2.8*_m.sin(_m.radians(a)); v=-2.4-2.8*_m.cos(_m.radians(a))
        s.box(u-0.17,u+0.17,v-0.1,v+0.1,3.34,3.62,"accent")
    # Entry-porch pediment tympanum.
    s.B.g.triangle("trim",P(s.T(-5.15,-5.36),4.98),P(s.T(-2.05,-5.36),4.98),
                   P(s.T(-3.6,-5.36),5.52))
    # East half-timbered open porch over the side entrance.
    s.box(4.6,5.78,5.3,8.7,0,0.65,"accent")
    E(4.65,7.0,1.05,0.65,3.0,"door")
    for v in (5.55,7.0,8.45): s.column(5.55,v,0.65,3.55,r=0.12)
    s.roof_shed_u(4.55,5.85,5.2,8.8,4.2,3.62,over=0.12)
    s.rail(((5.55,5.55),(5.55,6.45)),0.65,1.45,n=3)
    s.rail(((5.55,7.55),(5.55,8.45)),0.65,1.45,n=3)
    s.B.g.triangle("trim",P(s.T(5.9,5.45),3.62),P(s.T(5.9,8.55),3.62),
                   P(s.T(5.9,7.0),4.42))
    def east_stroke(v0,h0,v1,h1,mat="accent",th=0.11):
        stroke((5.9,6.5),(5.9,7.5),7.0,v0,h0,v1,h1,mat,th)
    east_stroke(7.0,3.62,7.0,4.35); east_stroke(5.7,3.68,6.75,4.28)
    east_stroke(8.3,3.68,7.25,4.28); east_stroke(6.0,3.9,8.0,3.9)
    # Half-timbered east gable field above the side porch.
    s.B.g.triangle("trim",P(s.T(4.97,4.2),8.85),P(s.T(4.97,9.8),8.85),
                   P(s.T(4.97,7.0),11.62))
    def egable_stroke(v0,h0,v1,h1):
        stroke((4.9,6.5),(4.9,7.5),7.0,v0,h0,v1,h1,"accent",0.13)
    egable_stroke(7.0,8.85,7.0,11.5)
    for v,ht in ((5.6,10.2),(6.3,10.9),(7.7,10.9),(8.4,10.2)):
        egable_stroke(v,8.85,v,ht)
    egable_stroke(4.6,8.95,6.2,10.75); egable_stroke(9.4,8.95,7.8,10.75)
    egable_stroke(5.3,9.7,8.7,9.7)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "2-1/2 story Queen Anne; eave 8.6 m, main ridge 12.2 m, tower cone/finial 15.6 m estimated from photos (no documented height).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE,TOTAL,
 "2-1/2 story Queen Anne; eave 8.6 m, main ridge 12.2 m, tower cone/finial 15.6 m estimated from photos (no documented height). Stage-5 fix: projecting round tower, green glazed tile, red sandstone, 1/1 sash; carriage house unmodelled (one-of-several).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stages 1-3 retained untouched; candidate is the stage-5 fix.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-pending-rejudge; one-of-several, carriage house unmodelled"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
