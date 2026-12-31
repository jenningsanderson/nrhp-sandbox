#!/usr/bin/env python3
"""Kirkland Store (98001215), Main St.,corner Iron Springs Rd. and Kirkland Jct. Rd., Kirkland.
Evidence: 1923 Kirkland Store: poured-concrete western Boomtown false-front, L-shaped 100x72.5 ft with 29x33 ft ell, nearly flat built-up roof, two flat-topped pediments (main + bar), three front entrances (central inset double doors), 6/6 and multi-pane windows, reconstructed front porch roof on rough posts, balcony added 1994/95 after 1890s photo. Photos viewed (historic false-front + balcony).
MATCH: REJECT nearest 95m2 (13.4x7.3m, far too small for 100x72.5ft store); chosen candidate 567m2 L outline 31x25m at 29.3m by size/shape convergence, score 10.7. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 30deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001215"; NAME='Kirkland Store'; GERS="81aaf664-fa35-4a91-87ce-cb7e4a980f93"
ANG=30; EAVE=6.8; TOTAL=8.2
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.35, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.70915921666666,34.417194099999996)
FOOTPRINTS=[{'gersId': '81aaf664-fa35-4a91-87ce-cb7e4a980f93', 'version': 3, 'outline': [[-112.7091518, 34.4173741], [-112.7093866, 34.4172634], [-112.7092794, 34.4171085], [-112.7091084, 34.4171891], [-112.7090465, 34.4170997], [-112.7089826, 34.4171298], [-112.7091518, 34.4173741]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000092393bbe622d5cc046d9b6836c3541401fce0d97662d5cc0ad6818e3683541407fae6cd5642d5cc01a31b3cf6335414069d43208622d5cc0b45fd27366354140f8359204612d5cc0f155e18563354140b71b8ef85f2d5cc0f09760826435414092393bbe622d5cc046d9b6836c354140",-112.70915921666666,34.417194099999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: form/features sharpened WITHIN the chosen footprint (still
    # too small / 29.3m from NRHP point for documented 100x72.5ft store --
    # identity unverified, flagged in README; model not overshot past outline).
    s.walls(-14.3,10.5,-2.7,17.0,0,EAVE); s.box(-14.3,10.5,-2.7,17.0,EAVE,EAVE+0.16,mat='roof')
    s.walls(-14.3,10.5,-2.7,17.0,EAVE,TOTAL-0.7,mat='wall')
    # ell (bar) as distinct lower volume, own flat roof + parapet cap
    s.walls(3.8,10.5,-14.2,-2.7,0,4.2); s.box(3.8,10.5,-14.2,-2.7,4.2,4.38,mat='roof')
    s.walls(3.8,10.5,-14.2,-2.7,4.38,4.75,mat='wall')
    F=((-14.3,17.0),(10.5,17.0)); Bk=((10.5,-2.7),(-14.3,-2.7)); L=((-14.3,17.0),(-14.3,-2.7))
    R=((10.5,-2.7),(10.5,17.0)); ER=((10.5,-14.2),(10.5,-2.7)); EB=((10.5,-14.2),(3.8,-14.2)); EW=((3.8,-14.2),(3.8,-2.7))
    # three front entrances: central inset double doors in dark recess frame
    s.box(-3.15,0.85,16.9,17.18,0.05,3.25,mat='accent')
    s.win(F,0.5,1.9,0.1,2.9,'door'); s.win(F,0.5,1.7,3.0,3.45)   # transom
    for t in (0.14,0.86):
        s.win(F,t,1.05,0.1,2.8,'door'); s.win(F,t,0.95,2.9,3.35)
    for t in (0.3,0.7): s.win(F,t,1.9,0.75,2.95)                  # storefront glass
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,0.95,4.3,6.2)  # upper 6/6 row
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.9,1.0,2.8); s.win(L,t,0.9,1.0,2.8); s.win(L,t,0.9,4.3,6.2)
    s.win(R,0.3,0.9,1.0,2.8); s.win(R,0.7,0.9,4.3,6.2)
    for t in (0.3,0.7): s.win(ER,t,0.9,1.0,2.8); s.win(EW,t,0.9,1.0,2.8)
    s.win(EB,0.5,1.05,0.1,2.8,'door')
    # two flat-topped false-front pediments (main wide + bar), cornice-capped,
    # stepped parapet shoulders, poured-concrete panel joints/pilasters
    s.box(-11,1,16.6,17.08,TOTAL-0.7,TOTAL,mat='wall'); s.box(3,9.5,16.6,17.08,TOTAL-0.7,TOTAL-0.25,mat='wall')
    s.box(-11.25,1.25,16.55,17.15,TOTAL-0.12,TOTAL+0.08,mat='trim')
    s.box(2.75,9.75,16.55,17.15,TOTAL-0.37,TOTAL-0.17,mat='trim')
    s.box(-14.3,-11,16.65,17.05,TOTAL-1.15,TOTAL-0.7,mat='wall')
    s.box(9.5,10.5,16.65,17.05,TOTAL-1.15,TOTAL-0.7,mat='wall')
    for u in (-14.3,-7.5,-1.9,3.8,10.5): s.box(u-0.22,u+0.22,16.92,17.14,0,TOTAL-0.7,mat='trim')
    s.box(-14.3,10.5,16.8,17.1,3.35,3.7,mat='trim')
    s.band(-14.3,10.5,-2.7,17.0,0,0.5,mat='trim',off=0.08)  # concrete foundation
    # reconstructed front porch roof on rough posts + 1994/95 balcony above
    s.box(-13.5,9.7,17.0,19.2,0,0.28,mat='trim'); s.box(-13.7,9.9,17.0,19.4,3.25,3.5,mat='roof')
    for u in (-13,-8,-3,2,7,9.4): s.column(u,19.05,0.28,3.25,0.16,mat='accent')
    s.box(-9,5,17.0,18.9,3.55,3.8,mat='trim'); s.rail(((-8.9,18.8),(4.9,18.8)),3.85,4.75,n=16)
    s.rail(((-8.9,17.1),(-8.9,18.8)),3.85,4.75,n=4); s.rail(((4.9,17.1),(4.9,18.8)),3.85,4.75,n=4)
    s.steps(((-14.3,19.2),(10.5,19.2)),0.5,w=2.4,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.2m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
