#!/usr/bin/env python3
"""Claremont Warehouse No. 34 (79000320), 43 River St., Claremont.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1912 Sullivan Machinery Co. Warehouse No.34, Arthur S. Coffin, brick, trolley track inside, windows bricked/plywood by 1978; HAER form calls it high one-story but building is four stories, irregular four-sided footprint about 300ft long and 50-75ft wide, converted residential. Photo viewed: tall brick end elevation with large ground opening, long side elevation receding, parapet.
MATCH: REJECTED top daf694e8 (9.8m,325m2) and c96bfcb8 (14.3m,345m2) as fragments/adjacent sheds an order too small for a 300ft warehouse. REASSIGNED to 0b3c7d77 (14.7m,2416.7m2,92.8m long) matching documented 300ft length and irregular width; modelled as footprint prism. identity_held assumptive (merged/irregular outline).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000320"; NAME="Claremont Warehouse No. 34"; GERS="0b3c7d77-facd-421c-a81e-4d678f68fda0"
ANG=0; EAVE=13.2; TOTAL=14.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.75, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-72.3437476,43.37571305)
FOOTPRINTS=[
 {'gersId': '0b3c7d77-facd-421c-a81e-4d678f68fda0', 'version': 3, 'outline': [[-72.3443811, 43.3755418], [-72.3432401, 43.3755558], [-72.3432441, 43.3758581], [-72.3433373, 43.3758507], [-72.3438964, 43.3757876], [-72.3443866, 43.3756843], [-72.3443811, 43.3755418]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000137706570a1652c0f7a3f2c011b04540400b53a5f71552c05c69633612b04540e1021ab6f71552c0e6b7431e1cb04540cebf023df91552c0e05630e01bb0454094cd0b66021652c0051fdece19b04540900b186e0a1652c0720f536c16b04540137706570a1652c0f7a3f2c011b04540",-72.3437476,43.37571305)
T,_th=uv_transform(ANG)
PTS_UV=[(x,y) for x,y in PTS]
def build():
    s=UVSculptor(PTS,T,_th)
    s.prism(PTS_UV,0,EAVE,mat='wall',cap='roof')
    # Documented 1978 state: openings bricked up or plywood-covered, not a
    # glazed grid. Structural bays stay regular; infill type/presence varies.
    S=((-51.3,-18.9),(41.1,-17.4))  # south long wall follows footprint edge
    infill=['wall','accent','wall','wall','accent','wall','accent','wall','wall','accent','wall','accent','wall']
    for i in range(13):
     t=(7.3+i*7.0)/92.6
     for j,h0 in enumerate((1.2,4.4,7.6,10.6)):
      if (i*4+j)%11==5: continue  # some openings fully lost/blank
      if j==0 and i%4==2:  # stage6: wider ground loading openings break the grid
       s.win(S,t,3.2,0.2,3.4,'rect',infill[(i+1)%13]); continue
      wdt=1.5 if j<3 else 1.2  # stage6: narrower top-floor openings
      s.win(S,t,wdt,h0,h0+(2.3 if j==0 else 2.0),'rect',infill[(i+j*3)%13])
    N=((33.2,15.2),(-12.0,8.2))
    for i in range(7):
     for j,h0 in enumerate((4.4,7.6,10.6)):
      if (i+j)%5==3: continue
      s.win(N,(i+0.5)/7,1.5,h0,h0+2.0,'rect',infill[(i*2+j)%13])
    s.win(((-51.5,-10),(-51.5,2)),0.5,4.2,0.2,4.6,'door')  # large end loading opening in photo
    for h0 in (5.2,8.4,11.2): s.win(((-51.5,-8),(-51.5,4)),0.5,1.5,h0,h0+1.9)
    s.prism(PTS_UV,12.55,13.0,mat='accent',cap=None)  # corbelled parapet band
    s.prism(PTS_UV,EAVE,13.85,mat='wall',cap='roof')  # brick parapet
    s.prism(PTS_UV,13.85,TOTAL,mat='accent',cap='roof')  # parapet coping course
    for i in range(14):  # stage6: brick pier at EVERY bay division, stone caps
     u=-51.3+i*7.0; v=-18.85+(u+51.3)*1.5/92.6
     s.box(u-0.7,u+0.7,v-0.25,v+0.25,0,13.2,mat='wall')
     s.box(u-0.85,u+0.85,v-0.35,v+0.35,12.9,13.25,mat='accent')
    s.box(-51.8,-51.35,-3.2,3.2,4.8,5.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/parapet 14.2m from four-story height in photo/description; HAER 'high one story' and Overture h7.10 rejected as inconsistent.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
