#!/usr/bin/env python3
"""Meaders, F.W., House (07000258), 521 South Broadway, Ada.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). Italian Renaissance two-story red-brick house (Ada Brick), T-plan, hipped terra-cotta tile roof with finials, east front deeply recessed arcaded porch (three segmental arches a-b-a, massive brick columns/piers with cast-stone caps/urns, balcony above), porte-cochere north, one-story south wing, triple divided-light windows (4/1,8/1,4/1), cast-stone cornice/quoins, brick chimney. Photos 1-2 viewed (front, garage). Detached garage not modelled.
MATCH: Chosen 5be003c2 score13.6 dist26.4m area223.7m2, 22.8m N-S x 9.8m E-W rectangle west of point across wide setback from S. Broadway; facade width/depth + orientation fit, next candidate 3792.8m2 institutional block north rejected. ML rectangle simplifies T-plan/porch; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -11.5..11.5m at 90deg, v -5.1..5.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000258"; NAME="Meaders, F.W., House"; GERS="5be003c2-4bdf-42ad-a6fc-8544fee38b80"
ANG=90; EAVE=7.4; TOTAL=9.8; U0=-11.5; U1=11.5; V0=-5.1; V1=5.1
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.55, 0.3, 0.2, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-96.67955392,34.76952515)
FOOTPRINTS=[
 {'gersId': '5be003c2-4bdf-42ad-a6fc-8544fee38b80', 'version': 4, 'outline': [[-96.679502, 34.7694214], [-96.6794986, 34.7696277], [-96.6796059, 34.7696289], [-96.6796092, 34.7694226], [-96.679502, 34.7694214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000043e4f4f57c2b58c0d8eb82667c624140612bb2e77c2b58c040cc142983624140cbaabea97e2b58c03ac7253383624140e30396b77e2b58c0d2e693707c62414043e4f4f57c2b58c0d8eb82667c624140",-96.67955392,34.76952515)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=5.5,over=0.55)
    # Stage 2: openings/features
    F=((U1,V0),(U0,V0))
    for t in (0.16,0.5,0.84): s.win(F,t,2.6,0.6,3.4,'arch',mat='roof'); s.win(F,t,1.15,4.3,6.7,mat='roof')  # triple divided-light centre
    s.win(F,0.5,1.4,0.2,3.0,'door')
    for seg in (((U0,V0),(U0,V1)),((U1,V1),(U1,V0)),((U0,V1),(U1,V1))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.2,1.1,3.2); s.win(seg,t,1.2,4.4,6.7)
    # Stage 3: materials/refinement
    s.box(U0,U1,V0-2.2,V0,3.55,3.9,mat='trim')
    for u in (-11,-3.8,3.8,11): s.box(u-0.72,u+0.72,V0-2.35,V0-1.25,0,4.6,mat='wall'); s.box(u-0.9,u+0.9,V0-2.45,V0-1.15,4.6,5.18,mat='trim')  # massive piers/caps
    s.rail(((U0,V0-2.1),(U1,V0-2.1)),3.9,4.7,n=17); s.band(U0,U1,V0,V1,6.95,7.4,mat='trim',off=0.12); s.chimney(-4,2.5,8.2,10.2,0.8); s.steps(F,0.5,w=3.0,top=0.5,n=3)

    # Stage 5 fix (judge: T-plan/porte-cochere/south wing/triple windows
    # collapsed to hipped block, piers/caps/urns/finials underscaled):
    # north porte-cochere on piers, articulated one-story south wing with
    # triple windows, triple divided-light flanks upstairs, massive piers
    # with urns, roof finials, cast-stone quoins. Identity held unchanged.
    for t in (0.16,0.5,0.84):
        for dt in (-0.056,0.056): s.win(F,t+dt,0.62,4.3,6.7,mat='roof')
    s.box(U1,U1+3.7,-3.3,1.3,3.52,3.88,mat='roof'); s.box(U1,U1+3.7,-3.3,1.3,0,0.3,mat='trim')
    for v in (-2.85,0.85): s.box(U1+3.05,U1+3.65,v-.32,v+.32,0.3,3.52,mat='wall')
    s.walls(U0,U0+6.6,V0-2.65,V0,0,3.72); s.roof_hip(U0,U0+6.6,V0-2.65,V0,3.72,5.05,inset=2.3,over=.35)
    s.win(((U0+6.6,V0-2.65),(U0,V0-2.65)),0.5,1.15,0.9,3.1,mat='roof')
    for dt in (-0.19,0.19): s.win(((U0+6.6,V0-2.65),(U0,V0-2.65)),0.5+dt,0.62,0.9,3.1,mat='roof')
    for u in (-11,-3.8,3.8,11): s.cyl(u,V0-1.8,0.34,5.18,5.82,mat='trim',seg=8)
    for u in (-6.2,6.2): s.cone(u,0,0.3,9.55,10.65,mat='trim',seg=8)  # ridge finials
    for su in (-1,1):
        for k in range(5): s.box(su*U1-.34,su*U1+.34,V0-.14,V0+.22,.6+k*1.42,1.35+k*1.42,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.8m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
