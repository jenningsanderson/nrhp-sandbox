#!/usr/bin/env python3
"""Public School No. 29 (Valley Rd. and Old Lancaster Pike, Hockessin).
Evidence: NPS Text Sec.7 + Photos 1-3 viewed (facade NW, eastern elevation, portico detail). Built 1870 one-room school about 36x29 ft, stone basement, brick walls, second floor + 8-ft west extension c.1890 enclosing stair and open brick arched portico; shingled gable roof, wood fish-scale gable ends, Stick sunburst at peak, three-bay gable facade to Valley Rd, double archway on central iron post fills two bays + staircase third, 6/6 sash with shutters, stained-glass stair window, stucco first floor + white paint overall, later exterior brick chimney east wall. MATCH: top candidate exact name, score61.4 dist3.6m area123.7, rectangle 11.8x10.4 m. Frame u(SE)/v(NE), facade NW u- end. Bell tower pierced roof during school use only - not modelled (absent in photos).
Anchor = footprint ring vertex-mean, never the NRHP point. No procedural
generator; explicit dimensions from evidence above. Frame u at -49 deg
from east, v 90 deg CCW."""
import math, sys
from pathlib import Path
REF="78000894"; NAME="Public School No. 29"; GERS="82d855e7-fdcf-4885-8565-056f3334c84d"
ANG=-49; EAVE=6.4; TOTAL=9.6
WALL=[0.88,0.85,0.78,1]; ROOF=[0.30,0.29,0.28,1]; ACCENT=[0.16,0.20,0.18,1]; TEXTURE="stucco"
ANCHOR=(-75.70052188, 39.78918006)
FOOTPRINTS=[
 {'gersId': '82d855e7-fdcf-4885-8565-056f3334c84d', 'version': 2, 'outline': [[-75.7005217, 39.7892367], [-75.7006132, 39.7891755], [-75.7005221, 39.7890951], [-75.7004307, 39.7891563], [-75.7005217, 39.7892367]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dae8f758d5ec52c0c7a64bb505e543405749bfd8d6ec52c0f8a6e9b303e543400468a55ad5ec52c088f7771101e54340526749dbd3ec52c058f7d91203e54340dae8f758d5ec52c0c7a64bb505e54340",-75.70052188,39.78918006)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5 plan toward documented 44x29 ft (36x29 + 8 ft west extension)
    # within the footprint: 12.2 x 8.6 m, not the near-square 11.8x10.4 m.
    s.box(-5.15,7.35,-5.45,3.45,0,0.4,mat='trim')
    s.walls(-2.6,7.2,-5.3,3.3,0,3.45)   # ground-floor schoolroom, back wall of portico at u=-2.6
    s.walls(-5.0,-2.6,0.45,3.3,0,3.45)  # enclosed stair bay (third facade bay)
    s.walls(-5.0,7.2,-5.3,3.3,3.45,6.4) # upper floor over schoolroom + extension
    # Recessed open double-arch portico (Photos 1/3): front arcade at u=-5,
    # 2.4 m deep (the 8 ft extension), door in the back wall behind it.
    # Piers at the ends; slender central iron post between the arches.
    s.box(-5.15,-4.8,-5.3,-4.85,0.35,3.45,mat='wall')
    s.box(-5.15,-4.8,0.0,0.45,0.35,3.45,mat='wall')
    s.column(-4.98,-2.42,0.35,2.05,0.09,mat='accent')  # central iron post
    for cv in (-3.86,-0.99):  # arch spandrels: stepped wall above each arch curve
        for i in range(9):
            dv=-1.28+i*0.32
            curve=2.0+math.sqrt(max(0.0,1.15**2-min(1.15,abs(dv))**2))
            s.box(-5.12,-4.83,cv+dv-0.17,cv+dv+0.17,curve-0.04,3.45,mat='wall')
            s.box(-5.18,-4.8,cv+dv-0.17,cv+dv+0.17,curve-0.04,curve+0.14,mat='trim')
    s.box(-5.0,-2.6,-5.3,0.45,0.3,0.42,mat='trim')  # portico floor
    s.seg((-5.0,-5.3),(-2.6,-5.3),0.35,3.45)        # portico side wall
    s.box(-5.0,-2.6,-5.3,0.45,3.3,3.48,mat='wall')  # portico ceiling
    s.roof_gable(-5.0,7.2,-5.3,3.3,6.4,9.6,axis="u",over=0.4)
def openings(s):
    # NW gable facade (u=-5, v -5.3..3.3): portico arches fill two bays,
    # stair window the third; door recessed in portico back wall (u=-2.6).
    s.win(((-2.6,-5.3),(-2.6,0.45)),0.66,1.5,0.42,2.75,"door")  # double door behind right arch
    s.win(((-2.6,-5.3),(-2.6,0.45)),0.20,0.95,1.0,2.75)          # window behind left arch
    s.win(((-5.0,0.45),(-5.0,3.3)),0.5,1.05,0.9,3.0)             # staircase window
    for v in (-3.86,-0.99,1.88): s.win(((-5.0,v-0.55),(-5.0,v+0.55)),0.5,1.05,3.95,5.95)
    s.win(((-5.0,-1.45),(-5.0,-0.55)),0.5,0.8,6.85,8.2)          # gable window under sunburst
    for u in (-0.8,2.3,5.4):  # long sides: three 6/6 sash bays (eastern elevation Photo 2)
        for vv in (3.3,-5.3):
            s.win(((u-0.55,vv),(u+0.55,vv)),0.5,1.0,1.05,3.05)
            s.win(((u-0.55,vv),(u+0.55,vv)),0.5,1.0,3.95,5.95)
            for du in (-0.78,0.78):  # documented shutters
                s.box(u+du-0.24,u+du+0.24,vv-0.05,vv+0.05,1.05,3.05,mat='accent')
                s.box(u+du-0.24,u+du+0.24,vv-0.05,vv+0.05,3.95,5.95,mat='accent')
    for v in (-3.2,1.2):  # SE gable end, inferred
        s.win(((7.2,v-0.55),(7.2,v+0.55)),0.5,1.0,1.05,3.05)
        s.win(((7.2,v-0.55),(7.2,v+0.55)),0.5,1.0,3.95,5.95)
def refine(s):
    s.band(-5.0,7.2,-5.3,3.3,3.45,3.68,mat='trim',off=0.07)
    s.band(-5.0,7.2,-5.3,3.3,6.15,6.45,mat='trim',off=0.11)
    s.chimney(7.2,-1.0,0,9.95,0.8,mat='wall')  # later exterior brick chimney, east wall
    # Stick sunburst within the gable peak (text/Photos 1): fan of thin rays
    # from above the gable window, kept inside the roof slopes.
    a,b=s.T(-5.0,-5.3),s.T(-5.0,3.3)
    for ang in (-55,-36,-18,0,18,36,55):
        dv=0.72*math.sin(math.radians(ang)); dh=0.72*math.cos(math.radians(ang))
        x0=(-1.0+5.3)/8.6-0.5; x1=(-1.0+dv+5.3)/8.6-0.5
        s.B.poly(a,b,0.5,8.6,[(x0-0.008,8.42),(x0+0.008,8.42),(x1+0.008,8.42+dh),(x1-0.008,8.42+dh)],"trim",0.09)
    s.B.poly(a,b,0.5,8.6,[(-0.09,8.34),(0.09,8.34),(0.09,8.46),(-0.09,8.46)],"trim",0.09)
    s.steps(((-5.0,-5.3),(-5.0,0.45)),0.66,w=2.2,top=0.42,n=2)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m, ridge 9.6 m (two schoolroom floors + steep gable, Photos 1-2); plan 12.2x8.6 m toward documented 44x29 ft within footprint; Overture height 6.56 m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
