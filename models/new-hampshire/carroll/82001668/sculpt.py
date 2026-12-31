#!/usr/bin/env python3
"""Freese's Tavern (82001668), Main St., Moultonborough.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 2.5-story braced-frame gable clapboard tavern c.1780; north+east front shed porches, 2nd floor 3 windows 9/6 each east/north, south blank below attic intersected by shed stable wing (3 large glazed doors, 3 windows above), gables 2 attic 6/6, asphalt roof, 2 brick chimneys; 1.5-story office c.1870 north corner, 1950s wings northwest. Photos: Old Country Store sign on main gable, stable wing foreground, porches; rear view long wing.
MATCH: Chosen f3a127a5 v2 score35.1 dist4.9m area373.3 complex footprint. Rejected 283ebac1 east fragment, 05dd62bf named 'The Old Country Store' 737.1m2 NE merged/neighbour complex (sign is on tavern in photo but footprint is oversize NE), post office south. Complex/merged extent flagged in model. Anchor = footprint ring vertex-mean, never NRHP point [-71.39682924499994, 43.75494764200005].
Frame: u at 45deg, U -11.7..9.1, V -15.950000000000001..10.73 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001668"; NAME="Freese's Tavern"; GERS="f3a127a5-6699-4001-84de-ddc4ad139037"
ANG=45; EAVE=6.8; TOTAL=10.0
U0=-11.7; U1=9.1; V0=-15.950000000000001; V1=10.73
WALL=[0.95, 0.93, 0.88, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.25, 0.25, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-71.39693621, 43.754880150000005)
FOOTPRINTS=[
 {'gersId': 'f3a127a5-6699-4001-84de-ddc4ad139037', 'version': 2, 'outline': [[-71.3968871, 43.7549628], [-71.396956, 43.755005], [-71.397068, 43.7549094], [-71.3970062, 43.7548716], [-71.396967, 43.7549051], [-71.3969172, 43.7548747], [-71.3970184, 43.7547883], [-71.3968885, 43.7547089], [-71.3967406, 43.7548351], [-71.3969131, 43.7549406], [-71.3968871, 43.7549628]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000013ad269966d951c02ad9fb9ea2e04540dd7c23ba67d951c082a8fb00a4e045407192e68f69d951c0b43808dfa0e04540cb53b18c68d951c0f056f1a19fe04540d7a546e867d951c0b40af6baa0e04540134e661767d951c0f689f2bb9fe0454041fadcbf68d951c0a4f32be79ce0454025ea059f66d951c004c01d4d9ae04540b57faf3264d951c0bb2fc26f9ee04540a8f6330667d951c018b6c1e4a1e0454013ad269966d951c02ad9fb9ea2e04540",-71.39693621,43.754880150000005)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+4,U1-2,V0+5,V1-4,0,EAVE)  # main tavern block
    s.roof_gable(U0+4,U1-2,V0+5,V1-4,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(U0+1,U0+7,V0+1,V0+6,0,4.6)  # stable wing
    s.roof_shed_v(U0+1,U0+7,V0+1,V0+6,5.4,4.6,over=0.3)
    s.walls(U1-5,U1-1,V1-5,V1-1,0,4.4)  # office wing
    s.roof_gable(U1-5,U1-1,V1-5,V1-1,4.4,6.2,axis='v',over=0.3)

    # Stage-5 fix: openings moved onto the actual main-block walls (the
    # footprint-extent faces floated clear of the tavern); regular 3-window
    # upper rows on both long faces, 2 attic 6/6 on each gable end.
    Fm=((U0+4,V0+5),(U1-2,V0+5)); Nm=((U1-2,V1-4),(U0+4,V1-4))
    for t in (0.25,0.5,0.75):
        s.win(Fm,t,0.95,4.0,6.1); s.win(Nm,t,0.95,4.0,6.1)
        s.win(Fm,t,0.95,1.2,3.0)
        s.win(((U0+1,V0+1),(U0+7,V0+1)),t,1.25,0.2,2.9,'arch')
        s.win(((U0+1,V0+6),(U0+7,V0+6)),t,0.9,3.6,4.4)
    s.win(Fm,0.45,1.25,0.2,2.8,'door')
    for seg in (((U1-2,V1-4),(U1-2,V0+5)),((U0+4,V0+5),(U0+4,V1-4))):
        for t in (0.38,0.62): s.win(seg,t,0.85,7.2,8.6)
    # North shed porch: sloped shed roof on posts (was a flat slab)
    s.roof_shed_v(U0+4,U1-2,V0+3.4,V0+5.1,3.15,3.6,over=0.25)
    s.box(U0+4,U1-2,V0+3.5,V0+5.0,0,0.22,mat='trim')  # porch deck
    for u in (-7,-3.5,0,3.5,6.8): s.column(u,V0+3.75,0.22,3.2,0.10)
    s.rail(((U0+4.2,V0+3.7),(U1-2.2,V0+3.7)),0.22,1.05,n=16)
    # East shed porch wrapping the gable end, posts + deck + sloped roof
    s.roof_shed_u(U1-2,U1+0.1,V0+5.2,V1-7.5,3.6,3.15,over=0.25)
    s.box(U1-2,U1-0.1,V0+5.3,V1-7.7,0,0.22,mat='trim')
    for v in (-10.2,-6.5,-2.8,0.6): s.column(U1-0.45,v,0.22,3.2,0.10)
    s.rail(((U1-0.4,V0+5.5),(U1-0.4,V1-7.9)),0.22,1.05,n=14)
    # Old Country Store sign board on the east main gable (photo identity
    # cue; lettering not modelled): dark board, light inner panel, brackets
    s.box(U1-2.02,U1-1.82,-5.3,1.1,6.95,8.55,mat='accent')
    s.box(U1-1.84,U1-1.76,-4.9,0.7,7.2,8.3,mat='trim')
    for v in (-4.6,0.4): s.box(U1-2.05,U1-1.7,v,v+0.16,8.55,8.85,mat='accent')

    s.band(U0+4,U1-2,V0+5,V1-4,6.35,6.85,mat='trim',off=0.09)
    s.chimney(1,-1,8.8,11.0,0.9,mat='accent'); s.chimney(-6,3,8.4,10.6,0.85,mat='accent')
    s.steps(Fm,0.45,w=2.0,top=0.45,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
