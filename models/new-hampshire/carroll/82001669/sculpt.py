#!/usr/bin/env python3
"""Union Church (82001669), S. Main St., South Wolfeboro.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). Rectangular clapboard gable church, split granite foundation, gable facade to road, recessed 8ft porch screened by 2 square Doric columns+antae, doors at recess ends, 3 second-story 6/6 facade windows, projecting cornice/pediment, pilaster corner boards; low 3-stage tower near front ridge: square stage, octagonal belfry elliptical-arch openings, dome/spire/fish weathervane; sides 3 large 16/12 windows, small modern south rear wing. Photo facade porch, tower/belfry/dome, side wing.
MATCH: Chosen bf1bbcb6 v4 score28.9 dist11.1m area96.6 nearest <=25m on S. Main St, 10.7x9.0m (smaller than 35ft-square auditorium+porch, ML extent). Rejected 5a4fff0f north and 21d2f153 east larger fragments/neighbours, ce7d9bc6 south. Nearest+road convergence, assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.17685572299996, 43.56307292900004].
Frame: u at -77deg, U -4.369999999999999..4.369999999999999, V -5.2299999999999995..5.2299999999999995 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001669"; NAME='Union Church'; GERS="bf1bbcb6-581f-4072-b2dc-c683681e3c7b"
ANG=-77; EAVE=6.5; TOTAL=10.0
# Stage-5: modelled at nomination size (35 ft = 10.67 m square auditorium
# + 8 ft = 2.44 m recessed porch = 13.11 m deep); the 96.6 m2 ML footprint
# is too small for the documented building, so the model honestly extends
# beyond it, centred on the footprint anchor.
U0=-5.335; U1=5.335; V0=-6.61; V1=6.5
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1766621, 43.56298915)
FOOTPRINTS=[
 {'gersId': 'bf1bbcb6-581f-4072-b2dc-c683681e3c7b', 'version': 4, 'outline': [[-71.1766098, 43.5630397], [-71.1767397, 43.563018], [-71.1767144, 43.5629386], [-71.1765845, 43.5629603], [-71.1766098, 43.5630397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ccc930934dcb51c0c1ec54af11c84540e9d907b44fcb51c098874cf910c84540dd2eea494fcb51c0f9533e5f0ec84540c11e13294dcb51c022b946150fc84540ccc930934dcb51c0c1ec54af11c84540",-71.1766621,43.56298915)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-1.35,1.35,V1-3.4,V1-0.7,8.6,10.7,mat='trim')  # square tower stage
    s.band(-1.35,1.35,V1-3.4,V1-0.7,10.45,10.75,mat='trim',off=0.14)
    s.cyl(0,V1-2.05,1.25,10.7,12.3,seg=8)  # octagonal belfry
    # elliptical-arch belfry openings on the four cardinal faces
    s.win(((-0.85,V1-0.82),(0.85,V1-0.82)),0.5,0.6,11.0,12.05,'arch')
    s.win(((0.85,V1-3.28),(-0.85,V1-3.28)),0.5,0.6,11.0,12.05,'arch')
    s.win(((1.23,V1-2.9),(1.23,V1-1.2)),0.5,0.6,11.0,12.05,'arch')
    s.win(((-1.23,V1-1.2),(-1.23,V1-2.9)),0.5,0.6,11.0,12.05,'arch')
    # domed cap (stacked octagonal cones), not a plain cone spire
    s.cone(0,V1-2.05,1.5,12.3,13.05,seg=8)
    s.cone(0,V1-2.05,1.05,12.95,13.65,seg=8)
    s.cone(0,V1-2.05,0.5,13.55,14.15,seg=8)
    s.column(0,V1-2.05,14.15,14.75,0.035,mat='accent')  # vane rod
    s.box(-0.04,0.04,V1-2.45,V1-1.65,14.45,14.78,mat='accent')  # fish vane

    # recessed porch: dark recess panel, columns, end doors
    s.box(U0+0.4,U1-0.4,V1-0.25,V1+0.05,0,3.55,mat='accent')
    for t in (0.14,0.86): s.win(F,t,1.0,0.15,2.7,'door')
    for u in (-1.85,1.85): s.column(u,V1+0.18,0,3.55,0.19)  # square Doric columns
    for u in (U0+0.35,U1-0.85): s.box(u,u+0.5,V1-0.05,V1+0.3,0,3.55,mat='trim')  # antae
    s.box(U0,U1,V1-0.1,V1+0.35,3.55,3.95,mat='trim')  # porch entablature
    for t in (0.25,0.5,0.75): s.win(F,t,0.9,4.45,6.15)
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.05,1.5,4.3); s.win(Rt,t,1.05,1.5,4.3)
    s.win(Bk,0.5,0.95,1.6,3.8)

    s.band(U0,U1,V0,V1,0,0.55,mat='accent',off=0.06)
    s.band(U0,U1,V0,V1,6.1,6.55,mat='trim',off=0.11)
    s.rail(((U0+0.4,V1+0.22),(U1-0.4,V1+0.22)),0.35,1.15,n=9)
    s.steps(F,0.5,w=2.0,top=0.5,n=3)
    s.walls(U0-0.2,U0+2.2,V0+0.4,V0+2.6,0,2.9)  # small rear side wing
    s.roof_shed_u(U0-0.2,U0+2.2,V0+0.4,V0+2.6,3.3,2.9,over=0.2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 10.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
