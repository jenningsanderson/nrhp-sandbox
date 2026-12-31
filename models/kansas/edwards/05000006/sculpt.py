#!/usr/bin/env python3
"""Palace Theater (05000006), 222 E. 6th St., Kinsley.
Evidence: 1917 two-part commercial block movie theater, 33 ft wide x 150 ft deep, concrete foundation, solid dark-brown brick, SW corner of 6th St/Niles Ave, party wall west with one-story patterned-brick neighbour, parapets front (north) and east, taller rear (south) stage house, three-bay north facade with projecting brick elements, broken parapet: pedimented centre, stepped mirror-image side parapets, limestone egg-and-dart coping, rowlock/soldier brick courses, recessed panel, tripartite 1/1 second-story window, paired double-leaf entrances with paneled transoms flanked by metal poster cases, rectangular metal marquee spanning facade with incandescent outline and Palace name, east elevation six recessed pilaster bays with corbelling/limestone accents, two south-end east doorways, small windows. Photos 1-3 viewed (north front with marquee, west neighbour).
MATCH: No candidate within 145m of NRHP point (all scores 0.0, point apparently offset ~1 block north). Chosen 878c398c dist 181.0m area 687.1m2, 16.8x42.4m N-S: depth converges with stated 150ft (45.7m), east edge on Niles Ave corner, width exceeds stated 33ft (10.1m) because footprint merges the documented west one-story party-wall neighbour; theatre modelled as east 10.1m portion. Other candidates are E-W commercial blocks inconsistent with 33x150ft theatre plan. Identity_held + merged flagged; verify point offset at finalize.
Anchor = primary footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (footprint axes ~cardinal).
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF='05000006'; NAME='Palace Theater'; GERS='878c398c-7000-4223-bee7-9e16b723d565'
EAVE=7.8; TOTAL=10.4
WALL=[0.36, 0.22, 0.17, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-99.40968190,37.92309940)
FOOTPRINTS=[
 {'gersId': '878c398c-7000-4223-bee7-9e16b723d565', 'version': 3, 'outline': [[-99.4097699, 37.9229061], [-99.40959, 37.9229127], [-99.4095884, 37.923289], [-99.4097793, 37.9232898], [-99.4097699, 37.9229061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a7d887ab39da58c0b3637ec921f6424031b1f9b836da58c012c8db0022f642408bb443b236da58c0d6e07d552ef64240fa04f5d239da58c07ddd335c2ef64240a7d887ab39da58c0b3637ec921f64240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(0)

# Merged footprint 16.8 (E-W) x 42.4 (N-S); theatre = east 10.1m (33ft).
U0=-1.7; U1=8.4; V0=-21.2; V1=21.2
N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); S=((U1,V0),(U0,V0)); Wf=((U0,V1),(U0,V0))
def stage1(s):
    s.walls(U0,U1,-6,V1,0,EAVE)  # auditorium/lobby block
    s.box(U0,U1,-6,V1,EAVE-0.1,EAVE,mat='roof')
    s.walls(U0,U1,V0,-6,0,TOTAL)  # taller rear stage house
    s.box(U0,U1,V0,-6,TOTAL-0.1,TOTAL,mat='roof')
    # broken north parapet: pedimented centre, stepped sides
    s.box(U0,U0+3.1,V1-0.45,V1,EAVE,9.0,mat='wall'); s.box(U1-3.1,U1,V1-0.45,V1,EAVE,9.0,mat='wall')
    s.box(U0+3.1,U1-3.1,V1-0.45,V1,EAVE,9.55,mat='wall')
    s.prism([(U0+3.1,V1-0.45),(U1-3.1,V1-0.45),((U0+U1)/2,V1-0.45)],9.55,10.15,mat='wall')
def stage2(s):
    s.win(N,0.5,3.6,5.0,7.1)  # tripartite second-story window
    for t in (0.38,0.62): s.win(N,t,1.7,0.15,3.1,'door')  # paired double-leaf entrances
    for t in (0.14,0.86): s.win(N,t,1.25,0.8,2.9)  # poster cases
    for i in range(6):  # all six east pilaster bays carry a recessed panel/window
        t=0.10+i*0.16; s.win(E,t,1.4,4.6,6.6)
    s.win(E,0.16,1.2,0.15,2.9,'door'); s.win(E,0.30,1.1,0.15,2.9,'door')  # south-end east doorways
    s.win(E,0.23,1.0,1.4,2.8); s.win(E,0.93,1.0,1.8,3.0)  # small east windows
    s.win(S,0.5,1.2,0.15,2.8,'door')
def stage3(s):
    s.box(U0-0.15,U1+0.15,V1,V1+1.5,3.35,4.45,mat='accent')  # marquee spanning facade (lettering not modelled)
    s.box(U0-0.15,U1+0.15,V1+1.42,V1+1.58,3.3,4.5,mat='trim')  # marquee face/light outline
    for i in range(7):  # east integral pilasters
        v=V0+2+i*6.4; s.box(U1,U1+0.28,v-0.35,v+0.35,0,7.4,mat='wall')
    s.band(U0,U1,V0,V1,7.35,7.65,mat='trim',off=0.06)  # limestone coping/corbelling line
    s.box(U0+3.3,U1-3.3,V1-0.5,V1+0.04,7.55,8.35,mat='accent')  # recessed panel below pediment
    s.box(U0,U1,V1-0.5,V1+0.05,8.95,9.12,mat='trim')  # parapet coping

def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.4m from nomination dimensions/form and photo proportion; see README.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ks1-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
