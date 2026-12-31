#!/usr/bin/env python3
"""Fenwick Island Lighthouse Station (Off DE 54, Fenwick Island). Evidence: NPS Text Sec.7 continuation + Photos 1-2,6-8 exterior viewed. White-painted brick conical tower 84'5in, stone water table ~3ft above ground, south door, five 6/6 windows, black 10-sided gallery + lantern, ventilator ball. MATCH: top candidate exact name Fenwick Island Lighthouse, score 50.7 dist 10.9m area 30.2. Keeper houses/barn/shed are separate footprints, NOT modelled. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000642"; NAME="Fenwick Island Lighthouse Station"; GERS="1c595ed0-6ff2-42af-b4ee-08858183a7e5"
ANG=0; EAVE=22.9; TOTAL=25.7
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.1, 0.1, 0.11, 1]; ACCENT=[0.08, 0.1, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-75.05494918947369, 38.451361626315794)
FOOTPRINTS=[
 {'gersId': '1c595ed0-6ff2-42af-b4ee-08858183a7e5', 'version': 2, 'outline': [[-75.0549845, 38.4513596], [-75.0549817, 38.4513509], [-75.0549756, 38.4513433], [-75.0549668, 38.4513375], [-75.0549561, 38.4513342], [-75.0549446, 38.4513337], [-75.0549335, 38.4513361], [-75.0549233, 38.4513415], [-75.054916, 38.4513493], [-75.0549125, 38.4513586], [-75.0549132, 38.4513683], [-75.054918, 38.4513772], [-75.0549263, 38.4513843], [-75.0549373, 38.4513888], [-75.0549495, 38.4513902], [-75.0549616, 38.4513882], [-75.0549715, 38.4513837], [-75.0549791, 38.4513769], [-75.0549835, 38.4513686], [-75.0549845, 38.4513596]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000140000005d52b5dd84c352c02a5ec026c639434039d8f6d184c352c09542c5ddc5394340fe0461b884c352c06562049ec53943406917789384c352c0adfa5c6dc5394340ce0d976684c352c07d48ae51c5394340e0055b3684c352c0958a7c4dc53943401c7dcc0784c352c089809e61c5394340755204dd83c352c0eee9ea8ec5394340bd0166be83c352c0474959d0c539434010e9b7af83c352c059e25c1ec63943409987a7b283c352c0be79bb6fc63943408d7dc9c683c352c07d1464bac63943402e8c99e983c352c0c436f3f5c639434028b5bc1784c352c0ede3b21bc73943409f5be84a84c352c0115e7127c73943404ba2a87d84c352c07066aa16c739434092ad2ea784c352c047b9eaf0c6394340aa1d0fc784c352c0bed5dfb7c6394340759483d984c352c07db83f72c63943405d52b5dd84c352c02a5ec026c6394340",-75.05494918947369,38.451361626315794)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.cyl(0,0,3.08,0,0.95,mat='trim',seg=18)  # rubble-stone water table ~3 ft above ground
    for i in range(11):  # tapered conical brick tower, r 2.95 -> 2.02, to 22.9 m (75 ft brick)
        h0=0.95+i*2.0; r=2.95-0.085*i
        s.cyl(0,0,r,h0,min(h0+2.02,22.9),mat='wall',seg=18)
    s.cyl(0,0,2.58,22.9,23.18,mat='roof',seg=10)  # 10-sided cast-iron gallery floor, black
    s.cyl(0,0,1.58,23.18,24.75,mat='accent',seg=10)  # 10-sided lantern glazing, black
    s.cone(0,0,1.98,24.75,25.45,mat='roof',seg=10)  # lantern roof
    s.cyl(0,0,0.34,25.35,25.73,mat='roof',seg=10)  # ventilator + ball (84'5in total)
def openings(s):
    s.win((( -1.0,-2.92),(1.0,-2.92)),0.5,1.05,0.95,3.15,"door")  # south door at water-table level
    s.win(((2.78,-0.9),(2.78,0.9)),0.5,0.85,1.6,3.4)  # first-floor east window
    s.win(((2.25,-0.8),(2.25,0.8)),0.5,0.8,20.2,21.9)  # watchroom east window
    s.win(((-0.8,-2.55),(0.8,-2.55)),0.5,0.8,9.5,11.2)  # south mid window
    s.win(((-2.4,-0.8),(-2.4,0.8)),0.5,0.8,14.5,16.2)  # west window
    s.win(((-0.8,2.35),(0.8,2.35)),0.5,0.8,17.5,19.2)  # north window
def refine(s):
    for i in range(10):  # gallery railing posts + rail segments
        a=2*math.pi*i/10; x,y=2.5*math.cos(a),2.5*math.sin(a)
        s.column(x,y,23.18,24.05,0.045,mat='roof')
        b=2*math.pi*(i+1)/10
        s.rail(((x,y),(2.5*math.cos(b),2.5*math.sin(b))),23.95,24.05,n=1)
    s.box(-0.55,0.55,-3.35,-2.9,0,0.95,mat='trim')  # door step/platform
    s.cyl(0,0,3.0,0.95,1.18,mat='wall',seg=18)  # water-table cap

def build():
    s=_sculptor(); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Text dimensions: 84 ft 5 in (25.73 m) base to ventilator ball; brick portion about 75 ft (22.9 m); diameter 19 ft 7 in (5.97 m) at ground. Overture height 2.69 m ignored (tower).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
