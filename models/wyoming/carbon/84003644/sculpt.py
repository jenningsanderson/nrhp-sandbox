#!/usr/bin/env python3
"""First State Bank of Baggs (Bank Club Bar), 10 S. Miles St., Baggs
(84003644).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (front and side looking west, front facade
looking west, April 1984). One-story log structure (1907-08) covered
early with stamped sheet metal, gable roof, concrete foundation;
oversized pediment with brackets evenly spaced in the gable-end
overhang and beneath the end pent, stylized pediment above the recessed
entry; porch on four tin fluted columns with pedestals and capitals --
the two outside columns square with Ionic treatments, the two inside
round, tapered, Doric; poured-concrete porch floor; five evenly spaced
double-hung 1/1 windows with plain surrounds on the exterior (north)
wall; all decorative elements tin; wide front door flanked by two
oversized set-in windows with three narrow transoms evenly spaced above
door and windows; small recent shed-roof additions on the side (south,
drive-in liquor) and back (west), non-contributing. White-painted metal
in the colour photo, dark roof.
Match: top candidate b2adc0fb v1 named "First State Bank of Baggs"
(OSM, 267.5 m2, score 49.9, name-sim 1.00, 15.1 m from NRHP point);
bbox 29.5x9.7 m -- the long rectangle includes the rear and side shed
additions as well as the original bank, hence footprintProblem too-big
(identity firm by exact name). Local frame u east (front u>0, pediment
gable facing east per photo captions "view is west"), v north; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
rounds/stage-1..3.gltf, rounds/stage-5.gltf and candidate.gltf
(= stage 5, byte-identical copy). Stage 5 (fix round after the
stage-3 judge, mean 2.50 HELD, footprint too-big): main block
shortened to compact photo proportions, south/rear additions shrunk
to small low sheds, pediment widened/steepened with large dark
brackets and a light sign panel, walls brightened to white stamped
metal (plain texture carries the colour), entry/windows enlarged.
No generic generator, no photo textures, no Mapillary.
Pending-rejudge, publishable false."""
FOOTPRINTS=[{'gersId': 'b2adc0fb-b33d-4d1e-9e06-cd6e8239e5c9', 'version': 1, 'outline': [[-107.6592637, 41.035898], [-107.6592613, 41.0359799], [-107.6596107, 41.0359857], [-107.6596131, 41.0359038], [-107.6592637, 41.035898]]}]
import sys
from pathlib import Path
REF="84003644"; NAME="First State Bank of Baggs"
GERS="b2adc0fb-b33d-4d1e-9e06-cd6e8239e5c9"
ANG=0; EAVE=4.2; TOTAL=7.2
WALL=[0.97,0.95,0.90,1]; ROOF=[0.23,0.22,0.21,1]; ACCENT=[0.16,0.20,0.24,1]
TEXTURE="ashlar"
ANCHOR=(-107.6594372, 41.03594185)
WKB="0103000000010000000500000028bc5f6031ea5ac0f4fe3f4e988444402ec14e5631ea5ac01ce846fd9a844440de25cc0f37ea5ac0d44fee2d9b844440d820dd1937ea5ac0ac66e77e9884444028bc5f6031ea5ac0f4fe3f4e98844440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main bank block offset north in the footprint; south shed addition and
# west rear addition fill the rest of the too-big rectangle.
MAIN=(-6.0,11.0,-2.8,4.6)     # u0,u1,v0,v1
SOUTH=(-2.0,10.0,-4.85,-2.8)
REAR=(-14.6,-6.0,-4.2,4.2)

def build(stage=5):
    fix=stage>=5
    # Stage 5: compact historic block; the too-big rectangle no longer
    # dictates its length, and the additions are small low sheds.
    main=(-1.0,11.0,-3.2,4.4) if fix else MAIN
    south=(2.0,9.5,-4.85,-3.2) if fix else SOUTH
    rear=(-7.5,-1.0,-1.5,3.5) if fix else REAR
    ped_v=5.1 if fix else 4.9; ped_top=7.6 if fix else 7.2
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    # Stage 1 massing: main gabled block, recessed porch under the
    # oversized east pediment, low shed additions south and rear.
    u0,u1,v0,v1=main
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(u0,14.6,v0-0.3,v1+0.3,EAVE,7.1 if fix else 6.9,axis="u",over=0.25)
    # Porch floor slab and pediment gable face (oversized, wider/taller
    # than the block behind it, per photos).
    s.box(11.0,14.7,-ped_v,ped_v,0,0.35,"trim")
    if fix:
        s.B.g.triangle("trim",P(T(14.6,ped_v),4.35),P(T(14.6,-ped_v),4.35),P(T(14.6,0),ped_top))
    else:
        s.B.g.triangle("wall",P(T(14.6,-ped_v),4.35),P(T(14.6,ped_v),4.35),P(T(14.6,0),ped_top))
    s.box(11.0,14.6,-ped_v,ped_v,4.05,4.35,"trim")   # entablature / end pent
    a,b,c,d=rear
    s.prism([(a,c),(b,c),(b,d),(a,d)],0,2.5 if fix else 3.0,mat="wall")
    s.roof_shed_u(a,b,c,d,2.3 if fix else 2.7,2.9 if fix else 3.35,over=0.2)
    a,b,c,d=south
    s.prism([(a,c),(b,c),(b,d),(a,d)],0,2.4 if fix else 2.7,mat="wall")
    s.roof_shed_v(a,b,c,d,2.2 if fix else 2.45,2.85 if fix else 3.15,over=0.2)
    if stage<2: return s
    # Stage 2 openings/features: four porch columns (square Ionic
    # outside, round tapered Doric inside), recessed entry with wide
    # door, oversized flanking windows, three narrow transoms above.
    for v in (-4.35,4.35):
        s.box(13.95,14.45,v-0.28,v+0.28,0.35,4.05,"trim")
        s.box(13.85,14.55,v-0.4,v+0.4,3.75,4.05,"trim")
        s.box(13.85,14.55,v-0.4,v+0.4,0.35,0.7,"trim")
    for v in (-1.55,1.55):
        s.column(14.2,v,0.35,4.05,r=0.24,mat="trim")
    dw=1.7 if fix else 1.4
    s.win(((11.0,dw/2),(11.0,-dw/2)),0.5,dw,0.35,2.9 if fix else 2.75,"door")
    for v in (-2.9,2.9):
        ww=2.4 if fix else 2.0
        s.win(((11.0,v+ww/2),(11.0,v-ww/2)),0.5,ww,0.6 if fix else 0.75,2.9 if fix else 2.75,"rect")
    for v in (-2.9,0,2.9):
        tw=1.7 if fix else 1.3
        s.win(((11.0,v+tw/2),(11.0,v-tw/2)),0.5,tw,3.05 if fix else 3.0,3.6 if fix else 3.55,"rect")
    s.steps(((14.7,1.4),(14.7,-1.4)),0.5,w=3.2,top=0.35,n=2)
    # Five evenly spaced 1/1 windows on the north wall; plainer south
    # windows above/behind the shed addition; addition door/windows.
    for u in ((0.8,3.0,5.2,7.4,9.6) if fix else (-3.6,-0.4,2.8,6.0,9.2)):
        s.win(((u-0.45,main[3]),(u+0.45,main[3])),0.5,0.85,1.15,2.95,"rect")
    for u in ((1.0,4.5,8.0) if fix else (-4.0,0.0,4.0,8.0)):
        s.win(((u+0.45,main[2]),(u-0.45,main[2])),0.5,0.85,1.5,3.1,"rect")
    s.win(((6.0,-4.85),(7.2,-4.85)),0.5,1.1,0.1,2.2,"door")
    for u in ((3.2,8.6) if fix else (0.5,8.8)):
        s.win(((u+0.5,-4.85),(u-0.5,-4.85)),0.5,0.95,0.9,2.2,"rect")
    rw=rear[0]
    s.win(((rw,0.55),(rw,-0.55)),0.5,1.0,0.1,2.2,"door")
    for v in ((-0.8,2.6) if fix else (-2.6,2.6)):
        s.win(((rw,v+0.45),(rw,v-0.45)),0.5,0.85,1.0,2.4,"rect")
    if stage<3: return s
    # Stage 3 materials/refinement: pediment brackets in the gable
    # overhang and beneath the pent, stylized pediment over the entry,
    # concrete foundation band, corner pilaster strips, sign panel
    # abstracted on the entablature (lettering not modelled).
    for v in (-4.0,-2.7,-1.35,0,1.35,2.7,4.0):
        h=4.35+(ped_top-4.35)*(1-abs(v)/ped_v)-0.35
        # Stage 5: large dark brackets, as in the photos.
        s.box(14.48 if fix else 14.45,14.72 if fix else 14.75,
              v-(0.15 if fix else 0.11),v+(0.15 if fix else 0.11),
              h-(0.42 if fix else 0.32),h,"roof" if fix else "trim")
    if fix:
        for v in (-4.4,-3.3,-2.2,-1.1,0,1.1,2.2,3.3,4.4):
            s.box(14.48,14.72,v-0.14,v+0.14,3.6,4.05,"roof")
    else:
        s.brackets(((14.6,4.6),(14.6,-4.6)),4.05,n=11)
    s.B.g.triangle("trim",P(T(11.05,-1.5),3.62),P(T(11.05,1.5),3.62),P(T(11.05,0),4.15))
    s.band(main[0],main[1],main[2],main[3],0,0.45,mat="trim",off=0.09)
    s.band(rear[0],rear[1],rear[2],rear[3],0,0.4,mat="trim",off=0.08)
    for v in (main[2],main[3]):
        s.box(10.65,11.05,v-0.22,v+0.22,0,EAVE,"trim")
    # Stage 5: light sign panel on the entablature (lettering abstracted
    # as dark ticks), replacing the dark accent strip.
    s.box(14.55,14.72,-3.4,3.4,4.08,4.32,"trim" if fix else "accent")
    if fix:
        for v in (-2.8,-2.0,-0.7,0.1,1.3,2.1,2.9):
            s.box(14.72,14.76,v-0.16,v+0.16,4.13,4.27,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story stamped-metal bank; eave 4.2 m, pediment peak 7.2 m estimated from photos and 9.7 m footprint width; rear/side shed additions modelled low (see README).")
# Stage-5 materials: bright white stamped metal; the plain (stucco)
# texture carries the colour, no photo texture.
SPEC5=ModelSpec(REF,NAME,GERS,[1.0,0.99,0.96,1],ROOF,ACCENT,"stucco",EAVE,7.6,
 "Stage-5 fix: compact main block, small low shed additions, pediment peak 7.6 m; white stamped metal, dark roof (see README).")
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
