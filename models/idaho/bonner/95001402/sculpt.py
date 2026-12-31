#!/usr/bin/env python3
"""Priest River High School (95001402), 1020 W. Albeni Hwy., Priest River, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Art Moderne poured-concrete school: basement+first story with second story in center section only, set-back end wings (auditorium/gymnasium), horizontal grooves, long bands of multi-light metal windows, flat roofs with dark tile parapet capping, central recessed entry up long concrete stairs, three tall narrow entry windows with small square windows above and three round openings in outset parapet. Photos: view NW, entry detail, rear SE.
MATCH: Nearest candidate 7.1m (score 32.9) area 2822m2, 97.5x40m complex outline; assumptive flag, merged wings/gym demoted behind main bar at documented scale. Rejected named businesses 280m+ away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001402"; NAME='Priest River High School'; GERS="98566d52-b733-4b9c-a4f3-352763415fe6"
ANG=0; EAVE=7.6; TOTAL=8.4
x0,x1,y0,y1=(-42.5, 55.1, -13.6, 26.4)
WALL=[0.85, 0.83, 0.78, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="concrete"
ANCHOR=(-116.91874292173912,48.1810746)
FOOTPRINTS=[
 {'gersId': '98566d52-b733-4b9c-a4f3-352763415fe6', 'version': 2, 'outline': [[-116.918894, 48.1812258], [-116.9193134, 48.1812274], [-116.919315, 48.1810574], [-116.9192038, 48.1810569], [-116.9192042, 48.1810074], [-116.9192044, 48.1809832], [-116.9191587, 48.180983], [-116.9191589, 48.1809632], [-116.9190821, 48.1809629], [-116.9190822, 48.1809539], [-116.918435, 48.1809513], [-116.9184349, 48.1809606], [-116.918343, 48.1809603], [-116.9183425, 48.1810235], [-116.9182769, 48.1810233], [-116.9182766, 48.1810571], [-116.9180033, 48.181056], [-116.918001, 48.1813109], [-116.9186293, 48.1813135], [-116.9186306, 48.1811718], [-116.9186012, 48.1811717], [-116.9186014, 48.1811468], [-116.9188948, 48.1811479], [-116.918894, 48.1812258]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000669fc728cf3a5dc0811832683217484092f1de07d63a5dc0ce119e753217484039ee940ed63a5dc072d98de32c174840f9d62c3cd43a5dc08a1b5cdf2c1748402256da3dd43a5dc0c0aa1f402b174840b715b13ed43a5dc00e901e752a1748405e15037fd33a5dc0e41071732a174840f3d4d97fd33a5dc0c7e358cd29174840b275ba3dd23a5dc008a5d4ca291748407dd5253ed23a5dc0b54a557f291748401d2098a3c73a5dc097d585692917484052c02ca3c73a5dc0a96e89b729174840ace0b721c63a5dc0eb2f05b529174840b8019f1fc63a5dc05b272ec72b174840068b790cc53a5dc031a880c52b174840a76b370bc53a5dc0b39a09e12c174840afc7e990c03a5dc04e5fcfd72c174840802c4487c03a5dc044f41032351748406f298cd2ca3a5dc06269e04735174840b60600d8ca3a5dc08efa35a3301748403f04b05cca3a5dc0f93a5fa230174840d4c3865dca3a5dc035e37ed12f174840ba9d222ccf3a5dc09a1eb9da2f174840669fc728cf3a5dc08118326832174840",-116.91874292173912,48.1810746)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(-1,0))  # model centre for outward normals (merged complex)
    # Footprint-true U plan (u=east, v=north): classroom bar across the south
    # front, second story in the centre only, auditorium/gym wings set back
    # behind it. Flat roofs throughout: parapet band + flat slab, no shed planes.
    s.walls(-25,23,-13.6,0,0,5.4)  # raised basement + first story, poured concrete
    s.walls(-13,11,-13.6,0,0,EAVE)  # centre second story
    s.B.c=tuple(T(-29,7)); s.walls(-42,-16,-2,17,0,6.6)  # west wing (auditorium)
    s.B.c=tuple(T(34,12)); s.walls(14,55,-2,26,0,7.0)  # east wing (gymnasium)
    s.B.c=tuple(T(-1,0))
    for r,h in (((-25,23,-13.6,0),5.4),((-13,11,-13.6,0),EAVE),((-42,-16,-2,17),6.6),((14,55,-2,26),7.0)):
     s.band(r[0],r[1],r[2],r[3],h-0.5,h,mat='roof',off=0.1)  # dark tile parapet capping
     s.box(r[0]+0.3,r[1]-0.3,r[2]+0.3,r[3]-0.3,h-0.28,h-0.04,mat='roof')  # flat roof slab
    # deep horizontal grooves, closer-spaced on the classroom section
    for h in (0.9,1.8,5.02): s.band(-25,23,-13.6,0,h,h+0.09,mat='roof',off=0.05)
    for h in (5.75,6.55,7.3): s.band(-13,11,-13.6,0,h,h+0.09,mat='roof',off=0.05)
    s.B.c=tuple(T(-29,7))
    for h in (1.8,3.4,5.0): s.band(-42,-16,-2,17,h,h+0.09,mat='roof',off=0.05)
    s.B.c=tuple(T(34,12))
    for h in (1.8,3.6,5.4): s.band(14,55,-2,26,h,h+0.09,mat='roof',off=0.05)
    s.B.c=tuple(T(-1,0))
    # long window bands on the facade: dark backing strip + tall multi-light
    # windows above a basement row, broken only by the central entry bay
    for a,b in ((-24,-9.5),(7.5,22)):
     s.box(a,b,-13.64,-13.58,1.98,4.97,mat='accent')
    F=((-25,-13.6),(23,-13.6))
    for cu in (-22.5,-19,-15.5,-12,9.5,13,16.5,20):
     s.win(F,(cu+25)/48,2.3,2.05,4.9)  # tall first-story band
     s.win(F,(cu+25)/48,1.7,0.55,1.5)  # basement row
    for cu in (-10.8,8.8): s.win(F,(cu+25)/48,2.0,2.05,5.85)  # tall windows flanking entry, centre block
    # set-back wing fronts: tall windows + wing entrance (lettering not modelled);
    # side/rear openings were filled, so those faces stay plain
    s.B.c=tuple(T(-29,7)); W=((-42,-2),(-16,-2))
    for cu in (-39,-35,-31): s.win(W,(cu+42)/26,2.4,2.2,5.2)
    s.win(W,15/26,1.8,0.15,2.9,'door')
    s.B.c=tuple(T(34,12)); E2=((14,-2),(55,-2))
    for cu in (30,37,44,51): s.win(E2,(cu-14)/41,2.6,2.4,5.6)
    s.win(E2,11.5/41,1.8,0.15,2.9,'door')
    s.B.c=tuple(T(-1,0))
    # central Art Moderne entry: outset bay, recessed double doors up long
    # stairs under a canopy on round piers, three tall narrow windows, small
    # square windows above, three round medallions in the outset top panel
    s.box(-8.5,6.5,-14.7,-13.55,0,8.4,mat='wall')
    s.box(-8.5,6.5,-14.82,-14.58,8.05,8.4,mat='roof')  # dark tile capping
    s.box(-7.8,5.8,-14.74,-14.68,6.2,8.35,mat='trim')  # outset medallion panel
    for u in (-8.2,5.6): s.box(u,u+0.6,-14.85,-14.5,0,8.4,mat='trim')  # Moderne fins
    E=((-8.5,-14.7),(6.5,-14.7))
    s.win(E,0.5,2.8,0.9,3.05,'door')  # pair of double doors with transoms
    for du in (-3.6,0,3.6): s.win(E,0.5+du/15,1.65,3.35,6.15)  # three tall narrow windows
    for du in (-3.6,0,3.6): s.win(E,0.5+du/15,1.05,6.38,7.08)  # small square windows above
    for du in (-3.6,0,3.6): s.win(E,0.5+du/15,1.3,7.15,8.4,'disc')  # three round medallions
    s.box(-6.8,4.8,-16.3,-14.6,3.25,3.65,mat='trim')  # entry canopy
    for u in (-6.2,4.2): s.cyl(u,-15.8,0.45,0,3.3,mat='wall')  # round piers, ground to canopy
    s.steps(E,0.5,7.0,0.9,6)  # long concrete stairs
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
