#!/usr/bin/env python3
"""Delaware Academy of Medicine (1925 Lovering Ave., Wilmington).
Evidence: NPS Text Sec.7 pp.1-3 + Photos viewed (west facade, fanlight door). 'comprised of two sections - original 1931-32 and a 1958 addition. Both two stories and basement, brick, stone stringcourses'; historic (1815-16 Bank of Delaware, moved/re-erected) '35' w x 40' d footprint, cashier residence adding 23' depth', 'metal hipped roof pierced by two chimneys', marble cornice; '60x60 addition flat roof, white stone cornice', steps back 3' from historic entrance facade. North 3-bay facade: recessed semicircular loggia, Ionic columns, Palladian window above, blind reveals 1st/3rd bays. West main entrance fanlight door, 5 marble stairs.
MATCH: top candidate exact name (48.2, 16.8 m, 578.6 m2); rectangle 29.3x19.6 m = historic 10.7 m + addition 18.3 m widths, 19.2 m depth, exact convergence. Unnamed split candidates 67ecd7ec/09e0d720 rejected as fragments. Frame u NE along north facade, v NW (north +v); historic u-14.6..-3.9, addition u-3.9..14.6 set back at north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000240"; NAME="Delaware Academy of Medicine"; GERS="ded3b656-6fbb-42eb-bbb0-d5e70159d42c"
ANG=40.1; EAVE=7.6; TOTAL=9.9
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.56155685, 39.7623387)
FOOTPRINTS=[
 {'gersId': 'ded3b656-6fbb-42eb-bbb0-d5e70159d42c', 'version': 2, 'outline': [[-75.5613518, 39.7623562], [-75.5614994, 39.762491], [-75.5617619, 39.7623212], [-75.5616143, 39.7621864], [-75.5613518, 39.7623562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003fa31930ede352c0907351e394e1434050ee2d9befe352c0463f1a4e99e14340e2282fe8f3e352c01486b7bd93e14340d2dd1a7df1e352c05dbaee528fe143403fa31930ede352c0907351e394e14340",-75.56155685,39.7623387)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-14.6,-3.9,-9.8,9.8,0,7.6)                 # historic bank/residence block
    s.roof_hip(-14.6,-3.9,-9.8,9.8,7.6,9.9,inset=3.4,over=0.35)  # metal hip
    s.walls(-3.9,14.6,-9.8,8.9,0,7.9)                  # 1958 addition, set back 0.9 m north
    s.box(-3.9,14.6,-9.8,8.9,7.9,8.15,mat="roof")       # flat roof
    s.chimney(-9.2,-4.5,8.6,11.0,w=1.0); s.chimney(-9.2,4.5,8.6,11.0,w=1.0)

def openings(s):
    # historic north (v=9.8) 3 bays: centre loggia arch + Palladian above, side windows
    s.win(((-14.6,9.8),(-3.9,9.8)),0.5,2.6,0.2,3.6,"arch")
    s.win(((-14.6,9.8),(-3.9,9.8)),0.5,2.2,4.4,6.9,"arch")
    for t in (0.18,0.82):
        s.win(((-14.6,9.8),(-3.9,9.8)),t,1.15,1.1,3.5)
        s.win(((-14.6,9.8),(-3.9,9.8)),t,1.15,4.6,6.8)
    s.column(-10.35,10.25,0.2,3.6,r=0.14); s.column(-8.15,10.25,0.2,3.6,r=0.14)  # Ionic loggia
    # west facade (u=-14.6): fanlight main door south-of-centre, tall windows (Photo)
    s.win(((-14.6,-9.8),(-14.6,9.8)),0.34,1.35,0.35,3.4,"arch")
    for t in (0.08,0.55,0.72,0.9):
        s.win(((-14.6,-9.8),(-14.6,9.8)),t,1.15,1.0,3.6)
    for t in (0.15,0.4,0.65,0.88):
        s.win(((-14.6,-9.8),(-14.6,9.8)),t,1.15,4.7,6.9)
    s.steps(((-14.6,-9.8),(-14.6,9.8)),0.34,w=1.8,top=0.4,n=4)
    # addition north: salvaged windows 1st, smaller above, door midsection
    for k in range(5):
        t=(k+0.5)/5
        s.win(((-3.9,8.9),(14.6,8.9)),t,1.25,1.1,3.6)
        s.win(((-3.9,8.9),(14.6,8.9)),t,1.05,4.8,6.8)
    s.win(((-3.9,8.9),(14.6,8.9)),0.5,1.25,0.2,3.2,"arch")
    # south + east regular windows
    for k in range(8):
        t=(k+0.5)/8
        s.win(((-14.6,-9.8),(14.6,-9.8)),t,1.1,1.1,3.5)
        s.win(((-14.6,-9.8),(14.6,-9.8)),t,1.1,4.7,6.8)
    for k in range(4):
        t=(k+0.5)/4
        s.win(((14.6,-9.8),(14.6,8.9)),t,1.1,0.7,3.2)
        s.win(((14.6,-9.8),(14.6,8.9)),t,1.1,4.7,6.8)

def refine(s):
    s.band(-14.6,-3.9,-9.8,9.8,3.95,4.25,mat="trim",off=0.09)  # marble stringcourse
    s.band(-14.6,-3.9,-9.8,9.8,7.25,7.6,mat="trim",off=0.13)   # marble cornice
    s.band(-3.9,14.6,-9.8,8.9,3.95,4.2,mat="trim",off=0.08)
    s.band(-3.9,14.6,-9.8,8.9,7.55,7.95,mat="trim",off=0.14)   # white stone cornice/parapet

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2 storeys+basement both sections; historic eave 7.6 m, metal hip ridge 9.9 m (Photos), addition flat roof 7.9 m; Overture height 7.96 m agrees with addition/eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
