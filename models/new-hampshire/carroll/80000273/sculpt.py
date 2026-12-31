#!/usr/bin/env python3
"""Town Hall (80000273), Maple St., Center Sandwich.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 2-story white clapboard Colonial Revival, granite foundation, about 45x70ft, gable roof, square clock tower domed top midway long axis; short street facade 3 bays, pediment circular window, 4 pilasters/3 doors (center double with own pediment), 6/6 windows above; long sides 3 groups of paired 6/6 upstairs, 3 windows+doors downstairs, stair windows; small 1936 rear addition. Photos long side with clock tower and rear gable/fire escape.
MATCH: Chosen 9124bb17 v2 score26.0 dist30.6m area276.2 named 'Sandwich Town Hall', 12.8x21.5m = 42x70ft matching nomination dimensions. Rejected 14ecec9d/0a186d1c north neighbours, library/school named candidates south. Name+size convergence = confident despite 30.6m. Anchor = footprint ring vertex-mean, never NRHP point [-71.43784842199995, 43.80760426900008].
Frame: u at -24deg, U -10.639999999999999..10.639999999999999, V -6.369999999999999..6.359999999999999 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000273"; NAME='Town Hall'; GERS="9124bb17-320f-4a56-b9bc-f6dd624d51af"
ANG=-24; EAVE=7.0; TOTAL=10.5
U0=-10.639999999999999; U1=10.639999999999999; V0=-6.369999999999999; V1=6.359999999999999
WALL=[0.96, 0.95, 0.91, 1]; ROOF=[0.3, 0.29, 0.29, 1]; ACCENT=[0.4, 0.38, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-71.43764935, 43.807246825)
FOOTPRINTS=[
 {'gersId': '9124bb17-320f-4a56-b9bc-f6dd624d51af', 'version': 2, 'outline': [[-71.4375585, 43.8071551], [-71.4374944, 43.8072612], [-71.4377402, 43.8073386], [-71.4378043, 43.8072324], [-71.4375585, 43.8071551]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008ee55df500dc51c05aa6badb50e74540b90b83e8ffdb51c034aac25554e745403fc978ef03dc51c033e609df56e7454015a353fc04dc51c0c3222b6453e745408ee55df500dc51c05aa6badb50e74540",-71.43764935,43.807246825)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)  # u = long axis (NW-SE), v = 12.8m width
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-1.5,1.5,-1.5,1.5,EAVE,11.6,mat='trim')  # clock tower midway
    s.pyramid(0,0,1.75,1.75,11.6,13.2,mat='roof')

    for t in (0.22,0.5,0.78):  # short street facade at +u (SE) end, 3 bays
        s.win(Rt,t,1.05,0.2,2.8,'door'); s.win(Rt,t,0.95,4.3,6.3)
    s.win(Rt,0.5,1.0,8.0,9.2,'disc')  # pediment circular window
    for t in (0.14,0.26,0.44,0.56,0.74,0.86):  # 3 paired groups, long sides
        s.win(F,t,0.9,4.4,6.5); s.win(Bk,t,0.9,4.4,6.5)
    for t in (0.25,0.5,0.75):
        s.win(F,t,0.95,1.1,3.0); s.win(Bk,t,0.95,1.1,3.0); s.win(Lf,t,0.95,1.1,3.0)
    s.win(((1.5,-1.5),(1.5,1.5)),0.5,1.25,9.7,11.2,'disc')  # clock, street side

    s.band(U0,U1,V0,V1,0,0.6,mat='accent',off=0.06)
    s.band(U0,U1,V0,V1,6.55,7.05,mat='trim',off=0.10)
    for v in (-4.6,-1.6,1.6,4.6): s.box(U1-0.05,U1+0.18,v-0.22,v+0.22,0,6.6,mat='trim')  # pilasters
    s.box(U1-0.05,U1+0.55,-1.7,1.7,3.15,3.55,mat='trim')  # center door pediment slab
    s.chimney(U0+2,0,9.2,11.2,0.8,mat='accent'); s.chimney(U1-2,0,9.2,11.2,0.8,mat='accent')
    s.steps(Rt,0.5,w=2.2,top=0.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
