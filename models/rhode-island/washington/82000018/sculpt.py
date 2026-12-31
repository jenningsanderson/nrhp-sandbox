#!/usr/bin/env python3
"""Gardencourt (82000018), Narragansett, Washington County, RI.
Evidence: c.1888 William Gibbons Preston Shingle Style, 2.5 storeys, far back from street; fieldstone ground-floor walls, dark-stained shingles above; gable roof sweeps down east to cover veranda (now enclosed), small eyebrow window and polygonal dormer in east slope, polygonal dormer centred west slope with small pavilion south of it; north gable overhangs truncated corners of two lower floors; two-storey shingled service wing attached south (later). Garage/caretaker near street not modelled.
Evidence: Photo 1 viewed: east veranda with stone base, steep shingled gable, polygonal dormer, eyebrow, north gable overhang.
Match: Candidate 9af01d44 score 30.3, dist 9.7 m, area ~324 m2, height 6.80 m, elongated N-S footprint east/deep on lot converging with house+service wing; assumptive (score <34, margin small vs dc9b31e1 366.7 m2 west/northwest, likely 1987 Gibson Court condominium building now surrounding Gardencourt), held. Mapillary 300 m: 0 panoramas.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-9 final fix iteration (candidate)."""
import sys
from pathlib import Path
REF="82000018"; NAME="Gardencourt"; GERS="9af01d44-498f-42fa-a3e7-569b1ae0de98"
ANG=12; EAVE=7.6; TOTAL=11.2
WALL=[0.32, 0.27, 0.22]; ROOF=[0.28, 0.25, 0.22]; ACCENT=[0.48, 0.42, 0.35]; TEXTURE="shingle"  # dark-stained shingles / dark shingle roof+glass / fieldstone ground floor
ANCHOR=(-71.46010337272727, 41.42249058181818)
FOOTPRINTS=[
 {'gersId': '9af01d44-498f-42fa-a3e7-569b1ae0de98', 'version': 4, 'outline': [[-71.4602087, 41.4223905], [-71.4602159, 41.4223738], [-71.4601295, 41.4223528], [-71.4601242, 41.422365], [-71.4600645, 41.4223505], [-71.4600367, 41.4224146], [-71.4600965, 41.4224291], [-71.4600729, 41.4224836], [-71.4600136, 41.4224691], [-71.4599813, 41.4225437], [-71.4600206, 41.4225533], [-71.4600131, 41.4225706], [-71.4600477, 41.4225791], [-71.4600465, 41.4225817], [-71.4600909, 41.4225925], [-71.460092, 41.4225898], [-71.4601233, 41.4225974], [-71.4601435, 41.4225507], [-71.4601585, 41.4225543], [-71.4601762, 41.4225132], [-71.4601885, 41.4225162], [-71.4602296, 41.4224213], [-71.4602087, 41.4223905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000006bf5300f74dd51c00fd253e410b6444059e6632d74dd51c0f8d73c5810b64440309b00c372dd51c0e0af13a80fb6444048c6c5ac72dd51c0cefc6a0e10b644403d635fb271dd51c08179c8940fb644406d5dc53d71dd51c02d2d7eae11b644404320973872dd51c07ab0202812b64440a8d19ad571dd51c0558c4ef113b64440c6ede1dc70dd51c00809ac7713b644406111685570dd51c0bf5076e915b644401f1f3efa70dd51c08f28fe3916b64440d20ec9da70dd51c024a01dcb16b644406786e86b71dd51c08f3c6b1217b64440ea08e06671dd51c0adb13a2817b64440fb2b1a2172dd51c07784d38217b64440ae49b72572dd51c0c44f2d6c17b644402b68ffa872dd51c0f42feeab17b64440e3fdb8fd72dd51c072b32e2416b644407e1ea33c73dd51c060a4614216b644407259e08673dd51c06c109ce914b64440b35f77ba73dd51c0dd83c60215b64440ad29da6674dd51c02151b2e611b644406bf5300f74dd51c00fd253e410b64440",-71.46010337272727,41.42249058181818)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=T(-2.0,4.5)  # stage-5: openings proud; outward from main-house centre
    # stage-1 massing recomposed: main 2.5-storey block first; east gable slope
    # sweeps continuously down over the enclosed veranda; service wing subordinate south
    s.band(-7.0,3.0,-2.0,11.0,0,7.6,mat='wall',off=0.015)
    s.roof_shed_u(-7.35,-2.0,-2.3,11.35,7.6,11.2,mat='roof')  # west slope
    s.roof_shed_u(-2.0,8.45,-2.3,9.6,11.2,4.3,mat='roof')  # stage-7: east sweep eave raised over veranda (was near-ground slab)
    s.roof_shed_u(-2.0,3.35,9.6,11.35,11.2,7.6,mat='roof')  # east slope north of veranda
    for _v,_sgn in ((11.0,1),(-2.0,-1)):  # gable triangles (north overhangs, see stage-3)
        from sculpt_lib import P as _P
        s.B.g.triangle('wall',_P(T(-7.0,_v),7.6),_P(T(3.0,_v),7.6),_P(T(-2.0,_v),11.2))
    s.band(3.0,8.0,-1.0,9.0,0,4.3,mat='wall',off=0.015)  # enclosed veranda, taller glazed storey under raised eave
    s.band(-5.5,2.5,-14.0,-2.0,0,5.4,mat='wall',off=0.015); s.roof_gable(-5.5,2.5,-14.0,-2.0,5.4,7.5,axis='v',over=0.26)  # two-storey service wing, subordinate
    s.box(-2.45,-1.55,6.55,7.45,10.3,11.95,mat='accent'); s.box(-2.52,-1.48,6.48,7.52,11.95,12.1,mat='accent')  # stone chimney
    # stage-2 identity/openings
    for v in (3.1,5.6,8.0): s.win(((8.0,v-0.95),(8.0,v+0.95)),0.5,1.85,1.3,3.95,mat='roof')  # stage-7: large veranda glazing, full height to raised eave
    s.win(((8.0,0.1),(8.0,1.3)),0.5,1.05,0.15,3.55,'door'); s.box(8.0,8.16,0.28,1.12,0.18,3.52,mat='trim')  # veranda door (light, Photo east)
    s.steps(((8.0,0.1),(8.0,1.3)),0.5,w=1.7,top=0.45,n=3)
    for v in (0.5,3.5,6.5,9.5):  # large regular west windows, both floors
        s.win(((-7.0,v-0.65),(-7.0,v+0.65)),0.5,1.15,1.35,3.35,mat='roof'); s.win(((-7.0,v-0.65),(-7.0,v+0.65)),0.5,1.15,4.55,6.75,mat='roof')
    for u in (-5.2,-2.0,1.2):  # north gable-end windows
        s.win(((u-0.65,11.0),(u+0.65,11.0)),0.5,1.15,1.35,3.35,mat='roof'); s.win(((u-0.65,11.0),(u+0.65,11.0)),0.5,1.15,4.55,6.75,mat='roof')
    s.win(((-2.65,11.0),(-1.35,11.0)),0.5,1.1,8.3,10.1,mat='roof')
    s.win(((3.0,10.0),(3.0,11.0)),0.5,0.9,4.6,6.7,mat='roof')
    for v in (-12.2,-9.4,-6.6,-3.8):  # service wing: regular large windows, east+west+south
        s.win(((2.5,v-0.6),(2.5,v+0.6)),0.5,1.05,1.25,3.2,mat='roof'); s.win(((2.5,v-0.6),(2.5,v+0.6)),0.5,1.05,3.65,5.15,mat='roof')
        s.win(((-5.5,v-0.6),(-5.5,v+0.6)),0.5,1.05,1.25,3.2,mat='roof'); s.win(((-5.5,v-0.6),(-5.5,v+0.6)),0.5,1.05,3.65,5.15,mat='roof')
    for u in (-4.0,-1.5,1.0):
        s.win(((u-0.6,-14.0),(u+0.6,-14.0)),0.5,1.05,1.25,3.2,mat='roof'); s.win(((u-0.6,-14.0),(u+0.6,-14.0)),0.5,1.05,3.65,5.15,mat='roof')
    # polygonal dormer in east slope (south) + eyebrow window (north), Photo east elevation
    # stage-9: dormer rebuilt with a true polygonal (half-octagon) plan and a
    # faceted polygonal roof fanning to one apex, replacing the gabled
    # s.dormer() body that read as a plain gabled dormer at stage-7. Plan
    # points run back-south -> angled cheek -> front face -> angled cheek ->
    # back-north, embedded in the east sweep; windows on front + both
    # angled faces, as in the east-elevation photo.
    from sculpt_lib import P as _P9
    _ep=[(2.6,-0.3),(3.9,0.35),(4.55,0.95),(4.55,2.25),(3.9,2.85),(2.6,3.5)]
    for _i in range(len(_ep)-1):
        s.seg(_ep[_i],_ep[_i+1],6.7,9.2,'wall',off=0.02)
        s.seg(_ep[_i],_ep[_i+1],9.02,9.22,'trim',off=0.045)  # eave trim following the polygon
    s.win(((4.55,1.0),(4.55,2.2)),0.5,1.05,7.45,8.9,mat='roof')  # front sash
    s.win(((3.9,0.35),(4.55,0.95)),0.5,0.52,7.5,8.85,mat='roof')  # angled-cheek sashes
    s.win(((4.55,2.25),(3.9,2.85)),0.5,0.52,7.5,8.85,mat='roof')
    _ee=[(2.45,-0.45),(3.95,0.2),(4.72,0.82),(4.72,2.38),(3.95,3.0),(2.45,3.65)]  # eave polygon, slight overhang
    for _i in range(len(_ee)):
        _a=_ee[_i]; _b=_ee[(_i+1)%len(_ee)]
        s.B.g.triangle('roof',_P9(T(*_a),9.2),_P9(T(*_b),9.2),_P9(T(3.3,1.6),10.35))  # faceted polygonal roof to apex
    # stage-7: eyebrow window proud of east slope, trim-framed, hooded
    s.box(5.0,6.05,6.1,9.3,5.3,6.25,mat='roof')
    s.box(6.02,6.14,6.0,9.4,6.25,6.38,mat='trim'); s.box(6.02,6.14,6.0,9.4,5.18,5.32,mat='trim')
    s.box(6.02,6.14,6.0,6.16,5.18,6.38,mat='trim'); s.box(6.02,6.14,9.24,9.4,5.18,6.38,mat='trim')
    s.box(4.8,6.25,5.9,9.5,6.38,6.68,mat='wall')  # eyebrow hood
    # polygonal dormer centred west slope + small pavilion south of it
    # stage-9: same polygonal rebuild as the east dormer (half-octagon plan,
    # angled-cheek sashes, faceted roof to one apex), mirrored to the west
    _wp=[(-4.9,3.1),(-6.1,3.75),(-6.75,4.15),(-6.75,4.85),(-6.1,5.25),(-4.9,5.9)]
    for _i in range(len(_wp)-1):
        s.seg(_wp[_i],_wp[_i+1],7.6,9.55,'wall',off=0.02)
        s.seg(_wp[_i],_wp[_i+1],9.37,9.57,'trim',off=0.045)
    s.win(((-6.75,4.2),(-6.75,4.8)),0.5,0.52,7.95,9.3,mat='roof')
    s.win(((-6.1,3.75),(-6.75,4.15)),0.5,0.42,8.0,9.25,mat='roof')
    s.win(((-6.75,4.85),(-6.1,5.25)),0.5,0.42,8.0,9.25,mat='roof')
    _we=[(-4.75,2.95),(-6.15,3.6),(-6.92,4.02),(-6.92,4.98),(-6.15,5.4),(-4.75,6.05)]
    for _i in range(len(_we)):
        _a=_we[_i]; _b=_we[(_i+1)%len(_we)]
        s.B.g.triangle('roof',_P9(T(*_a),9.55),_P9(T(*_b),9.55),_P9(T(-5.7,4.5),10.6))
    # stage-3 materials/refinement
    s.band(-7.0,3.0,-2.0,11.0,0,3.35,mat='accent',off=0.03)  # fieldstone ground floor, main house
    s.band(3.0,8.0,-1.0,9.0,0,1.15,mat='accent',off=0.03)  # veranda stone base
    s.box(8.35,8.62,-1.2,9.2,4.02,4.34,mat='wall')  # stage-7: eave fascia separating sweep from glazing
    for _v in (1.85,4.35,6.8): s.box(7.98,8.16,_v-0.09,_v+0.09,1.15,4.02,mat='trim')  # veranda glazing mullion posts
    s.box(7.98,8.14,1.5,8.9,2.55,2.68,mat='trim')  # veranda glazing transom rail
    s.band(-5.5,2.5,-14.0,-2.0,0,3.1,mat='accent',off=0.03)  # service-wing stone ground floor
    s.box(-7.35,3.35,10.85,11.5,7.45,7.85,mat='wall')  # north gable overhang
    s.seg((3.0,9.7),(1.7,11.02),0,7.45,'accent',off=0.02); s.seg((-7.0,9.7),(-5.7,11.02),0,7.45,'accent',off=0.02)  # truncated north corners
    s.band(-8.35,-7.0,-0.6,2.2,0,5.3,mat='wall',off=0.015); s.roof_hip(-8.35,-7.0,-0.6,2.2,5.3,6.6,0.55)  # west pavilion
    s.win(((-8.35,0.15),(-8.35,1.45)),0.5,1.1,1.4,3.6,mat='roof'); s.win(((-8.35,0.15),(-8.35,1.45)),0.5,1.0,3.9,5.1,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 11.2m from documented storeys/form and nomination photos; Overture height 6.804747581481934.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-9 (texture/colour from stage-5): explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
