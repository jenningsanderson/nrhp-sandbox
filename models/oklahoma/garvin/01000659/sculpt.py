#!/usr/bin/env python3
"""First National Bank Building (01000659), 100 West Main, Stratford.
Evidence: 1907-08 two-story blond-brick Late Victorian/Romanesque bank, narrow ~25ft south front on Main, longer east elevation on Hyden, canted stone corner entrance under two-story turret with bell-shaped patterned metal roof, hipped patterned metal main roof, two gabled dormers, six brick chimneys, small metal towerets, arched first-floor windows, paired 1/1 second-floor windows with transoms, terra-cotta bands. Photos 1-3 viewed.
MATCH: identity_held merged: score36 dist4m candidate is whole downtown block (1762m2); bank modelled at documented ~8.5x18m south-east sub-block of merged footprint, turret at SE corner; across-street 307m2 candidate rejected (south of Main). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="01000659"; NAME="First National Bank Building"; GERS="9ee5380c-8008-4bfb-a4cd-89f1dbd20a57"
ANG=0; EAVE=7.6; TOTAL=10.8
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.55, 0.2, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-96.96283564,34.79579543)
FOOTPRINTS=[
 {'gersId': '9ee5380c-8008-4bfb-a4cd-89f1dbd20a57', 'version': 4, 'outline': [[-96.9628806, 34.7959291], [-96.9628796, 34.7959488], [-96.9631232, 34.7959578], [-96.9631339, 34.7957599], [-96.9632232, 34.7957632], [-96.9632279, 34.7956775], [-96.9631332, 34.795674], [-96.9631322, 34.7956929], [-96.9629528, 34.7956863], [-96.9629485, 34.7957654], [-96.9628745, 34.7957627], [-96.9628788, 34.7956845], [-96.9626352, 34.7956756], [-96.9626334, 34.7957086], [-96.962446, 34.7957017], [-96.9624381, 34.7958468], [-96.9624596, 34.7958476], [-96.962454, 34.7959499], [-96.962628, 34.7959563], [-96.96263, 34.7959199], [-96.9628806, 34.7959291]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000fcbcf3d59f3d58c0a5373701e165414013ffc1d19f3d58c02da578a6e165414035817dcfa33d58c080fff7f1e1654140d08a5efca33d58c0effbdc75db654140e7afeb72a53d58c01fae8b91db6541401146a286a53d58c0de54a4c2d865414047ec6ef9a33d58c0852348a5d86541405f2e3df5a33d58c06794d343d9654140dde5c704a13d58c00830760cd9654140ddcebef2a03d58c0e92400a4db654140c0e95dbc9f3d58c036f0598ddb654140c00067ce9f3d58c091b75cfdd86541409e7eabd09b3d58c0d31cb4b2d865414063c21ec99b3d58c0ae1287c7d9654140a08a1bb7983d58c0916fa58dd965414029fbf895983d58c02950d54ede654140296e26f0983d58c0d04c8b55de654140e179a9d8983d58c092e0b2afe1654140b08d78b29b3d58c0c8c562e5e16541408109dcba9b3d58c0285e0ab4e0654140fcbcf3d59f3d58c0a5373701e1654140",-96.96283564,34.79579543)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: 8.5m wide (u) x 18m deep (v) two-story block, hipped metal roof
    s.walls(27,35.5,-13,5,0,EAVE)
    s.roof_hip(27,35.5,-13,5,EAVE,TOTAL-1.2,3.2,over=0.35)
    s.cyl(34.6,-12.1,1.7,0,9.2,mat='wall',seg=12)  # corner turret
    # stage2 openings: south front paired upper, arched lower; east arched lower, paired upper
    F=((27,-13),(35.5,-13)); E=((35.5,-13),(35.5,5)); W=((27,5),(27,-13))
    for t in (0.28,0.62):
        s.win(F,t,1.5,4.4,6.9); s.win(F,t,1.7,0.9,3.6,'arch')
    for t in (0.25,0.5,0.75):
        s.win(E,t,1.6,0.9,3.6,'arch'); s.win(E,t,1.5,4.4,6.9)
    s.win(F,0.92,1.3,0.2,3.2,'door')
    for t in (0.3,0.6): s.win(W,t,1.0,4.4,6.7)
    # stage3 materials/features: bell turret cap, dormers, chimneys, toweret, bands
    s.cone(34.6,-12.1,2.0,9.2,11.6,mat='roof',seg=12)
    s.dormer(30.5,-9,'S',8.2,w=1.1,h=1.3); s.dormer(35.0,-2,'E',8.2,w=1.1,h=1.3)
    for u,v in ((28,-11),(28,-4),(28,3),(34,3),(31,4)): s.chimney(u,v,8.6,10.4,0.65)
    s.cone(27.4,-12.6,0.55,8.4,10.2,mat='roof',seg=8)
    s.band(27,35.5,-13,5,7.25,7.6,mat='trim',off=0.09)
    s.band(27,35.5,-13,5,3.95,4.2,mat='accent',off=0.07)
    s.box(26.8,35.7,-13.25,-12.95,0,0.7,mat='trim')


    # stage5 fix (judge: sparse south storefront/paired upper, turret bell underscaled; merged footprint unchanged)
    s.cyl(34.6,-12.1,1.95,0,9.3,mat='wall',seg=14)
    s.cone(34.6,-12.1,2.5,9.0,12.1,mat='roof',seg=14)
    s.column(34.6,-12.1,12.0,12.7,0.07,mat='accent')
    F5=((27,-13.1),(35.5,-13.1)); E5=((35.6,-13),(35.6,5))
    for t in (0.2,0.48): s.win(F5,t,1.9,0.75,3.8,'arch')
    for t in (0.14,0.27,0.42,0.55,0.7,0.83): s.win(F5,t,0.72,4.35,7.0)
    for t in (0.16,0.38,0.6,0.82):
        s.win(E5,t,1.7,0.75,3.8,'arch')
        s.win(E5,t-0.035,0.7,4.35,7.0); s.win(E5,t+0.035,0.7,4.35,7.0)
    s.box(26.9,35.6,-13.35,-13.05,3.9,4.25,mat='accent')
    s.band(27,35.5,-13,5,7.15,7.65,mat='trim',off=0.14)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
