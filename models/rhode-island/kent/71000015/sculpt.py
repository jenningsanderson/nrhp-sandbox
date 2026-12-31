#!/usr/bin/env python3
"""Christopher Rhodes House (71000015), Warwick, Kent County, RI.
Evidence: c.1800 timber-frame clapboard, stone basement, 2.5 storeys gable roof; front long east side five bays, ends four bays; short 1-storey hip-roofed rear ell NW with centre chimney (Section 7).
Evidence: Two brick chimneys through ridge; eaves cornice brought forward over second-floor windows east/west; two wide bow windows front first floor (later).
Evidence: Entrance: semicircular fanlight, moulded architrave, three-part keystone piercing triangular pediment with modillions/dentils over Ionic pilasters, floral bosses in frieze (photo detail).
Match: Chosen 4decaf79 score 35.3 dist 4.7m area 108.8m2 (10.5x10.45m rotated square, front SE/E), margin 4.9 over 1cba958e south neighbour (91m2). Flagged: footprint smaller than 5x4-bay description implies, rear ell not in footprint. Identity: score/margin, provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 63 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials,
stage-5 judge fixes (candidate; stage-4 was the judge gate)."""
import sys
from pathlib import Path
REF="71000015"; NAME="Christopher Rhodes House"; GERS="4decaf79-94e5-425e-93dd-d1723cd0f261"
ANG=63; EAVE=6.1; TOTAL=9.7
WALL=[0.93, 0.91, 0.86]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.42, 0.31, 0.25]; TEXTURE="clapboard"
ANCHOR=(-71.390839175, 41.763702725)
FOOTPRINTS=[
 {'gersId': '4decaf79-94e5-425e-93dd-d1723cd0f261', 'version': 1, 'outline': [[-71.3907544, 41.7637241], [-71.3908671, 41.7637662], [-71.3909239, 41.7636813], [-71.3908113, 41.7636393], [-71.3907544, 41.7637241]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002931be1e02d951c0615518b6c1e1444045e570f703d951c025654117c3e14440636eade504d951c08c08104fc0e14440101a660d03d951c05db8bdeebee144402931be1e02d951c0615518b6c1e14440",-71.390839175,41.763702725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u NNE along front, v NW inward; front face v=-5.22)
    # square footprint (10.5x10.45 m) is what the match gives; documented rear
    # ell is absent from it, so stage-5 removes the out-of-footprint ell rather
    # than inventing its place. Sharper gable + ridge cap against cube read.
    s.walls(-5.25,5.25,-5.22,5.22,0,6.1); s.roof_gable(-5.25,5.25,-5.22,5.22,6.1,9.7,axis="u",over=0.16)
    s.box(-5.4,5.4,-0.14,0.14,9.62,9.82,mat="trim")
    # stage-2 identity/openings: 5-bay front, bow windows flanking door
    for u in (-4.1,-2.05,2.05,4.1):
        s.win(((-5.25,-5.22),(5.25,-5.22)),(u+5.25)/10.5,1.0,4.05,5.95)
    s.win(((-5.25,-5.22),(5.25,-5.22)),0.5,1.0,4.05,5.95)
    for u in (-3.1,3.1):  # true curved bows: half-cylinder embedded in front wall
        s.cyl(u,-5.22,0.98,0.85,3.7,seg=16); s.cyl(u,-5.22,1.08,3.7,3.95,mat="roof",seg=16)
        s.cyl(u,-5.22,1.04,0.6,0.85,mat="accent",seg=16)
        s.win(((u-0.55,-6.18),(u+0.55,-6.18)),0.5,0.95,1.15,3.5)
        s.win(((u-1.02,-5.55),(u-0.5,-6.12)),0.5,0.62,1.15,3.5)
        s.win(((u+0.5,-6.12),(u+1.02,-5.55)),0.5,0.62,1.15,3.5)
    s.win(((-5.25,-5.22),(5.25,-5.22)),0.5,1.3,0.15,3.35,"door")
    s.win(((-5.25,-5.22),(5.25,-5.22)),0.5,1.5,3.35,4.15,"arch")
    s.box(-1.15,1.15,-5.62,-5.2,4.15,4.5,mat="trim")  # frieze
    for du in (-0.75,-0.38,0.38,0.75): s.cyl(du,-5.64,0.11,4.24,4.42,mat="accent",seg=10)  # floral bosses
    for i in range(11): s.box(-1.05+i*0.21-0.06,-1.05+i*0.21+0.06,-5.66,-5.4,4.5,4.64,mat="trim")  # dentils/modillions
    s.roof_gable(-1.25,1.25,-5.72,-5.15,4.64,5.3,axis="v",over=0.06)
    s.box(-0.14,0.14,-5.78,-5.55,4.64,5.32,mat="accent")  # three-part keystone piercing pediment
    for du in (-1.0,1.0):  # Ionic pilasters: shaft, capital, volutes
        s.box(du-0.15,du+0.15,-5.55,-5.22,0.15,3.95,mat="trim")
        s.box(du-0.24,du+0.24,-5.6,-5.2,3.95,4.15,mat="trim")
        s.cyl(du-0.17,-5.58,0.09,3.98,4.14,mat="accent",seg=10); s.cyl(du+0.17,-5.58,0.09,3.98,4.14,mat="accent",seg=10)
    s.steps(((-5.25,-5.22),(5.25,-5.22)),0.5,w=2.0,top=0.45,n=3)
    for v in (-3.7,-1.25,1.25,3.7):
        s.win(((5.25,-5.22),(5.25,5.22)),(v+5.22)/10.44,0.92,1.25,3.45); s.win(((5.25,-5.22),(5.25,5.22)),(v+5.22)/10.44,0.92,4.05,5.95)
        s.win(((-5.25,-5.22),(-5.25,5.22)),(v+5.22)/10.44,0.92,1.25,3.45); s.win(((-5.25,-5.22),(-5.25,5.22)),(v+5.22)/10.44,0.92,4.05,5.95)
    for u in (-3.4,0,3.4):
        s.win(((-5.25,5.22),(5.25,5.22)),(u+5.25)/10.5,0.95,1.25,3.45); s.win(((-5.25,5.22),(5.25,5.22)),(u+5.25)/10.5,0.95,4.05,5.95)
    s.chimney(-2.7,0,8.4,10.1,w=0.95,mat="accent"); s.chimney(2.7,0,8.4,10.1,w=0.95,mat="accent")
    s.band(-5.25,5.25,-5.22,5.22,0,0.95,mat="accent",off=0.09)  # stone basement
    for u in (-5.25,5.25):
        for v in (-5.22,5.22): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.95,5.85,mat="trim")
    s.band(-5.25,5.25,-5.22,5.22,5.85,6.1,mat="trim",off=0.1)
    for u in (-4.1,-2.05,0,2.05,4.1): s.box(u-0.65,u+0.65,-5.38,-5.2,5.95,6.12,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.1m/ridge 9.2m from 2.5 storeys in nomination; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
