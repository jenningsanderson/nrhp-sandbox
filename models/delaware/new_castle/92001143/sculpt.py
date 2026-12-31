#!/usr/bin/env python3
"""Archmere (3600 Philadelphia Pike, Claymont).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). Italian Renaissance limestone palazzo (The Patio, 1916-18): 'block of white Kentucky limestone', 'Eight symmetrically-placed limestone chimneys rise from the orange-tiled hip roof', eleven-bay west facade with seven-bay central pavilion and one-story porte cochere, seven-bay south facade, one-story arcaded porch centre of east facade, Palladian windows at ends of north/south elevations, 48-ft-square courtyard with 50-ft stained-glass skylight hidden under hip roof (not modelled externally). First-floor 12/12 sash, second 8/12. Photos: gate p.1, west facade p.3 viewed.
MATCH: REASSIGNED from top candidate d4233ea9 (score 56.9, 1000 m2, unnamed academy building) and 5fb4dac4 (54.1, 476 m2) to candidate 3 named 'The Patio' — the nomination's own name for the house ('The Patio, as the house is known'); 1390 m2 square plan + porte-cochere projection matches 11x7-bay palazzo around 48-ft courtyard. Other contributing resources (gate/fence/drive, academy halls) not modelled. Anchor = footprint ring vertex-mean, unverified.
Frame u at 35 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="92001143"; NAME="Archmere"; GERS="4fb9dbe7-f9b4-40bb-83f5-bb98b59d304d"
ANG=35; EAVE=10.2; TOTAL=14.8
WALL=[0.87, 0.84, 0.76, 1]; ROOF=[0.72, 0.38, 0.22, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-75.45382459999999, 39.802390224999996)
FOOTPRINTS=[
 {'gersId': '4fb9dbe7-f9b4-40bb-83f5-bb98b59d304d', 'version': 2, 'outline': [[-75.4540538, 39.8023557], [-75.4538152, 39.8020929], [-75.453463, 39.8022816], [-75.4537033, 39.8025464], [-75.4537749, 39.802508], [-75.4537943, 39.8025294], [-75.4540067, 39.8024156], [-75.4539856, 39.8023922], [-75.4540538, 39.8023557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f867ab370fdd52c02da17197b3e643405f9be84e0bdd52c049edeafaaae643408cbcac8905dd52c05e17d929b1e6434096e5907909dd52c0e2c226d7b9e64340b9cfe0a50add52c0a2630795b8e643401e673ff70add52c00c8a8b48b9e643408d2a1e720edd52c06ee6eb8db5e64340b7369e190edd52c062c8a0c9b4e64340f867ab370fdd52c02da17197b3e64340",-75.45382459999999,39.802390224999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-18.4,18.6,-27.8,8.4,0,0.35,mat='trim')  # plinth
    s.walls(-18.2,18.4,-27.6,8.2,0,10.2)  # square palazzo block, courtyard inside
    s.walls(-11.6,11.8,8.2,8.95,0,10.2)  # projecting seven-bay central pavilion, west
    s.walls(-18.9,-18.2,3.09,8.2,0,10.2)  # south corner pavilions (end bays of seven)
    s.walls(-18.9,-18.2,-27.6,-22.49,0,10.2)
    s.roof_hip(-18.2,18.4,-27.6,8.2,10.2,13.5,inset=7.0,over=0.55)  # orange tile hip, lowered (stage-5)
    # porte cochere: rectangular arcade block, central arch + smaller side arches (photo)
    s.box(-5.0,5.0,8.95,11.2,4.75,5.25,mat='trim')  # porte roof slab
    s.box(-5.0,-3.9,10.65,11.2,0,4.75,mat='wall'); s.box(3.9,5.0,10.65,11.2,0,4.75,mat='wall')
    s.box(-2.3,-1.7,10.65,11.2,0,4.75,mat='wall'); s.box(1.7,2.3,10.65,11.2,0,4.75,mat='wall')
    s.box(-5.0,5.0,10.65,11.2,3.85,4.75,mat='wall')  # arcade lintel above arches
    s.box(-8.2,8.2,-29.6,-27.6,3.9,4.35,mat='trim')  # east arcaded porch roof
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    ts=[(i+0.5)/11 for i in range(11)]  # eleven-bay west facade; centre seven on pavilion front
    W((-18.2,8.2),(18.4,8.2),[ts[i] for i in (0,1,9,10)],1.35,1.1,4.7)
    W((-18.2,8.2),(18.4,8.2),[ts[i] for i in (0,1,9,10)],1.25,6.3,9.3)
    tc=[(i+0.5)/7 for i in range(7)]  # pavilion bays align with west bays 2-8
    W((-11.6,8.95),(11.8,8.95),[tc[i] for i in (0,1,2,4,5,6)],1.35,1.1,4.7)
    W((-11.6,8.95),(11.8,8.95),tc,1.25,6.3,9.3)
    s.win(((-11.6,8.95),(11.8,8.95)),tc[3],2.4,0.15,4.6,"arch")  # central arched entrance
    # porte-cochere arches on its front wall
    s.win(((-5.0,11.2),(5.0,11.2)),0.5,3.1,0.1,4.35,"arch")
    s.win(((-5.0,11.2),(5.0,11.2)),0.19,1.35,0.1,3.55,"arch")
    s.win(((-5.0,11.2),(5.0,11.2)),0.81,1.35,0.1,3.55,"arch")
    # east facade: five French doors centre (music room), regular windows flanking, 11-bay rhythm
    W((18.4,-27.6),(-18.2,-27.6),[ts[i] for i in (0,1,2,8,9,10)],1.35,1.1,4.7)
    W((18.4,-27.6),(-18.2,-27.6),[ts[i] for i in (3,4,5,6,7)],1.5,0.4,4.4,"door")
    W((18.4,-27.6),(-18.2,-27.6),ts,1.25,6.3,9.3)
    for u in (-6.4,-3.2,0,3.2,6.4):  # east porch arcade arches, five bays
        s.win(((u-1.6,-29.55),(u+1.6,-29.55)),0.5,2.1,0.15,3.75,"arch")
    # south facade (u=-18.2): seven bays, Palladian in projecting corner pavilions, door centre
    vs=[-27.6+(i+0.5)*35.8/7 for i in range(7)]
    for v in (vs[0],vs[6]):
        s.win(((-18.9,v-2.5),(-18.9,v+2.5)),0.5,2.2,1.0,5.0,"arch")
        s.win(((-18.9,v-2.5),(-18.9,v+2.5)),0.5,1.9,6.3,9.3)
        s.rail(((-19.0,v-1.1),(-19.0,v+1.1)),5.75,6.25,n=5)  # balustraded double window
    for i in (1,2,4,5):
        s.win(((-18.2,vs[i]-2.5),(-18.2,vs[i]+2.5)),0.5,1.25,1.1,4.7)
        s.win(((-18.2,vs[i]-2.5),(-18.2,vs[i]+2.5)),0.5,1.15,6.3,9.3)
    s.win(((-18.2,vs[3]-2.5),(-18.2,vs[3]+2.5)),0.5,1.7,0.15,3.6,"door")
    s.win(((-18.2,vs[3]-2.5),(-18.2,vs[3]+2.5)),0.5,1.15,6.3,9.3)
    # north facade (u=18.4): eight bays, Palladian ends replace regular end windows
    vn=[-27.6+(i+0.5)*35.8/8 for i in range(8)]
    for v in (vn[0],vn[7]):
        s.win(((18.4,v-2.2),(18.4,v+2.2)),0.5,2.0,1.0,5.0,"arch")
        s.win(((18.4,v-2.2),(18.4,v+2.2)),0.5,1.7,6.3,9.3)
        s.rail(((18.5,v-1.0),(18.5,v+1.0)),5.75,6.25,n=5)
    for i in (1,2,3,5,6):
        s.win(((18.4,vn[i]-2.2),(18.4,vn[i]+2.2)),0.5,1.25,1.1,4.7)
        s.win(((18.4,vn[i]-2.2),(18.4,vn[i]+2.2)),0.5,1.15,6.3,9.3)
    s.win(((18.4,vn[4]-2.2),(18.4,vn[4]+2.2)),0.5,1.7,0.15,3.6,"door")
    s.win(((18.4,vn[4]-2.2),(18.4,vn[4]+2.2)),0.5,1.15,6.3,9.3)
def refine(s):
    for h0,h1 in ((0.9,1.1),(5.15,5.5),(9.55,9.9)):
        s.band(-18.2,18.4,-27.6,8.2,h0,h1,mat='trim',off=0.1)
        s.band(-11.6,11.8,8.2,8.95,h0,h1,mat='trim',off=0.1)  # string courses carry over pavilion
    for u,v in ((-18.2,8.2),(18.4,8.2),(-18.2,-27.6),(18.4,-27.6)):  # quoins
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.35,10.2,mat='trim')
    s.rail(((-5.0,11.2),(5.0,11.2)),5.25,6.15,n=13)  # porte balustrade
    s.rail(((-5.0,8.95),(-5.0,11.2)),5.25,6.15,n=4); s.rail(((5.0,8.95),(5.0,11.2)),5.25,6.15,n=4)
    for u,v in ((-4.7,10.85),(-2.0,10.85),(2.0,10.85),(4.7,10.85),(-4.7,9.3),(4.7,9.3),(-2.0,9.15),(2.0,9.15)):
        s.column(u,v,0,4.75,0.17)  # eight composite columns
    for u in (-6.8,-3.4,3.4,6.8):  # paired fluted pilasters flanking porte block (trim strips)
        s.box(u-0.16,u+0.16,8.9,9.05,0.35,5.15,mat='trim')
    for u in (-7.6,-5.1,-2.55,0,2.55,5.1,7.6): s.column(u,-29.3,0,3.9,0.15)  # east arcade
    s.rail(((-8.2,-29.6),(8.2,-29.6)),4.35,5.1,n=17)  # east porch balustrade crown
    s.steps(((-3,11.2),(3,11.2)),0.5,w=4.5,top=0.35,n=2)
    for u in (-13.5,-4.5,4.5,13.5):  # eight limestone chimneys
        for v in (-22.5,2.8): s.chimney(u,v,10.0,14.8,w=1.15,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2/hip ridge 13.5 (stage-5, lowered per photo)/chimneys 14.8 m from two tall floors + third floor hidden by roof (text) and west-facade photo proportions; Overture height 7.06 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
