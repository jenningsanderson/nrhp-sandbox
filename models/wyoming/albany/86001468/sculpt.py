#!/usr/bin/env python3
"""Vee Bar Ranch Lodge, 2087 WY 130, Laramie vicinity (86001468).
Evidence read/seen: NPS nomination Section 7 + addendum + Photos fetched
to shared Wyoming NPS cache 2026-12-30 (lodge looking west with two-story
porch, bay and brick chimney; lodge looking NE at back/north side with
shed porch and brick chimney; barns, cabins, workshed, corrals also
viewed). Main lodge: 1901 hand-hewn log first floor (single dovetail,
chinking covered with wooden slats), 1911 frame second story with plank
and shingle exterior, gable roof over the whole structure (asphalt
shingles), modern 20 ft back addition + one-story dog-leg addition
(kitchen/dining/storage, non-contributing), foundation and exterior brick
chimney added with them, double-hung 2/2 windows with plain surrounds
frequently paired on first floor and evenly spaced along the sides,
small three-sided bay window on the SW corner (1911), two-story
balustraded porch with simple square posts and stick half-wall on both
levels, hipped porch roof, small square ventilation window centred in
the shingled gable end, back porch with shed roof and corner entrance.
District of 5-6 contributing buildings + corrals; lodge only modelled.
Match: top candidate 646104a3 v5 (OSM+Microsoft ML, 299.8 m2, score
15.5, 34 m from NRHP point, polygon-overlap 0.32): L-shaped outline
21.3x21.0 m bbox = long E-W lodge block plus north-west back-addition
protrusion, matching the documented lodge+additions plan; nearer
identity is not claimed for the barns/cabins west of it.
footprintProblem single value one-of-several. Local frame u east along
the lodge / v north (front/porch side is south, v<0); origin =
footprint ring vertex-mean, never NRHP point.
Stage 5 (2026-12-30 judge fix round, HELD 3.10): back/dog-leg addition
extended to the NW L-outline extent (v=9.8, outline max 10.27), north
shed strip rebuilt as an open back porch, hipped porch roof pitched,
stick half-walls both levels + porch sides, chimneys shrunk/moved to
photo scale (west at gable, east exterior per NE photo), log lower /
shingle upper storeys separated. Filling the outline does not confirm
the plan-fit identity. No arguments; writes rounds/stage-1..3.gltf
(unchanged) and candidate.gltf (= rounds/stage-5.gltf, byte-identical
copy). No generic generator, no photo textures, no Mapillary.
Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '646104a3-4dee-4dba-b0a1-0c891ef589ed', 'version': 5, 'outline': [[-106.0122587, 41.297199], [-106.0120091, 41.2971914], [-106.0120039, 41.2972874], [-106.0121579, 41.2972921], [-106.0121533, 41.2973781], [-106.0122489, 41.2973811], [-106.0122587, 41.297199]]}]
import sys
from pathlib import Path
REF="86001468"; NAME="Vee Bar Ranch Lodge"
GERS="646104a3-4dee-4dba-b0a1-0c891ef589ed"
ANG=0; EAVE=6.4; TOTAL=10.0
WALL=[0.58,0.45,0.34,1]; ROOF=[0.40,0.37,0.34,1]; ACCENT=[0.42,0.28,0.22,1]
TEXTURE="clapboard"
ANCHOR=(-106.0121386, 41.2972882)
WKB="01030000000100000007000000dbe5b6d8c8805ac0b3b3e89d0aa6444048f0d0c1c4805ac084d3275e0aa644402a7b01acc4805ac0a64176830da64440d6b8ed31c7805ac0f96de3aa0da644407682a21ec7805ac0f8054f7c10a644405e3a9cafc8805ac06979799510a64440dbe5b6d8c8805ac0b3b3e89d0aa64440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Lodge block inside the outline's south bar; back addition in the NW
# protrusion (modelled shallower than the outline, which has slack).
U0,U1,V0,V1=-7.8,11.0,-10.3,0.2  # main block; porch fills u -10..U0
AU0,AU1,AV1=-9.0,-1.5,6.2

def build(stage=5):
    s5=stage>=5
    av1=9.8 if s5 else AV1  # stage 5: fill NW L-outline (max v 10.27)
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0.5,-5.0)
    # Stage 1 massing: two-story lodge block, gable roof, one-story back
    # (north-west) addition and north shed-porch strip, SW bay.
    s.prism([(U0,V0),(U1,V0),(U1,V1),(U0,V1)],0,EAVE,mat="wall")
    s.roof_gable(U0,U1,V0,V1,EAVE,9.2,axis="u",over=0.45)
    s.prism([(AU0,V1),(AU1,V1),(AU1,av1),(AU0,av1)],0,3.1,mat="wall")
    if s5:
        s.roof_hip(AU0,AU1,V1,av1,3.15,4.7,2.6,over=0.3)
    else:
        s.roof_shed_v(AU0,AU1,V1,av1,3.9,3.1,over=0.3)
    if s5:
        # Open back porch (not a solid slab): deck, posts, shed roof.
        s.box(-1.5,U1,V1,V1+1.9,0,0.28,"accent")
        for u in (-1.0,1.8,4.6,7.4,10.4):
            s.box(u-0.09,u+0.09,V1+1.72,V1+1.9,0.28,2.75,"trim")
        s.roof_shed_v(-1.5,U1,V1-0.1,V1+2.05,3.55,2.85,over=0.18)
        s.rail(((-1.2,V1+1.82),(10.7,V1+1.82)),0.35,1.15,n=30)
    else:
        s.box(-1.5,U1,V1,V1+2.0,0,2.7,"wall")
        s.roof_shed_v(-1.5,U1,V1,V1+2.0,3.4,2.7,over=0.25)
    s.prism([(-7.6,V0),(-4.9,V0),(-5.5,V0-1.1),(-7.0,V0-1.1)],0,3.0,mat="wall")
    s.pyramid(-6.25,V0-0.55,1.45,0.75,3.0,3.7 if s5 else 3.55,mat="roof")
    if stage<2: return s
    # Stage 2 openings/features. Two-story balustraded porch across the
    # west gable end (photo looking west): decks, square posts, stick
    # half-walls both levels, hipped porch roof.
    for z in (0.25,3.25):
        s.box(-10.0,U0+0.1,V0+0.4,V1-0.4,z-0.25,z,
              "accent" if s5 else "trim")
        for v in (V0+0.6,-7.6,-5.0,-2.4,V1-0.6):
            s.box(-9.95,-9.7,v-0.11,v+0.11,z,z+2.9,"trim")
        s.rail(((-9.82,V0+0.6),(-9.82,V1-0.6)),z+0.1,z+1.05,
               n=30 if s5 else 16)
        if s5:
            # Stick half-walls on porch sides too, plus a mid rail.
            s.rail(((-9.82,V0+0.6),(-9.82,V1-0.6)),z+0.55,z+0.62,n=30)
            for v in (V0+0.6,V1-0.6):
                s.rail(((-9.82,v),(U0+0.05,v)),z+0.1,z+1.05,n=7)
                s.box(-9.95,-9.7,v-0.11,v+0.11,z,z+2.9,"trim")
    if s5:
        # Real hip pitch, tighter overhang (looking-west photo).
        s.roof_hip(-10.15,U0+0.15,V0+0.25,V1-0.25,6.2,7.95,2.3,over=0.15)
        s.band(-10.05,U0+0.05,V0+0.35,V1-0.35,6.02,6.22,mat="trim",off=0.08)
    else:
        s.roof_hip(-10.2,U0+0.2,V0+0.2,V1-0.2,6.35,7.3,1.4,over=0.2)
    s.win(((U0,-4.2),(U0,-5.9)),0.5,1.5,0.25,2.6,"door")
    s.win(((U0,-4.3),(U0,-5.8)),0.5,1.3,3.6,5.9,"rect")
    s.win(((U0,-4.55),(U0,-5.55)),0.5,0.85,7.0,7.85,"rect")  # gable vent
    # South front: paired 2/2 windows first floor, singles above, bay
    # windows, front door east of bay.
    for u in (-2.6,1.2,5.0,8.8):
        for du in (-0.62,0.62):
            s.win(((u+du+0.42,V0),(u+du-0.42,V0)),0.5,0.8,1.05,2.55,"rect")
        s.win(((u+0.5,V0),(u-0.5,V0)),0.5,0.95,3.85,5.85,"rect")
    s.win(((-3.7,V0),(-4.7,V0)),0.5,0.95,0.2,2.6,"door")
    s.win(((-5.7,V0-1.1),(-6.8,V0-1.1)),0.5,1.0,0.9,2.6,"rect")
    if s5:
        # Three-sided bay glazing on the angled faces as well.
        s.win(((-7.6,V0),(-7.0,V0-1.1)),0.5,0.62,0.9,2.6,"rect")
        s.win(((-5.5,V0-1.1),(-4.9,V0)),0.5,0.62,0.9,2.6,"rect")
    # East gable end windows; north back windows above shed porch and
    # on the addition; back-porch corner door.
    for z0,z1 in ((1.05,2.55),(3.85,5.85)):
        s.win(((U1,-3.6),(U1,-4.6)),0.5,0.95,z0,z1,"rect")
        s.win(((U1,-6.6),(U1,-7.6)),0.5,0.95,z0,z1,"rect")
    for u in (1.5,5.0,8.5):
        s.win(((u-0.5,V1),(u+0.5,V1)),0.5,0.95,3.85,5.85,"rect")
    for u in (-7.5,-4.5):
        s.win(((u-0.5,av1),(u+0.5,av1)),0.5,0.95,1.0,2.5,"rect")
    if s5:
        # Addition west/east faces + a door on its north face; back
        # porch corner door in the main north wall at the east end.
        for v in (3.2,6.4):
            s.win(((AU0,v-0.5),(AU0,v+0.5)),0.5,0.95,1.0,2.5,"rect")
            s.win(((AU1,v+0.5),(AU1,v-0.5)),0.5,0.95,1.0,2.5,"rect")
        s.win(((-6.0,av1),(-7.0,av1)),0.5,0.95,0.15,2.45,"door")
        s.win(((9.7,V1),(10.7,V1)),0.5,0.95,0.28,2.5,"door")
        for u in (1.5,5.0,8.5):
            s.win(((u-0.5,V1),(u+0.5,V1)),0.5,0.95,0.9,2.5,"rect")
    else:
        s.win(((9.6,V1+2.0),(10.6,V1+2.0)),0.5,0.95,0.2,2.45,"door")
    # Exterior brick chimneys: west gable end (photo) and east end.
    if s5:
        # Shrunk to photo scale; west stack tight to the gable inside
        # the porch, east stack exterior at the east end (NE photo
        # shows the tall brick stack there, ground to above ridge).
        s.chimney(U0-0.15,-8.3,0,9.7,w=0.85,mat="accent")
        s.chimney(U1-0.05,-2.2,0,10.0,w=0.85,mat="accent")
    else:
        s.chimney(U0+0.2,-8.6,0,10.0,w=1.15,mat="accent")
        s.chimney(U1-0.4,-1.6,2.0,9.9,w=1.05,mat="accent")
    if stage<3: return s
    # Stage 3 materials/refinement: log/frame storey band, foundation,
    # eave trim, corner boards, porch half-wall panels.
    s.band(U0,U1,V0,V1,3.05,3.3,mat="trim",off=0.09)
    s.band(U0,U1,V0,V1,0,0.5,mat="trim",off=0.07)
    s.band(U0,U1,V0,V1,EAVE-0.25,EAVE,mat="trim",off=0.1)
    s.band(AU0,AU1,V1,av1,0,0.5,mat="trim",off=0.07)
    for (u,v) in [(U0,V0),(U1,V0),(U1,V1),(U0,V1)]:
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"trim")
    if not s5: return s
    # Stage 5 materials: hand-hewn log first floor (horizontal courses
    # + slat-covered chinking lines) vs dark plank/shingle frame second
    # story (roof-material overlay skin + shingle courses), asphalt roof.
    s.walls(U0-0.03,U1+0.03,V0-0.03,V1+0.03,3.3,EAVE,mat="roof")
    for u in (U0-0.03,U1+0.03):  # shingled gable ends
        a,b=s.T(u,V0),s.T(u,V1); c=s.T(u,(V0+V1)/2)
        s.B.g.triangle("roof",[a[0],EAVE,-a[1]],[b[0],EAVE,-b[1]],
                       [c[0],9.2,-c[1]])
    for k in range(6):
        hh=0.75+k*0.42
        s.band(U0,U1,V0,V1,hh,hh+0.07,mat="accent",off=0.04)
    for k in range(5):
        hh=3.75+k*0.55
        s.band(U0,U1,V0,V1,hh,hh+0.06,mat="accent",off=0.04)
    # Re-assert storey/eave bands over the upper skin; addition courses.
    s.band(U0,U1,V0,V1,3.05,3.32,mat="trim",off=0.11)
    s.band(U0,U1,V0,V1,EAVE-0.25,EAVE,mat="trim",off=0.12)
    for k in range(5):
        hh=0.75+k*0.45
        s.band(AU0,AU1,V1,av1,hh,hh+0.06,mat="accent",off=0.04)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Lodge only of the Vee Bar district; eave 6.4 m, ridge 9.2 m, chimneys 10.0 m photo-estimated; back addition modelled inside NW outline protrusion (see README).")
# Stage-5 palette: warm log walls (texture carries colour), dark
# asphalt/shingle roof+upper storey, brick-red chimneys/sash accent.
SPEC5=ModelSpec(REF,NAME,GERS,[0.60,0.46,0.32,1],[0.38,0.36,0.33,1],
 [0.52,0.31,0.23,1],TEXTURE,EAVE,TOTAL,
 "Stage 5: lodge only of the Vee Bar district; eave 6.4 m, ridge 9.2 m, chimneys 10.0 m photo-estimated; back addition fills NW L outline, identity still plan-fit only; pending re-judge (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"one-of-several: lodge only of district; low match score, plan-fit identity; pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"one-of-several: lodge only of district; low match score, plan-fit identity; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"one-of-several: lodge only of district; low match score, plan-fit identity; stage 5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
