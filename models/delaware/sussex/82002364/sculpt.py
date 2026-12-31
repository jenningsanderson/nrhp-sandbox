#!/usr/bin/env python3
"""Carlisle House (205 S. Front St., Milford).
Evidence: NPS Text Section 7 + Photos viewed. 2-story 5-bay center-hall frame/aluminum-siding c.1794, gable roof, 3 dormers, 6/6 upper + 6/1 lower sash, center door sidelights/transom, pent roof + pedimented hood on paired Doric columns, corner pilasters, whitewashed interior gable-end chimneys, glass conservatory + modern garage side wings, 2-story rear wing with flat additions. Photo p.1 viewed (front + east garage left, conservatory right).
MATCH: top candidate chosen (score>=34); west neighbour 4ed4b2ea (16.8m, 280m2) and east garage-class 7a1321e6 rejected by distance/size. Front faces south to S.E. Front St (house on north side), rear wing north to river; footprint trapezoid merges main+side wings+rear wing, splits inferred. Anchor unverified.
Frame u at -5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002364"; NAME="Carlisle House"; GERS="a498431d-3151-4ec0-9dad-8a728f1b445f"
ANG=-5; EAVE=6.2; TOTAL=10.3
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.13, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-75.425352125, 38.912444975)
FOOTPRINTS=[
 {'gersId': 'a498431d-3151-4ec0-9dad-8a728f1b445f', 'version': 1, 'outline': [[-75.4252643, 38.9125084], [-75.4254319, 38.9125178], [-75.425448, 38.9123947], [-75.4252643, 38.912359], [-75.4252643, 38.9125084]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000012ac18737db52c0a3a94313cd744340364bb8463adb52c04a021e62cd74434083893f8a3adb52c099c57a59c9744340012ac18737db52c00b9b012ec8744340012ac18737db52c0a3a94313cd744340",-75.425352125,38.912444975)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.2,8.4,-8.4,-0.4,0,0.35,mat='trim'); s.box(-4.1,3.6,-0.5,7.7,0,0.35,mat='trim')
    s.walls(-5.5,5.5,-8.2,-0.5,0,6.2)  # 2-story 5-bay main, front (south) v=-8.2
    s.roof_gable(-5.5,5.5,-8.2,-0.5,6.2,9.4,axis="u",over=0.4)
    s.walls(5.5,8.3,-8.2,-3.0,0,3.2)  # modern garage side wing (photo left/east)
    s.roof_shed_v(5.5,8.3,-8.2,-3.0,3.5,3.1,over=0.25)
    s.box(-8.1,-5.5,-7.6,-3.0,0,3.0,mat='accent')  # glassed conservatory (west)
    s.box(-8.25,-5.4,-7.75,-2.85,3.0,3.25,mat='roof')
    s.walls(-3.6,3.0,-0.5,6.8,0,5.4)  # 2-story rear wing (north), subordinate to main block
    s.roof_gable(-3.6,3.0,-0.5,6.8,5.4,7.4,axis="v",over=0.35)
    s.walls(-3.0,2.5,6.8,7.6,0,3.2)  # flat-roof rear addition
    s.box(-3.1,2.6,6.7,7.7,3.2,3.45,mat='roof')
def openings(s):
    for t in (0.1,0.3,0.7,0.9):
        s.win(((-5.5,-8.2),(5.5,-8.2)),t,1.0,0.9,2.7)  # 6/1 lower
    s.win(((-5.5,-8.2),(5.5,-8.2)),0.5,1.5,0.35,2.8,"door")  # sidelights/transom door
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((-5.5,-8.2),(5.5,-8.2)),t,1.0,3.7,5.5)  # 6/6 upper
    for v in (-6.5,-4.3,-2.0):
        s.win(((5.5,-0.5),(5.5,-8.2)),( -0.5-v)/7.7,0.9,3.7,5.5)
        s.win(((-5.5,-8.2),(-5.5,-0.5)),(v+8.2)/7.7,0.9,3.7,5.5)
    s.win(((5.5,-8.2),(8.3,-8.2)),0.5,2.2,0.35,2.6,"door")  # garage door
    for u in (-2.2,0.2,1.9):  # regular rear-wing bays, both floors (not a blank gable)
        s.win(((-3.6,6.8),(3.0,6.8)),(u+3.6)/6.6,0.9,0.9,2.6)
        s.win(((-3.6,6.8),(3.0,6.8)),(u+3.6)/6.6,0.9,3.4,5.0)
    s.win(((-3.6,6.8),(3.0,6.8)),0.5,0.7,5.65,6.6)  # rear gable attic window
    for v in (1.6,4.6):  # rear-wing side bays, both floors
        for h0,h1 in ((0.9,2.6),(3.4,5.0)):
            s.win(((3.0,-0.5),(3.0,6.8)),(v+0.5)/7.3,0.9,h0,h1)
            s.win(((-3.6,6.8),(-3.6,-0.5)),(6.8-v)/7.3,0.9,h0,h1)
    for v in (-5.6,-3.1):  # gable-end attic windows (photo left end)
        s.win(((5.5,-8.2),(5.5,-0.5)),(v+8.2)/7.7,0.6,6.7,7.9)
        s.win(((-5.5,-0.5),(-5.5,-8.2)),(-0.5-v)/7.7,0.6,6.7,7.9)
def refine(s):
    for u in (-3.3,0.0,3.3): s.dormer(u,-7.75,'S',6.15,w=1.0,h=1.25,depth=1.4)  # 3 front dormers, photo
    s.roof_shed_v(-5.6,5.6,-9.3,-8.1,2.85,3.25,over=0.08)  # thin pent roof across front, clear of hood
    s.box(-1.02,1.02,-9.58,-9.34,3.28,3.5,mat='trim')  # hood frieze, separates pediment from pent roof
    s.roof_gable(-0.95,0.95,-9.55,-8.15,3.5,4.2,axis="v",over=0.12)  # pedimented entrance hood over door only
    for u in (-0.82,-0.6,0.6,0.82): s.column(u,-9.42,0.35,3.28,0.085)  # paired Doric columns
    s.steps(((-5.5,-8.2),(5.5,-8.2)),0.5,w=2.0,top=0.35,n=2)
    s.chimney(-5.3,-4.35,6.2,10.3,w=0.72,mat='trim'); s.chimney(5.3,-4.35,6.2,10.3,w=0.72,mat='trim')  # whitewashed interior gable-end stacks
    s.band(-5.5,5.5,-8.2,-0.5,5.95,6.2,mat='trim',off=0.1)  # box cornice
    for u in (-5.5,5.5): s.box(u-0.16,u+0.16,-8.36,-8.04,0.35,6.2,mat='trim')  # corner pilasters
    for u in (-4.4,-2.2,2.2,4.4):
        for h0,h1 in ((0.9,2.7),(3.7,5.5)):
            s.box(u-0.78,u-0.55,-8.34,-8.24,h0,h1,mat='accent'); s.box(u+0.55,u+0.78,-8.34,-8.24,h0,h1,mat='accent')  # shutters, photo

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 9.4, chimney tops 10.3 from photo proportions (2-story + dormered gable); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
