#!/usr/bin/env python3
"""Mountain Home High School (91000988), 550 E. Jackson, Mountain Home, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1926-27 Mountain Home High School: split-level T plan, classroom and entrance wings flat-roofed, shallow front gable delineating gymnasium, red combed brick, concrete stucco foundation, classroom windows 20-light (5x4), gym/entrance arched fanlight-like window over 24-light rectangular window, metal muntins, concrete sills, pilasters with concrete caps, exaggerated keystones, soldier-brick cornice/arch outlines. Photos viewed from north: gym gable front and arched-window side wing.
MATCH: Top candidate score 108.9 point-in, named Bennett Mountain High School, 1007 m2 complex outline - merged with later school fabric; historic T core modelled inset/demoted additions (footprint_problem: merged). Rejected museum/library name-similar blocks 350-390 m away (museum GERS belongs to 78001061).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 15deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000988"; NAME='Mountain Home High School'; GERS="58e68296-d0bb-4bd1-8f4d-6e99082d4e49"
ANG=15; EAVE=7.2; TOTAL=8.8; W=30.0; D=29.7
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-115.6884317,43.1335021)
FOOTPRINTS=[
 {'gersId': '58e68296-d0bb-4bd1-8f4d-6e99082d4e49', 'version': 2, 'outline': [[-115.6885834, 43.1335981], [-115.6887887, 43.133558], [-115.6886935, 43.1332986], [-115.6884882, 43.1333388], [-115.6885064, 43.1333883], [-115.6882314, 43.1334421], [-115.688252, 43.1334981], [-115.6881657, 43.133515], [-115.6881856, 43.1335691], [-115.6882718, 43.1335522], [-115.6882938, 43.133612], [-115.6885688, 43.1335583], [-115.6885834, 43.1335981]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000062e41bc011ec5cc0642717be19914540ae16331d15ec5cc0410fb56d18914540f0dde68d13ec5cc022cdb3ed0f914540a4abcf3010ec5cc0d9a4ec3e119145408cc5257d10ec5cc0a31529de1291454024c5b6fb0bec5cc06db477a11491454006da1d520cec5cc000ca3a7716914540a7ee25e80aec5cc04243ff041791454000659d3b0bec5cc0ca20d2ca1891454094f029a50cec5cc088a70d3d18914540884270010dec5cc0342db1321a914540f142df8211ec5cc0ff4d39701891454062e41bc011ec5cc0642717be19914540",-115.6884317,43.1335021)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: gym front gable = -v face (photo from north), classroom bar
    # behind it (+v), entrance wings at bar ends. Stage-5: clear T core inset
    # in merged complex (low demoted additions separated), classroom windows
    # in documented sets, flat roofs recessed behind parapets (not slabs).
    s=UVSculptor(PTS,T,_th)
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    def flat(u0,u1,v0,v1,h):
        s.box(u0+0.55,u1-0.55,v0+0.55,v1-0.55,h-0.24,h-0.10,mat='roof')
        for a,b,c,d in ((u0,u1,v0,v0+0.28),(u0,u1,v1-0.28,v1),(u0,u0+0.28,v0,v1),(u1-0.28,u1,v0,v1)):
            s.box(a,b,c,d,h,h+0.30,mat='wall')
        s.band(u0,u1,v0,v1,h-0.42,h-0.14,mat='accent',off=0.10)  # soldier cornice
    s.walls(-17.5,-14.2,-2,7,0,4.2); s.walls(14.2,17.5,-2,7,0,4.2)  # demoted additions
    s.box(-17.5,-14.2,-2,7,4.2,4.36,mat='roof'); s.box(14.2,17.5,-2,7,4.2,4.36,mat='roof')
    s.walls(-13,13,-4,8,0,6.6); flat(-13,13,-4,8,6.6)   # classroom bar
    s.walls(-6.5,6.5,-13.5,-4,0,EAVE)                   # gym stem of T
    s.roof_gable(-6.5,6.5,-13.5,-4,EAVE,8.8,axis='v',over=0.30)
    s.band(-13,13,-4,8,0,0.75,mat='accent',off=0.08)    # stucco foundation
    s.band(-6.5,6.5,-13.5,-4,0,0.75,mat='accent',off=0.08)
    F=((-6.5,-13.5),(6.5,-13.5))
    s.win(F,0.5,2.0,0.55,3.55,'arch',mat='roof')         # gym entrance arch
    s.box(-0.22,0.22,-13.85,-13.45,3.55,4.05,mat='accent')  # exaggerated keystone
    s.steps(F,0.5,w=3.0,top=0.55,n=3)
    for u in (-4.1,4.1):                                # fanlight over 24-light window
        s.win(F,(u+6.5)/13,2.5,4.55,6.55,'arch',mat='roof')
        dark(F,(u+6.5)/13,2.5,1.65,4.15)
        s.box(u-1.45,u+1.45,-13.78,-13.42,4.18,4.48,mat='accent')  # spandrel
    N=((-13,-4),(13,-4))                                # north classroom sets of two
    for cu in (-10.3,10.3):
        for du in (-1.55,1.55):
            dark(N,(cu+du+13)/26,2.35,3.85,6.05); dark(N,(cu+du+13)/26,2.35,1.15,3.35)
            dark(N,(cu+du+13)/26,1.7,0.18,0.85)
    S=((13,8),(-13,8))                                  # south sets of three
    for cu in (-8.5,0,8.5):
        for du in (-2.4,0,2.4): dark(S,(13-(cu+du))/26,1.85,3.85,6.05)
    for seg in (((13,-4),(13,8)),((-13,8),(-13,-4))):   # entrance-wing arches
        s.win(seg,0.5,2.3,4.35,6.25,'arch',mat='roof'); dark(seg,0.5,2.3,1.45,3.95)
        s.win(seg,0.5,1.5,0.15,1.25,'arch',mat='roof')
    for u in (-13,-9.5,-6.5,-2.2,2.2,6.5,9.5,13):       # pilasters + concrete caps
        v=-13.5 if abs(u)<=6.5 else -4
        s.box(u-0.32,u+0.32,v-0.30,v+0.04,0,6.55,mat='wall')
        s.box(u-0.46,u+0.46,v-0.38,v+0.04,6.55,6.92,mat='accent')
    s.chimney(8.5,5.5,6.5,8.45,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
