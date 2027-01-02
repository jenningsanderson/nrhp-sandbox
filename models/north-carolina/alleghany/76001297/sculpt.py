#!/usr/bin/env python3
"""Weaver, William, House (76001297), SW of Piney Creek on SR 1302, Piney Creek.
Evidence: ca.1848 main block + ca.1890/1895 ell: two-story frame, weatherboards (flush horizontal sheathing front), full stone foundation, sheet-metal gable roof, three-bay front (south) with center three-panel doors both stories, two bays/story east and west elevations, 6/6 sash throughout; original rear ell one bay wide x three deep along west elevation, later extended/raised to two stories with gable roof and rebuilt center chimney; common-bond brick exterior end chimney with corbelled weatherings at east gable end; two-story shed-roof front porch ca.1895, porches also east/west (shed porch in L, west river porch). NPS PDFs not digitized; nomination PDF via AHGS Section 7 read.
MATCH: score 37.2, dist 2.8 m, area 117.0 m2 rectangle 7.0x16.9 m; margin 23.4 over 43.5 m2 outbuilding at 26 m. ML rectangle is narrow for main+ell — modelled as main block (south) + ell (north) within footprint, width flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 19.4deg, W=7.0m D=16.9m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="76001297"; NAME='Weaver, William, House'; GERS="f37380b5-7550-4856-9973-2763ce5336f2"
ANG=19.4; EAVE=6.1; TOTAL=8.4; W=7.0; D=16.9
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.52, 0.3, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-81.32472765,36.50377425)
FOOTPRINTS=[
 {'gersId': 'f37380b5-7550-4856-9973-2763ce5336f2', 'version': 4, 'outline': [[-81.3247228, 36.5038565], [-81.3247956, 36.5038358], [-81.3247325, 36.503692], [-81.3246597, 36.5037127], [-81.3247228, 36.5038565]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ff902342c85454c042b0aa5e7e4042409ff87b73c95454c0e9c605b17d404240b1dcd26ac85454c0e0a0bdfa7840424011757a39c75454c0398a62a879404240ff902342c85454c042b0aa5e7e404240",-81.32472765,36.50377425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s = UVSculptor(PTS, T, _th)
    # Massing (u E-W width, v S-N depth; front south at -v): main block south
    # with ridge running E-W (axis u) so its gable ends face east/west -- the
    # documented east gable-end chimney sits under the east apex. Ell north
    # along the west side, raised to two stories, ridge N-S (axis v).
    s.walls(-3.5, 3.5, -8.45, -1.0, 0, 6.1)
    s.roof_gable(-3.5, 3.5, -8.45, -1.0, 6.1, 8.4, axis='u', over=0.35)
    s.walls(-3.5, 1.2, -1.0, 8.45, 0, 5.7)
    s.roof_gable(-3.5, 1.2, -1.0, 8.45, 5.7, 7.8, axis='v', over=0.35)
    # Openings: three-bay south front, centre doors both stories, 6/6 sash
    Bk = ((3.5, -8.45), (-3.5, -8.45))
    for t in (0.18, 0.82):
        s.win(Bk, t, 0.95, 1.1, 3.3); s.win(Bk, t, 0.95, 4.0, 5.9)
    s.win(Bk, 0.5, 1.1, 0.25, 2.7, 'door'); s.win(Bk, 0.5, 1.1, 3.55, 5.85, 'door')
    for seg in (((3.5, -8.45), (3.5, -1.0)), ((-3.5, -1.0), (-3.5, -8.45))):
        for t in (0.28, 0.72):
            s.win(seg, t, 0.9, 1.1, 3.3); s.win(seg, t, 0.9, 4.0, 5.9)
    # Raised two-story ell: openings on both stories, both sides and north end
    for t in (0.25, 0.55, 0.85):
        s.win(((-3.5, -1.0), (-3.5, 8.45)), t, 0.85, 1.1, 3.2)
        s.win(((-3.5, -1.0), (-3.5, 8.45)), t, 0.85, 3.9, 5.5)
        s.win(((1.2, 8.45), (1.2, -1.0)), t, 0.85, 1.1, 3.2)
        s.win(((1.2, 8.45), (1.2, -1.0)), t, 0.85, 3.9, 5.5)
    s.win(((-3.5, 8.45), (1.2, 8.45)), 0.5, 0.9, 1.1, 3.2)
    s.win(((-3.5, 8.45), (1.2, 8.45)), 0.5, 0.9, 3.9, 5.5)
    # Two-story shed-roof front porch, five bays (six posts per level);
    # east/west porches omitted -- the 7.0 m ML footprint leaves no room.
    s.box(-3.5, 3.5, -10.2, -8.45, 3.35, 3.55, mat='trim')
    s.roof_shed_v(-3.5, 3.5, -10.4, -8.45, 3.55, 6.35, over=0.15)
    s.box(-3.5, 3.5, -10.2, -8.45, 0.2, 0.42, mat='trim')
    for u in (-3.3, -1.98, -0.66, 0.66, 1.98, 3.3):
        s.column(u, -10.0, 0.42, 3.35, 0.11, mat='trim')
        s.column(u, -10.0, 3.55, 5.9, 0.11, mat='trim')
    s.rail(((-3.5, -10.1), (3.5, -10.1)), 3.55, 4.4, n=13)
    s.chimney(3.85, -4.7, 0, 9.0, 1.0, mat='accent')   # east gable-end brick chimney
    s.chimney(-1.15, 4.6, 5.7, 8.6, 0.85, mat='accent')  # rebuilt ell centre chimney
    # Full stone foundation band (grey, not the brick accent colour)
    s.band(-3.5, 3.5, -8.45, -1.0, 0, 0.55, mat='roof', off=0.07)
    s.steps(Bk, 0.5, w=2.0, top=0.4, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.4m inferred from documented storey count and form; Overture height 4.4774065017700195 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
