#!/usr/bin/env python3
"""Morehead City Municipal Building (04000828), 202 S. Eighth St., Morehead City.
Evidence: 1926 Florentine Renaissance, two-story stuccoed brick, pale-yellow walls, limestone trim/quoins/beltcourses, five-bay east facade with center three bays as in-antis porch: two full-height engaged Ionic stone columns, entablature frieze inscribed MUNICIPAL BUILDING, upper banks of three 9/9 sash per center bay, quatrefoil blind tracery over outer first-story windows, scrolled broken-arch pediment+cartouche over entrance, wide steps; north (Evans St) and south elevations three bays, central entrances, 8/8+6/6 (N) and 6/6 (S) sash; low hipped roof wide overhanging eaves (tile replaced asphalt, raised full hip); west two-story flat-roof mid-section to contemporary two-story firehouse, garage bay north with NO.1 lintel, five second-story fanlight windows, chimney SE corner of firehouse, one-story south addition. NPS PDFs not digitized; NC HPO nomination PDF (CR0845) Section 7 read.
MATCH: score 26.5 (<34), nearest 13.5 m, area 536.3 m2 rectangle 25.1x21.3 m; named neighbours Weichert/Downeast Bound/British Dance Academy at 20-21 m rejected by name/size. Corner of Evans & Eighth matches address 202 S Eighth; rectangle plausibly main block+west firehouse merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4.9deg, W=25.1m D=21.3m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="04000828"; NAME='Morehead City Municipal Building'; GERS="19e7065a-491f-4600-ba40-b0f08e131d79"
ANG=-4.9; EAVE=7.6; TOTAL=9.8; W=25.1; D=21.3
WALL=[0.88, 0.8, 0.58, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stucco"
ANCHOR=(-76.71304415,34.72020173)
FOOTPRINTS=[
 {'gersId': '19e7065a-491f-4600-ba40-b0f08e131d79', 'version': 2, 'outline': [[-76.7129182, 34.7200962], [-76.7128976, 34.7202879], [-76.7131701, 34.7203072], [-76.7131907, 34.7201156], [-76.7129182, 34.7200962]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000496ea873a02d53c0a87cbe1c2c5c41406759411da02d53c02e1ad764325c41400bff3394a42d53c06389bd06335c4140ed139beaa42d53c072ab7bbf2c5c4140496ea873a02d53c0a87cbe1c2c5c4140",-76.71304415,34.72020173)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s = UVSculptor(PTS, T, _th)
    # Articulated massing inside the merged footprint (u E-W, east facade at
    # +u): main block east under its low hip roof, recessed flat-roof west
    # mid-section (connector), separate two-story firehouse west, one-story
    # south addition against the connector.
    s.walls(2.5, 12.5, -10.6, 10.6, 0, 7.6)                 # main block
    s.roof_hip(2.5, 12.5, -10.6, 10.6, 7.6, 9.8, 4.2, over=0.7)
    s.walls(-3.5, 2.5, -7.5, 7.5, 0, 6.9)                   # flat-roof connector
    s.box(-3.7, 2.7, -7.7, 7.7, 6.9, 7.15, mat='roof')
    s.walls(-12.5, -3.5, -9.5, 10.6, 0, 7.2)                # firehouse
    s.box(-12.7, -3.3, -9.7, 10.8, 7.2, 7.45, mat='roof')
    s.band(-12.5, -3.5, -9.5, 10.6, 6.75, 7.2, mat='trim', off=0.08)
    s.walls(-3.5, 2.5, -10.6, -7.5, 0, 3.6)                 # south addition
    s.roof_shed_v(-3.5, 2.5, -10.6, -7.5, 3.6, 4.1, over=0.2)
    # Openings: east five-bay facade (outer singles, three wide upper banks)
    Rt = ((12.5, -10.6), (12.5, 10.6))
    for t in (0.1, 0.9):
        s.win(Rt, t, 1.3, 1.2, 3.6); s.win(Rt, t, 1.3, 4.6, 6.9)
    for t in (0.3, 0.5, 0.7):
        s.win(Rt, t, 2.6, 4.6, 6.9)  # banks of three 9/9 sash as wide units
    s.win(Rt, 0.5, 2.2, 0.4, 3.4, 'door')
    # Main-block north/south three bays with central entrances
    for seg in (((2.5, 10.6), (12.5, 10.6)), ((12.5, -10.6), (2.5, -10.6))):
        for t in (0.2, 0.8):
            s.win(seg, t, 1.2, 1.2, 3.6); s.win(seg, t, 1.2, 4.6, 6.8)
        s.win(seg, 0.5, 1.4, 0.35, 3.4, 'door'); s.win(seg, 0.5, 1.2, 4.6, 6.8)
    # Firehouse north: garage bay clear of the window rhythm, five fanlight
    # (arched) second-story windows above
    FN = ((-12.5, 10.6), (-3.5, 10.6))
    s.win(FN, 0.5, 4.2, 0.2, 3.8, 'door')
    for t in (0.14, 0.32, 0.5, 0.68, 0.86):
        s.win(FN, t, 1.0, 4.8, 6.6, 'arch')
    for t in (0.25, 0.5, 0.75):                             # firehouse west
        s.win(((-12.5, 10.6), (-12.5, -9.5)), t, 1.1, 1.4, 3.4)
        s.win(((-12.5, 10.6), (-12.5, -9.5)), t, 1.1, 4.6, 6.8)
    for t in (0.3, 0.7):                                    # connector N/S
        s.win(((-3.5, 7.5), (2.5, 7.5)), t, 1.1, 1.4, 3.4)
        s.win(((-3.5, 7.5), (2.5, 7.5)), t, 1.1, 4.6, 6.6)
        s.win(((2.5, -7.5), (-3.5, -7.5)), t, 1.1, 4.6, 6.6)
    for t in (0.3, 0.7):                                    # south addition
        s.win(((2.5, -10.6), (-3.5, -10.6)), t, 1.1, 1.2, 3.0)
    # In-antis porch: engaged Ionic columns + entablature (lettering and the
    # broken-arch pediment/cartouche not modelled)
    for v in (-4.2, 4.2):
        s.column(12.9, v, 0.4, 7.0, 0.42, mat='trim')
    s.box(12.5, 13.3, -6.4, 6.4, 7.0, 7.6, mat='trim')
    # Limestone belt courses and quoins on the main block only
    s.band(2.5, 12.5, -10.6, 10.6, 3.9, 4.15, mat='trim', off=0.09)
    s.band(2.5, 12.5, -10.6, 10.6, 0.9, 1.15, mat='trim', off=0.09)
    for u, v in ((12.5, 10.6), (12.5, -10.6), (2.5, 10.6), (2.5, -10.6)):
        s.box(u - 0.32, u + 0.32, v - 0.32, v + 0.32, 0, 7.6, mat='trim')
    s.chimney(-4.3, -8.7, 7.2, 9.2, 0.9, mat='accent')  # SE corner of firehouse
    s.steps(Rt, 0.5, w=4.0, top=0.5, n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.8m inferred from documented storey count and form; Overture height 4.931363582611084 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
