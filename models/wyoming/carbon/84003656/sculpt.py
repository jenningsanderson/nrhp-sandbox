#!/usr/bin/env python3
"""Hugus Hardware (Shively Hardware), 123 E. Bridge St., Saratoga
(84003656).
Identity verified from the nomination itself: Section 7/8 call the
building "Shively Hardware" throughout -- "Hugus put up the building
presently known as Shively Hardware in 1889"; Edward Shively bought the
business in 1925. The Overture candidate named "Shivey Hardware
Company" is the same building (OSM spelling variant), point-in-
footprint at the Bridge/River corner. Evidence read/seen: NPS
nomination Section 7 + continuation sheet + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (east/River side, Bridge/River corner,
Bridge St. front of the two-story section with the one-story section
beyond, Feb 1984; captions "Shively Hardware").
Two attached-row frame buildings on the southwest corner of Bridge
(north) and River (east) Streets: the original one-story 1888
mercantile/hardware (east, by River St.) with false front/wood
parapet, gable roof under corrugated metal, painted clapboard, large
six-pane storefront windows, recessed double doors and transom,
decorative recessed wood panels below the windows, a large corrugated
metal overhang on very large plain wood brackets obscuring part of the
north side, small south storage addition with fixed windows and a large
double wood panel door facing River St., its sloped roof continuing the
main roofline; and the two-story 1899 building (west) with sloped roof,
iron pilasters, large display windows with transoms and lower panels
beside two recessed entries (one remaining, east side; some windows
covered with masonite), metallic siding manufactured to look like brick
over the second story and all sides, paired 1/1 double-hung second-
floor windows (east pair noticeably larger), plain surrounds, west
second-story windows covered, slightly elevated metal cornice with
dentil molding, large paired brackets and wood bull's-eye blocks, west
side wall stepped.
Match: top candidate ba7eb589 v2 named "Shivey Hardware Company"
(OSM+Microsoft ML, 1123.1 m2, height 5.0 m, score 103.5,
point-in-footprint, name-sim 0.54) -- identity firm (see above) but
the L-shaped outline (44.4x36.7 m) also takes in the mechanics shop and
warehouses south of the historic pair, hence footprintProblem too-big.
Historic pair modelled along the north (Bridge St.) strip, warehouse
mass low and plain to the south. Local frame u east, v north; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
rounds/stage-1..3.gltf, rounds/stage-5.gltf and candidate.gltf
(= stage 5, byte-identical copy). Stage 5 (fix round after the
stage-3 judge, mean 2.40 HELD, footprint too-big): one-story
false-front parapet raised well above the storefront with sign band
and a larger bracketed overhang, Bridge St. frontage rebalanced so
neither historic block fills the 44 m outline (later attachments low,
plain, distinct), paired upper windows enlarged (east pair larger),
documented masonite bays covered instead of glazed, dentil/bracket/
bull's-eye cornice strengthened, painted-clapboard one-story section
separated from the metal brick-look two-story section (plain texture
carries the colour). No generic generator, no photo textures, no
Mapillary. Pending-rejudge, publishable false."""
FOOTPRINTS=[{'gersId': 'ba7eb589-9044-45e8-adf4-51bff044e203', 'version': 2, 'outline': [[-106.8062377, 41.4545657], [-106.8062323, 41.454723], [-106.8067646, 41.4547204], [-106.8067592, 41.454391], [-106.806542, 41.454391], [-106.8065366, 41.4545659], [-106.8062377, 41.4545657]]}]
import sys
from pathlib import Path
REF="84003656"; NAME="Hugus Hardware"
GERS="ba7eb589-9044-45e8-adf4-51bff044e203"
ANG=0; EAVE=7.6; TOTAL=8.2
WALL=[0.62,0.53,0.44,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.15,0.19,0.23,1]
TEXTURE="brick"
ANCHOR=(-106.80651207, 41.4545595)
WKB="010300000001000000070000005893026699b35ac012b177352fba4440a65e5c4f99b35ac098defe5c34ba44408324fd07a2b35ac07a692f4734ba4440d1ef56f1a1b35ac0624cfa7b29ba44406d3656629eb35ac0624cfa7b29ba4440bb01b04b9eb35ac03b3025372fba44405893026699b35ac012b177352fba4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint u -21..23.3, v -18.6..18.1; north strip v 0.7..18 is the
# historic pair (two-story west, one-story east by River St.), the
# south-west block is warehouse/mechanics mass inside the outline.
TWO=(-21.0,3.0,0.7,18.0)
ONE=(3.0,23.2,0.7,18.0)
WARE=(-20.6,-2.5,-18.6,0.7)

def build(stage=5):
    fix=stage>=5
    # Stage 5 frontage: two-story 18 m, one-story 14 m, then a low plain
    # later attachment east; warehouse/mechanics low and distinct south.
    two=(-19.0,-1.0,0.7,18.0) if fix else TWO
    one=(-1.0,13.0,0.7,18.0) if fix else ONE
    ware=(-19.0,-4.0,-18.6,0.7) if fix else WARE
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: two-story sloped-roof block west, one-story
    # gabled block east behind its false-front parapet, low warehouse
    # mass south (non-historic, inside the too-big footprint).
    u0,u1,v0,v1=two
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_shed_v(u0,u1,v0,v1,6.9,8.2,over=0.25)
    a,b,c,d=one
    # Painted clapboard (trim) vs metal brick-look siding (wall texture).
    s.prism([(a,c),(b,c),(b,d),(a,d)],0,4.7,mat="trim" if fix else "wall")
    if fix:
        s.roof_gable(a,b,c,d,4.7,6.0,axis="u",over=0.25,gable="trim")
        s.box(a,b,17.5,18.05,4.7,7.4,"trim")    # tall false front
        s.prism([(13.0,2.0),(23.2,2.0),(23.2,17.0),(13.0,17.0)],0,3.8,mat="trim",cap="roof")
    else:
        s.roof_gable(a,b,c,d,4.7,6.6,axis="u",over=0.25)
        s.box(a,b,17.55,18.05,4.7,5.9,"wall")        # false front / parapet
    a,b,c,d=ware
    s.prism([(a,c),(b,c),(b,d),(a,d)],0,3.6 if fix else 4.1,
            mat="trim" if fix else "wall",cap="roof")
    if stage<2: return s
    # Stage 2 openings/features. Two-story Bridge St. front: iron
    # pilasters, display windows with transoms and lower panels, one
    # recessed entry at the east side, masonite-covered bays west,
    # paired 1/1 windows above (east pair larger). One-story front:
    # six-pane storefront windows, recessed double doors, transom,
    # recessed panels below; River St. east side windows and the
    # storage addition's double panel door.
    if fix:
        # Two-story front: pilasters, one glazed display bay (east),
        # two masonite-covered bays (west, per photos), recessed entry,
        # enlarged paired 1/1 upper windows, east pair larger.
        for u in (-18.6,-13.0,-7.5,-1.4):
            s.box(u-0.24,u+0.24,17.85,18.2,0,4.35,"trim")
        for u in (-15.8,-10.2):
            s.box(u-2.4,u+2.4,17.95,18.14,0.15,4.25,"trim")  # masonite
            for du in (-1.2,0,1.2):
                s.box(u+du-0.04,u+du+0.04,18.14,18.18,0.15,4.25,"accent")
        u=-4.6
        s.win(((u+2.3,18.0),(u-2.3,18.0)),0.5,4.4,0.95,3.5,"rect")
        s.win(((u+2.3,18.0),(u-2.3,18.0)),0.5,4.4,3.65,4.25,"rect")
        s.box(u-2.3,u+2.3,17.9,18.12,0.15,0.9,"trim")
        s.win(((-1.1,18.0),(-2.9,18.0)),0.5,1.7,0.1,3.1,"door")
        s.win(((-1.1,18.0),(-2.9,18.0)),0.5,1.7,3.3,4.1,"rect")
        for u,w in ((-15.8,1.25),(-10.2,1.25),(-4.6,1.55)):
            for du in (-0.95,0.95):
                s.win(((u+du+w/2,18.0),(u+du-w/2,18.0)),0.5,w,4.95,7.05,"rect")
        for v in (4.0,9.0,14.0):
            s.box(-19.12,-18.9,v-0.6,v+0.6,4.95,7.05,"trim")
        # One-story front: six-pane storefront, recessed double doors.
        for u in (2.6,9.4):
            s.win(((u+2.1,18.0),(u-2.1,18.0)),0.5,4.0,0.95,3.6,"rect")
            s.box(u-2.1,u+2.1,17.9,18.12,0.15,0.9,"wall")
        s.win(((7.0,18.0),(5.0,18.0)),0.5,2.0,0.1,3.2,"door")
        s.win(((8.2,18.0),(3.8,18.0)),0.5,4.2,3.45,4.25,"rect")
        for v in (13.5,8.5):
            s.win(((13.0,v-0.6),(13.0,v+0.6)),0.5,1.1,1.2,3.2,"rect")
        s.win(((23.2,2.2),(23.2,4.4)),0.5,2.0,0.1,2.9,"door")
        for u in (-15.0,-8.0):
            s.win(((u-1.4,-18.6),(u+1.4,-18.6)),0.5,2.6,0.1,3.0,"door")
        if stage<3: return s
        # Strengthened cornice: dentils, paired brackets, bull's-eyes.
        s.box(-19.15,-0.85,17.8,18.35,7.5,8.05,"trim")
        for u in [x/2 for x in range(-37,-1,2)]:
            s.box(u-0.15,u+0.15,18.05,18.38,7.12,7.5,"trim")
        for u in (-15.8,-10.2,-4.6):
            s.box(u-0.85,u-0.4,17.95,18.38,6.8,7.5,"trim")
            s.box(u+0.4,u+0.85,17.95,18.38,6.8,7.5,"trim")
            s.win(((u+0.38,18.1),(u-0.38,18.1)),0.5,0.72,7.58,8.02,"disc")
        # Larger bracketed corrugated overhang + tall parapet sign band.
        s.roof_shed_v(-0.8,12.8,17.9,20.6,4.6,3.85,over=0.05)
        for u in (0.5,4.0,7.5,11.0,12.6):
            s.box(u-0.2,u+0.2,18.0,20.4,3.4,3.85,"trim")
            s.box(u-0.2,u+0.2,17.95,18.3,2.7,3.85,"trim")
        s.box(-1.0,13.0,17.45,18.12,7.4,7.58,"trim")
        s.box(1.5,10.5,18.05,18.2,5.85,6.6,"wall")   # sign band
        for u in (2.6,3.6,4.6,5.8,6.8,7.8,8.8,9.7):
            s.box(u-0.28,u+0.28,18.2,18.24,6.05,6.42,"trim")  # lettering abstracted
        s.box(-17.0,-3.0,18.02,18.2,4.35,4.8,"accent")
        s.band(two[0],two[1],two[2],two[3],0,0.4,mat="trim",off=0.08)
        s.band(one[0],one[1],one[2],one[3],0,0.4,mat="wall",off=0.08)
    else:
        for u in (-20.6,-14.5,-8.5,-2.5,2.6):
            s.box(u-0.22,u+0.22,17.85,18.18,0,4.35,"trim")
        for u in (-17.5,-11.5,-5.5):
            s.win(((u+2.3,18.0),(u-2.3,18.0)),0.5,4.4,0.95,3.5,"rect")
            s.win(((u+2.3,18.0),(u-2.3,18.0)),0.5,4.4,3.65,4.25,"rect")
            s.box(u-2.3,u+2.3,17.9,18.12,0.15,0.9,"trim")
        s.win(((1.9,18.0),(0.1,18.0)),0.5,1.7,0.1,3.1,"door")
        s.win(((1.9,18.0),(0.1,18.0)),0.5,1.7,3.3,4.1,"rect")
        for u,w in ((-17.5,1.0),(-11.5,1.0),(-5.5,1.0),(0.6,1.35)):
            for du in (-0.85,0.85):
                s.win(((u+du+w/2,18.0),(u+du-w/2,18.0)),0.5,w,5.15,6.95,"rect")
        for v in (4.0,9.0,14.0):   # west wall, covered windows
            s.box(-21.12,-20.9,v-0.55,v+0.55,5.15,6.95,"trim")
        for u in (7.5,18.5):
            s.win(((u+2.6,18.0),(u-2.6,18.0)),0.5,5.0,0.95,3.6,"rect")
            s.box(u-2.6,u+2.6,17.9,18.12,0.15,0.9,"trim")
        s.win(((14.1,18.0),(11.9,18.0)),0.5,2.0,0.1,3.2,"door")
        s.win(((15.6,18.0),(10.4,18.0)),0.5,5.0,3.45,4.25,"rect")
        for v in (13.5,8.5):
            s.win(((23.2,v-0.6),(23.2,v+0.6)),0.5,1.1,1.2,3.2,"rect")
        s.win(((23.2,2.2),(23.2,4.4)),0.5,2.0,0.1,2.9,"door")
        for u in (-16.0,-8.0):     # warehouse south openings, plain
            s.win(((u-1.4,-18.6),(u+1.4,-18.6)),0.5,2.6,0.1,3.0,"door")
        if stage<3: return s
        # Stage 3 materials/refinement: elevated metal cornice with dentils,
        # paired brackets and bull's-eye blocks on the two-story front;
        # corrugated overhang on large plain brackets over the one-story
        # north front; parapet cap and storefront sign band abstracted.
        s.box(-21.15,3.15,17.8,18.3,7.55,8.05,"trim")
        for u in range(-20,3,2):
            s.box(u-0.14,u+0.14,18.05,18.32,7.2,7.55,"trim")
        for u in (-17.5,-11.5,-5.5,0.6):
            s.box(u-0.75,u-0.35,17.95,18.3,6.85,7.55,"trim")
            s.box(u+0.35,u+0.75,17.95,18.3,6.85,7.55,"trim")
            s.win(((u+0.32,18.05),(u-0.32,18.05)),0.5,0.6,7.62,8.0,"disc")
        s.roof_shed_v(3.2,23.0,17.9,20.1,4.55,3.95,over=0.05)
        for u in (5.0,10.0,15.0,20.0,22.6):
            s.box(u-0.16,u+0.16,18.0,19.9,3.55,3.95,"trim")
            s.box(u-0.16,u+0.16,17.95,18.25,2.9,3.95,"trim")
        s.box(3.0,23.2,17.5,18.1,5.9,6.08,"trim")
        s.box(-19.0,-1.0,18.02,18.2,4.35,4.95,"accent")
        s.band(TWO[0],TWO[1],TWO[2],TWO[3],0,0.4,mat="trim",off=0.08)
        s.band(ONE[0],ONE[1],ONE[2],ONE[3],0,0.4,mat="trim",off=0.08)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story 1899 section eave 7.6 m, cornice/sloped roof 8.2 m; one-story 1888 section parapet 5.9 m, gable 6.6 m; warehouse mass 4.1 m -- estimated from photos, footprint height 5.0 m is ML for the merged outline.")
# Stage-5 materials: metal brick-look siding colour on the two-story
# section (plain brick texture carries it); painted clapboard one-story
# section in trim. No photo texture.
SPEC5=ModelSpec(REF,NAME,GERS,[0.60,0.44,0.35,1],ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5 fix: two-story eave 7.6 m/cornice 8.2 m; one-story false-front parapet 7.4 m over subordinate 6.0 m gable; later attachments low/plain (see README).")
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
