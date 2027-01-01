#!/usr/bin/env python3
"""Co-Operative Publishing Company Building (73001564), Harrison Ave. and 2nd St., Guthrie.
Evidence: Text+photos: three stories above full basement, 50x140ft brick, canted corner entry with balconies on fluted stone Doric columns each floor (STATE CAPITAL / ESTABLISHED 1889 lettering not modelled), onion-dome open tower with engaged turrets+dentil frieze over entry, east elevation three bays engaged brick columns stone turret caps, large display windows first floor, paired 1/1 windows upper, rusticated basement. Photos viewed.
MATCH: score 37.0 dist 3.0m; 42.8x14.8m extents match 50x140ft nomination dims exactly, margin small vs neighbouring Guthrie blocks. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90deg, modelled 42.8x14.8m at centre (-2.43,-1.06), front N, eave 11.5m total 17.0m.
Gaps: corner tower at south-east end simplified; lettering omitted. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73001564"; NAME='Co-Operative Publishing Company Building'; GERS="399acef7-dd4b-4b30-a58c-3bed155d0ca0"
ANG=-90; EAVE=11.5; TOTAL=17.0; W=42.8; D=14.8; CU=-2.43; CV=-1.06
WALL=[0.45, 0.26, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.425751,35.877727)
FOOTPRINTS=[{'gersId': '399acef7-dd4b-4b30-a58c-3bed155d0ca0', 'version': 1, 'outline': [[-97.4256812, 35.8777212], [-97.425683, 35.8779426], [-97.4258456, 35.8779417], [-97.4258435, 35.8776802], [-97.4258425, 35.8775548], [-97.4256798, 35.8775556], [-97.4256809, 35.8776907], [-97.4256812, 35.8777212]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000069215c5c3e5b58c0c180142b59f04140a5dde8633e5b58c0f261516c60f041405049e70d415b58c0b7a5c46460f04140b56d1805415b58c062ac25d357f04140cdafe600415b58c0523937b753f0414057e47c563e5b58c0f935edbd53f041400a021a5b3e5b58c06e403a2b58f0414069215c5c3e5b58c0c180142b59f04140",-97.425751,35.877727)
T,_th=uv_transform(ANG)
F=((-23.83, 6.34), (18.97, 6.34)); Bk=((18.97, -8.46), (-23.83, -8.46)); Lf=((-23.83, 6.34), (-23.83, -8.46)); Rt=((18.97, -8.46), (18.97, 6.34))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-23.83,18.97,-8.46,6.34,0,11.5)
    s.box(-23.83,18.97,-8.46,6.34,11.5,11.78,mat='roof')  # flat roof/parapet cap
    s.box(14.57,18.97,1.94,6.34,0,13.6,mat='wall')  # canted corner tower
    for t in (0.08, 0.22, 0.36, 0.64, 0.78, 0.92): s.win(F,t,2.0,0.35,3.1)  # storefronts
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.2,0.95,2.95,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.2,0.95,2.95,'rect'); s.win(Rt,t,1.2,0.95,2.95,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(F,t,1.2,4.75,6.75,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.2,4.75,6.75,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.2,4.75,6.75,'rect'); s.win(Rt,t,1.2,4.75,6.75,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(F,t,1.2,8.55,10.55,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.2,8.55,10.55,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.2,8.55,10.55,'rect'); s.win(Rt,t,1.2,8.55,10.55,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.cyl(16.77,4.14,2.0,13.6,14.6,mat='wall',seg=10)
    s.cone(16.77,4.14,2.3,14.6,17.0,seg=10)  # onion dome approx
    s.box(14.27,19.27,1.64,6.64,3.8,4.02,mat='trim')  # balcony slab
    s.box(14.27,19.27,1.64,6.64,7.6,7.819999999999999,mat='trim')  # balcony slab
    s.column(16.77,4.14,16.8,18.0,0.05,mat='accent')
    s.box(-22.97,18.11,6.34,6.56,10.60,11.45,mat='trim')  # sign/frieze band, lettering not modelled
    s.box(-23.78,-22.88,-8.41,-7.51,11.50,12.50,mat='wall')  # parapet turret/pier
    s.cone(-23.33,-7.96,0.62,12.50,13.40,seg=8)
    s.box(18.02,18.92,-8.41,-7.51,11.50,12.50,mat='wall')  # parapet turret/pier
    s.cone(18.47,-7.96,0.62,12.50,13.40,seg=8)
    s.box(-23.78,-22.88,5.39,6.29,11.50,12.50,mat='wall')  # parapet turret/pier
    s.cone(-23.33,5.84,0.62,12.50,13.40,seg=8)
    s.box(18.02,18.92,5.39,6.29,11.50,12.50,mat='wall')  # parapet turret/pier
    s.cone(18.47,5.84,0.62,12.50,13.40,seg=8)
    s.band(-23.83,18.97,-8.46,6.34,3.60,3.92,mat='trim',off=0.08)
    s.steps(((-23.83, 6.34), (18.97, 6.34)),0.06,w=2.6,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 17.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
