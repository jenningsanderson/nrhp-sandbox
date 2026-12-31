#!/usr/bin/env python3
"""Meeteer House (801 Kirkwood Hwy., Mill Creek Hundred, Newark).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: 1822-28 Federal frame dwelling, 2.5 story over raised basement, double pile, five-bay symmetrical south facade 39'6", weatherboard, beaded corner boards, rubble foundation, 6/6 sash (basement fixed), paneled door with transom/sidelights and temple-form surround, stone stoop, three 20th-c. gable dormers front, asphalt gable roof kicking at eaves, interior end chimneys both ends, box cornice, small 1-story rear addition, 19th-c. frame carriage house separate. Endwalls two windows/floor + attic windows. Rear asymmetrical, kitchen door east, four second-story windows, no dormers. Photos pp.1 facade,3 rear,13 carriage house viewed.
MATCH: Top candidate kept (score 40.5>=34): exact name, 24.5 m, 152.6 m2. Footprint rectangle u-5.35..8.03/v-6.78..4.52 (ANG 17.4 deg); rear 1-story addition restored as shallow projection north of rectangle per Sec.7/Photo p.3, carriage house (separate candidate) not modelled.
Frame u at 17.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge. Stage-5 fix (NF36, judge NJ33): invented front temple canopy/columns removed, flat temple-form surround (coupled pilasters, entablature, pediment, sidelights/transom) + rubble stoop at front, documented post porch added at rear kitchen door, shutters completed (facade 2nd story + endwalls), endwall basement sash added, roof/chimney colour warmed toward brick-brown."""
import math, sys
from pathlib import Path
REF="93000888"; NAME="Meeteer House"; GERS="798c58c3-d153-4617-8af8-33c9612d9ef7"
ANG=17.4; EAVE=7.0; TOTAL=10.4
WALL=[0.90, 0.88, 0.82, 1]; ROOF=[0.40, 0.31, 0.26, 1]; ACCENT=[0.10, 0.14, 0.11, 1]; TEXTURE="clapboard"  # ROOF warm brown-grey: asphalt + brick chimneys share tone, no separate brick material in palette
ANCHOR=(-75.71849488000001, 39.69570278)
FOOTPRINTS=[
 {'gersId': '798c58c3-d153-4617-8af8-33c9612d9ef7', 'version': 2, 'outline': [[-75.7185704, 39.6957273], [-75.7185307, 39.69563], [-75.7183816, 39.695666], [-75.7184213, 39.6957633], [-75.7185704, 39.6957273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000eaf7b30efded52c09a3798970dd94340026b3068fced52c0e90e62670ad943401583d1f6f9ed52c036785f950bd94340fd0f559dfaed52c0e7a095c50ed94340eaf7b30efded52c09a3798970dd94340",-75.71849488000001,39.69570278)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.55,8.23,-6.98,4.72,0,0.85,mat='trim')  # rubble foundation, raised basement
    s.walls(-5.35,8.03,-6.78,4.52,0.5,7.0)
    s.roof_gable(-5.35,8.03,-6.78,4.52,7.0,9.6,axis="u",over=0.4)
    s.walls(-5.0,-1.6,4.52,6.3,0,3.0)  # 1-story rear addition (outside footprint rectangle)
    s.roof_gable(-5.0,-1.6,4.52,6.3,3.0,4.25,axis="v",over=0.25)
def openings(s):
    F=((-5.35,-6.78),(8.03,-6.78)); R=((8.03,4.52),(-5.35,4.52))
    W=((-5.35,4.52),(-5.35,-6.78)); E=((8.03,-6.78),(8.03,4.52))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.05,1.6,3.85)  # facade first story
    s.win(F,0.5,1.15,0.95,3.35,"door")
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.0,4.65,6.55)  # facade second story
    for t in (0.31,0.69): s.win(F,t,0.8,0.18,0.72)  # basement fixed sash
    s.win(R,0.13,1.05,0.95,3.3,"door")  # rear kitchen door, east end
    for t in (0.36,0.86): s.win(R,t,1.0,1.6,3.85)
    for t in (0.15,0.38,0.62,0.85): s.win(R,t,1.0,4.65,6.55)
    for seg in (W,E):
        for t in (0.32,0.68):
            s.win(seg,t,0.95,1.6,3.85); s.win(seg,t,0.95,4.65,6.55); s.win(seg,t,0.75,7.55,8.75)
    s.win(W,0.22,0.75,0.25,0.75)  # west basement fixed sash, toward rear (Sec.7)
    for t in (0.32,0.68): s.win(E,t,0.75,0.25,0.75)  # east basement sash x2
    for u in (-3.0,1.34,5.7): s.dormer(u,-6.35,'S',7.05,w=1.1,h=1.5,depth=1.7)  # three front dormers
    s.win(((-5.0,6.3),(-1.6,6.3)),0.5,0.9,1.2,2.7)  # rear addition window
def refine(s):
    s.band(-5.35,8.03,-6.78,4.52,6.72,7.02,mat='trim',off=0.12)  # box cornice
    for u in (-4.55,7.25): s.chimney(u,-1.13,8.2,10.4,w=0.95,mat='roof')  # interior end chimneys
    for cu in (-3.74,-1.2,3.88,6.42):  # facade 1st-story paneled shutters
        for du in (-0.85,0.85): s.box(cu+du-0.24,cu+du+0.24,-6.92,-6.78,1.6,3.85,mat='accent')
    for cu in (-3.74,-1.2,1.34,3.88,6.42):  # facade 2nd-story louvered shutters
        for du in (-0.8,0.8): s.box(cu+du-0.22,cu+du+0.22,-6.92,-6.78,4.65,6.55,mat='accent')
    for cv in (0.90,-3.16):  # endwall shutters, both floors (Sec.7/Photo p.1)
        for dv in (-0.72,0.72):
            s.box(-5.49,-5.35,cv+dv-0.21,cv+dv+0.21,1.6,3.85,mat='accent')
            s.box(-5.49,-5.35,cv+dv-0.21,cv+dv+0.21,4.65,6.55,mat='accent')
            s.box(8.03,8.17,cv+dv-0.21,cv+dv+0.21,1.6,3.85,mat='accent')
            s.box(8.03,8.17,cv+dv-0.21,cv+dv+0.21,4.65,6.55,mat='accent')
    # Front door: FLAT temple-form surround only (Sec.7/Photo p.1) -- coupled
    # pilasters + entablature + pediment against facade, sidelights/transom.
    # No canopy, no free-standing columns (stage-3 invention removed).
    for du in (-1.05,-0.85,0.85,1.05):
        s.box(1.34+du-0.08,1.34+du+0.08,-6.94,-6.78,0.95,3.75,mat='trim')
    for du in (-0.68,0.68):  # four-pane sidelights
        s.box(1.34+du-0.14,1.34+du+0.14,-6.88,-6.78,1.35,3.05,mat='accent')
    s.box(0.85,1.83,-6.88,-6.78,3.42,3.68,mat='accent')  # three-pane transom
    s.box(0.05,2.63,-7.0,-6.76,3.75,3.95,mat='trim')  # entablature
    s.B.g.triangle('trim',P(s.T(0.05,-6.92),3.95),P(s.T(2.63,-6.92),3.95),P(s.T(1.34,-6.92),4.35))  # pediment, flat
    s.box(0.2,2.48,-7.2,-6.78,0,0.85,mat='trim')  # rubble stoop landing
    s.steps(((-5.35,-6.78),(8.03,-6.78)),0.5,w=2.2,top=0.85,n=3)
    # Documented 20th-c. rear porch at kitchen door (Sec.7/Photo p.3):
    # gable open-pediment roof on two posts + small stoop, north of rear wall.
    s.roof_gable(5.35,7.25,4.52,6.05,3.55,4.15,axis="v",over=0.12)
    s.column(5.55,5.85,0.35,3.55,0.09); s.column(7.05,5.85,0.35,3.55,0.09)
    s.box(5.5,7.1,4.52,6.0,0,0.35,mat='trim')  # porch stoop/deck
    s.steps(((8.03,4.52),(-5.35,4.52)),0.13,w=1.6,top=0.9,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m (2.5 stories over raised basement), ridge 9.6 m, end chimneys 10.4 m from Sec.7 + Photos pp.1,3; Overture height 11.19 m exceeds ridge (likely trees), not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
