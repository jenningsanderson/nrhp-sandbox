#!/usr/bin/env python3
"""Plummer, John A., House (98000646), 269 Pearl St., Marianna, Arkansas.
Evidence: c.1900 two-story frame Queen Anne/Colonial Revival house, weatherboard, belt course, dentil cornice, low gable-on-hip composition roof, gingerbread small gables, hip dormers with louvered vents, two interior chimneys, shed-roof wraparound porch east+south on Tuscan columns with rounded turret+finial at SE corner, beveled bay projections with brackets, leaded/stained glass. Front east (-v in frame, u=north). Section 7 read; text-led.
MATCH: Nearest d844a0e7 score 32.5, dist 7.5m (<=25m assumptive), 175.2m2, height 5.82m fits two-story house vs 13.6m neighbour (188.5m2, h3.58, likely carriage/storage). identity_held assumptive with height convergence.
Frame: u width 16.9m at 90deg, v depth 15.3m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000646"; NAME="Plummer, John A., House"; GERS="d844a0e7-cd84-4e89-9a17-b82e91397c1a"
ANG=90; EAVE=7.0; TOTAL=9.6; W=16.9; D=15.3
WALL=[0.8, 0.78, 0.72, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="weatherboard"
ANCHOR=(-90.76201150,34.78114457)
FOOTPRINTS=[
 {'gersId': 'd844a0e7-cd84-4e89-9a17-b82e91397c1a', 'version': 4, 'outline': [[-90.7619063, 34.7812163], [-90.7620028, 34.7812188], [-90.7620044, 34.781177], [-90.7620928, 34.7811793], [-90.7620944, 34.7811374], [-90.7620569, 34.7811365], [-90.7620589, 34.7810815], [-90.7619946, 34.7810798], [-90.7619935, 34.7811106], [-90.7619104, 34.7811085], [-90.7619063, 34.7812163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007347a412c3b056c012cd4de5fe634140785d64a7c4b056c09b8246fafe6341401e5a1aaec4b056c096b1a19bfd6341401821e120c6b056c0f5e7ecaefd634140be1d9727c6b056c05b57714ffc6341403ccc4d8ac5b056c0209be447fc6341400c48b192c5b056c05c01857afa634140a1aeff84c4b056c07a48426cfa634140ef906280c4b056c08bc7a06efb634140de9ed623c3b056c05610035dfb6341407347a412c3b056c012cd4de5fe634140",-90.76201150,34.78114457)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2+2.4,D2,0,7.0); s.roof_hip(-W2,W2,-D2+2.4,D2,7.0,9.6,3.4,over=0.5)
    F=((W2,-D2+2.4),(-W2,-D2+2.4)); Sf=((-W2,-D2+2.4),(-W2,D2)); Nf=((W2,D2),(W2,-D2+2.4))
    for t in (0.18,0.82): s.win(F,t,1.15,1.1,3.3); s.win(F,t,1.15,4.5,6.6)
    s.win(F,0.42,1.25,0.2,3.4,'door'); s.win(F,0.62,1.5,1.1,3.3); s.win(F,0.58,1.1,4.5,6.6)
    for seg in (Sf,Nf):
     for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.1,3.3); s.win(seg,t,1.1,4.5,6.6)
    for t in (0.3,0.55,0.8): s.win(((-W2,D2),(W2,D2)),t,1.1,4.5,6.6)
    s.roof_shed_v(-W2,W2,-D2,-D2+2.4,3.55,4.05); s.roof_shed_u(-W2-2.2,-W2,-D2,D2-2,4.05,3.55)
    for u in (-7.5,-4.5,-1.5,1.5,4.5,7.5): s.column(u,-D2+0.25,0,3.55,0.14)
    for v in (-4,-1,2,5): s.column(-W2-1.95,v,0,3.55,0.14)
    s.cyl(-W2-0.6,-D2+0.6,1.55,0,3.9,mat='wall'); s.cone(-W2-0.6,-D2+0.6,1.85,3.9,5.6); s.column(-W2-0.6,-D2+0.6,5.6,6.5,0.05,mat='accent')
    s.band(-W2,W2,-D2+2.4,D2,3.65,3.9,mat='trim',off=0.07); s.band(-W2,W2,-D2+2.4,D2,6.7,7.0,mat='trim',off=0.09)
    s.dormer(-5.5,-D2+3.4,'S',7.15,w=1.5,h=1.3,depth=1.6); s.dormer(5.5,-D2+3.4,'S',7.15,w=1.5,h=1.3,depth=1.6)
    s.chimney(-3,2,8.2,10.4,0.8); s.chimney(4,3,8.2,10.4,0.8)
    s.steps(((W2,-D2),(-W2,-D2)),0.42,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
