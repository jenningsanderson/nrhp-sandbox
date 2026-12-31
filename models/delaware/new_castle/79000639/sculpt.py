#!/usr/bin/env python3
"""79000639 Woodward Houses (New Castle County, Delaware).
Evidence: NPS Text Sec.7 + Photo 1 exterior (2-6 interior/door) viewed. Two attached houses, 701-703 West St, both 3-bay facades, side-hall plans, gable roofs with box cornice/bed molding, short entrance staircases with wrought-iron balustrades, classical frontispieces with transoms. 701 (larger, quarried granite, 9-over-9 first / 6-over-6 second+third, two gable dormers); 703 (3 ft shorter in length and width, stone faced pebble-dash stucco, brick rear ell, 6-over-6, one gable dormer, roofline meets front but not rear gable of 701). Both houses modelled (matched footprint contains both).
Footprint UV (ang -27): facade v-; 701 u-9.85..1.6, 703 u1.6..13.14 (split inferred, near-equal widths); main depth v-8.65..1.2, rear ells v1.2..5.39 (west) and v1.2..7.15 (east, deeper).
Anchor = footprint ring vertex-mean, never the NRHP point. Bespoke
sculpt.py, no procedural generator; explicit dimensions from evidence.
Stages: massing / openings / refine (stage-1/2/3 in rounds/)."""
import sys
from pathlib import Path
REF="79000639"; NAME="Woodward Houses"; GERS="a7deeaf8-33b9-42dc-b2e2-cd2a55808522"
ANG=-27; EAVE=9.2; TOTAL=12.4
WALL=[0.42, 0.4, 0.38, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.1, 0.11, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-75.55284148888889, 39.744202411111104)
FOOTPRINTS=[
 {'gersId': 'a7deeaf8-33b9-42dc-b2e2-cd2a55808522', 'version': 3, 'outline': [[-75.5529215, 39.7442379], [-75.5529699, 39.7441662], [-75.5527653, 39.7440846], [-75.5527522, 39.7440794], [-75.5526669, 39.7442059], [-75.5528154, 39.7442651], [-75.5528254, 39.7442504], [-75.5529149, 39.7442861], [-75.5529419, 39.7442461], [-75.5529215, 39.7442379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a00000056f0db1063e352c0cc78003043df4340080bdddb63e352c0f1e489d640df43404677b58160e352c0873a072a3edf4340b172c34a60e352c04b5068fe3ddf43403b45fde45ee352c0c0fe902342df434069eed75361e352c0ef062c1444df43407b59c97d61e352c07804dc9843df4340273e2df562e352c0062f55c444df4340a3456c6663e352c078d6c97443df434056f0db1063e352c0cc78003043df4340",-75.55284148888889,39.744202411111104)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.85,1.6,-8.65,1.2,0,9.2)  # 701 granite main
    s.roof_gable(-9.85,1.6,-8.65,1.2,9.2,12.0,axis="u",over=0.35)
    s.walls(1.6,13.14,-8.65,1.2,0,8.3,mat='trim')  # 703 pebble-dash stucco main, 3 ft shorter
    s.roof_gable(1.6,13.14,-8.65,1.2,8.3,11.1,axis="u",over=0.35,gable='trim')
    s.walls(-9.8,-1.18,1.2,5.39,0,6.2)  # 701 rear ell
    s.roof_gable(-9.8,-1.18,1.2,5.39,6.2,8.1,axis="u",over=0.3)
    s.walls(-1.18,13.14,1.2,7.15,0,6.2)  # east rear ell (703 brick ell, deeper per footprint)
    s.roof_gable(-1.18,13.14,1.2,7.15,6.2,8.4,axis="u",over=0.3)
def openings(s):
    # 701: door side bay + two window bays, three floors
    s.win(((-8.9,-8.65),(-7.7,-8.65)),0.5,1.1,0.85,3.3,"door")
    for u in (-4.6,-0.4):
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,1.35,3.35)  # 9/9
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,4.35,6.15)  # 6/6
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,7.05,8.65)
    s.win(((-8.85,-8.65),(-7.75,-8.65)),0.5,1.05,4.35,6.15)
    s.win(((-8.85,-8.65),(-7.75,-8.65)),0.5,1.05,7.05,8.65)
    # 703: door side bay + two window bays, 6/6 throughout, lower floors
    s.win(((2.6,-8.65),(3.8,-8.65)),0.5,1.1,0.85,3.2,"door")
    for u in (7.0,11.2):
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,1.3,3.1)
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,4.0,5.7)
        s.win(((u-0.55,-8.65),(u+0.55,-8.65)),0.5,1.05,6.35,7.85)
    s.win(((2.65,-8.65),(3.75,-8.65)),0.5,1.05,4.0,5.7)
    s.win(((2.65,-8.65),(3.75,-8.65)),0.5,1.05,6.35,7.85)
    for v in (-5.5,-1.5):  # exposed west end of 701 (Photo 1)
        s.win(((-9.85,v-0.55),(-9.85,v+0.55)),0.5,1.05,1.35,3.35)
        s.win(((-9.85,v-0.55),(-9.85,v+0.55)),0.5,1.05,4.35,6.15)
        s.win(((-9.85,v-0.55),(-9.85,v+0.55)),0.5,1.05,7.05,8.65)
    for u in (-7.5,-4.0,2.0,6.0,10.0):  # rear ell windows
        vv=5.39 if u<-1.18 else 7.15
        s.win(((u-0.5,vv),(u+0.5,vv)),0.5,0.95,1.2,2.9)
        s.win(((u-0.5,vv),(u+0.5,vv)),0.5,0.95,3.9,5.5)
def refine(s):
    s.band(-9.85,1.6,-8.65,1.2,8.92,9.2,mat='trim',off=0.12)  # box cornice + bed molding
    s.band(1.6,13.14,-8.65,1.2,8.04,8.3,mat='trim',off=0.12)
    for u in (-6.2,-1.8): s.dormer(u,-7.9,"S",9.3,w=1.15,h=1.45,depth=1.9)  # 701 two dormers
    s.dormer(7.0,-7.9,"S",8.45,w=1.15,h=1.4,depth=1.9)  # 703 one dormer
    for u in (-4.6,-0.4,7.0,11.2):  # dark shutters, facade (Photo 1)
        for du in (-0.85,0.85):
            s.box(u+du-0.24,u+du+0.24,-8.74,-8.64,1.35,3.3,mat='accent')
            s.box(u+du-0.24,u+du+0.24,-8.74,-8.64,4.1,6.0,mat='accent')
    for u in (-8.3,3.2):  # classical frontispieces + entrance stairs
        s.column(u-0.85,-9.05,0.85,3.55,0.13); s.column(u+0.85,-9.05,0.85,3.55,0.13)
        s.box(u-1.15,u+1.15,-9.25,-8.6,3.55,3.85,mat='trim')
        s.steps(((u-0.8,-9.25),(u+0.8,-9.25)),0.5,w=1.7,top=0.85,n=4)
    s.chimney(-9.3,-3.7,10.6,12.4,w=1.0)  # end chimneys
    s.chimney(12.6,-3.7,9.8,11.6,w=1.0,mat='trim')
    s.chimney(1.6,-3.7,10.8,12.4,w=0.95)  # party-wall chimney

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"701 eave 9.2/ridge 12.0 m, 703 about 3 ft shorter (eave 8.3/ridge 11.1 m) per Sec.7, chimneys 12.4 m; Overture height 5.04 m is far below eaves in Photo 1, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
