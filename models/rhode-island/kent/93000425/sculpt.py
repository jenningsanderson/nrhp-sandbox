#!/usr/bin/env python3
"""West Winds (93000425), West Warwick, Kent County, RI.
Evidence: West Winds/Burlingame: main five-by-two-bay 2.5-story center-chimney approx35x26ft end-gable, two-story pedimented portico entire facade dentil/lunette/Tuscan columns, projecting entry balustrade/sidelights, east 3x2-bay 1.5-story wing 21x16ft end-gable/end chimney, west 2-story addition approx10x20ft semicircular bay flat roof first story, rear projecting 2nd-story ell on columns, wood clapboards, granite/brick foundations, 6/6 sash shutters, French doors first facade, rear dormers. Photo ph-01 front: portico 4 columns, wings both sides.
Match: Chosen e3a07ed7 score27.2 dist12.8m area157.7 rectangle 19.4x9.6m converges documented total width 35+21+10ft=20.1m depth 26ft+portico. Nearest <=25m assumptive flagged. Rejected 0f5334e0 (263.6m2 N merged), ef6892c6 (162m2 W neighbour similar rectangle), d157838e (197.7m2 N). Identity: assumptive dimension-convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="93000425"; NAME="West Winds"; GERS="e3a07ed7-b154-4c52-b887-a2453f570549"
ANG=-2; EAVE=6.4; TOTAL=9.0
WALL=[0.94, 0.93, 0.9]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.47, 0.34, 0.28]; TEXTURE="clapboard"
ANCHOR=(-71.51473295, 41.73140230)
FOOTPRINTS=[
 {'gersId': 'e3a07ed7-b154-4c52-b887-a2453f570549', 'version': 4, 'outline': [[-71.5148483, 41.7314379], [-71.5148454, 41.7313619], [-71.5146176, 41.7313667], [-71.5146205, 41.7314427], [-71.5148483, 41.7314379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000adb94846f3e051c008c7d1c19fdd4440bfdf1e3af3e051c02d0549449ddd44408b7ca87eefe051c015f18c6c9ddd44407a56d28aefe051c0f0b215ea9fdd4440adb94846f3e051c008c7d1c19fdd4440",-71.51473295,41.73140230)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main centre, east wing, west addition, portico
    s.walls(-6.7,4.0,-3.1,4.8,0,6.4); s.roof_gable(-6.7,4.0,-3.1,4.8,6.4,9.0,axis="u")
    s.walls(4.0,9.7,-2.2,4.8,0,4.2); s.roof_gable(4.0,9.7,-2.2,4.8,4.2,6.6,axis="u")  # stage-5 front forward
    s.walls(-9.7,-6.7,-1.3,4.8,0,6.0); s.box(-9.85,-6.55,-1.45,4.95,6.0,6.25,mat="roof")  # flat roof/balcony
    s.cyl(-8.2,-1.3,1.45,0,3.1,mat="wall",seg=14); s.cyl(-8.2,-1.3,1.6,3.1,3.35,mat="roof",seg=14)
    s.box(-6.9,4.2,-5.0,-3.0,0,0.45,mat="accent")
    # STAGE2
    for u in (-5.6,-3.2,0.6,2.9):
        s.win(((-6.7,-3.1),(4.0,-3.1)),(u+6.7)/10.7,1.5,0.7,3.3,mat="roof"); s.win(((-6.7,-3.1),(4.0,-3.1)),(u+6.7)/10.7,1.0,4.1,6.15,mat="roof")
    s.win(((-6.7,-3.1),(4.0,-3.1)),0.5,1.0,4.1,6.15,mat="roof"); s.win(((-6.7,-3.1),(4.0,-3.1)),0.5,1.3,0.45,3.0,"door",mat="roof")
    for u in (-6.2,-3.4,-0.6,2.2): s.column(u,-4.75,0.45,6.55,r=0.21)
    s.box(-7.1,4.4,-5.15,-2.9,6.55,7.05,mat="trim"); s.roof_gable(-7.1,4.4,-5.15,-2.9,7.05,9.15,axis="v",over=0.18)
    s.win(((-7.1,-5.15),(4.4,-5.15)),0.5,0.9,7.45,8.25,"arch",mat="roof")
    for u in (5.2,6.9,8.6):
        s.win(((4.0,-2.2),(9.7,-2.2)),(u-4.0)/5.7,0.95,0.9,2.9,mat="roof"); s.win(((4.0,-2.2),(9.7,-2.2)),(u-4.0)/5.7,0.8,3.3,4.05,mat="roof")
    for u in (-9.0,-7.4): s.win(((-9.7,-1.3),(-6.7,-1.3)),(u+9.7)/3.0,0.9,3.8,5.7,mat="roof")
    for u in (-4.5,0.5): s.dormer(u,4.55,"N",6.7,w=1.0,h=1.35,depth=1.3)
    s.chimney(-1.35,0.85,8.2,9.9,w=1.05,mat="accent"); s.chimney(9.25,2.35,5.8,7.6,w=0.85,mat="accent")
    s.rail(((-6.6,-4.9),(-2.2,-4.9)),0.45,1.25,n=9); s.rail(((0.2,-4.9),(4.0,-4.9)),0.45,1.25,n=9)
    # STAGE3
    s.band(-6.7,4.0,-3.1,4.8,6.12,6.42,mat="trim",off=0.09); s.band(-6.7,4.0,-3.1,4.8,0,0.5,mat="accent",off=0.07)
    for u in (-5.6,-3.2,-1.35,0.6,2.9):
        for du in (-0.85,0.85): s.box(u+du-0.2,u+du+0.2,-3.32,-3.08,4.1,6.15,mat="roof")
    s.rail(((-2.3,-3.55),(0.1,-3.55)),3.65,4.35,n=7)
    # stage-5 glazed semicircular bay, west windows, entryway, dentils, rear
    s.win(((-9.4,-2.72),(-7.0,-2.72)),0.5,1.15,0.8,2.7,mat="roof")
    s.win(((-9.65,-1.3),(-9.0,-2.5)),0.5,0.8,0.8,2.7,mat="roof"); s.win(((-6.75,-1.3),(-7.4,-2.5)),0.5,0.8,0.8,2.7,mat="roof")
    s.rail(((-9.6,-2.65),(-6.8,-2.65)),3.35,4.1,n=8)  # bay balcony balustrade
    s.rail(((-9.7,-1.3),(-9.7,4.8)),6.25,6.95,n=9); s.rail(((-9.7,-1.3),(-6.7,-1.3)),6.25,6.95,n=6)
    for v in (1.2,3.2):
        s.win(((-9.7,4.8),(-9.7,-1.3)),(v+1.3)/6.1,0.95,0.9,2.9,mat="roof")
        s.win(((-9.7,4.8),(-9.7,-1.3)),(v+1.3)/6.1,0.95,3.8,5.7,mat="roof")
    # projecting entryway: slab/balcony, pilasters, sidelights, side balustrades
    s.box(-2.7,0.0,-4.0,-3.0,3.35,3.6,mat="trim")
    for u in (-2.45,-0.25): s.box(u-0.14,u+0.14,-3.95,-3.65,0.45,3.35,mat="trim")
    for u in (-2.15,-0.55): s.win(((-6.7,-3.1),(4.0,-3.1)),(u+6.7)/10.7,0.35,0.7,2.9,mat="roof")
    s.rail(((-2.6,-3.95),(-2.6,-3.1)),0.45,1.25,n=4); s.rail(((-0.1,-3.95),(-0.1,-3.1)),0.45,1.25,n=4)
    s.brackets(((-7.1,-5.15),(4.4,-5.15)),6.55,n=18)  # portico dentil course
    for u in (-5.0,-1.35,2.5):
        s.win(((4.0,4.8),(-6.7,4.8)),(u+6.7)/10.7,0.95,0.9,2.9,mat="roof")
        s.win(((4.0,4.8),(-6.7,4.8)),(u+6.7)/10.7,0.95,4.1,6.15,mat="roof")
    s.band(4.0,9.7,-2.2,4.8,0,0.5,mat="accent",off=0.06); s.band(-9.7,-6.7,-1.3,4.8,0,0.5,mat="accent",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.0m main 2.5 stories; Overture h5.28 under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
