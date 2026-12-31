#!/usr/bin/env python3
"""Mountain Home Hotel (82000385), 195 N. 2nd, West, Mountain Home, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1910 Mountain Home Hotel (Bengoechea Block): three-story rectangular brick-and-stone commercial building, Second Renaissance/Romanesque detail, inset front/side entries under stone arches with keystones, inset corner entrance behind square stone column, stone quoins, segmental arches over second/third-story windows, corbelled brick cornice, octagonal cupola and half-circle parapet with name/date, first-floor plate-glass storefront with mezzanine lights. Photo viewed from east.
MATCH: Chosen 5982284b 28.7 m, 382 m2 24x16 m, Overture height 8.0 m consistent with 3 stories - assumptive (just beyond 25 m) but convergent; rejected named Anchustegui Pelota Court west (wrong identity) and 'etc. Mountain Home' 235 m away (name-sim only).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000385"; NAME='Mountain Home Hotel'; GERS="5982284b-43c1-409f-bfe8-835c665160b4"
ANG=29; EAVE=9.7; TOTAL=12.4; W=23.8; D=16.0
WALL=[0.56, 0.36, 0.28, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-115.6963404,43.1306016)
FOOTPRINTS=[
 {'gersId': '5982284b-43c1-409f-bfe8-835c665160b4', 'version': 2, 'outline': [[-115.696482, 43.13061], [-115.696384, 43.130484], [-115.696128, 43.130589], [-115.696226, 43.130715], [-115.696482, 43.13061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002c103d2993ec5cc0e94317d4b79045404a5d328e91ec5cc05d5320b3b39045401d75745c8dec5cc0d21bee23b7904540fe277ff78eec5cc05f0ce544bb9045402c103d2993ec5cc0e94317d4b7904540",-115.6963404,43.1306016)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: front = +u narrow east face (photo from east: paired bays,
    # storefront, arched entry, half-circle name parapet); long side = -v face
    # with sparse upper windows. Stage-5: paired bays (not six-bay grid),
    # vertical half-circle parapet seated on cornice (not flat roof disc).
    s=UVSculptor(PTS,T,_th)
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2+0.5,W2-0.5,-D2+0.5,D2-0.5,EAVE-0.22,EAVE-0.08,mat='roof')  # recessed roof
    s.band(-W2,W2,-D2,D2,4.42,4.58,mat='accent',off=0.07)   # string course
    s.band(-W2,W2,-D2,D2,9.18,9.42,mat='wall',off=0.14)     # corbelled cornice
    s.band(-W2,W2,-D2,D2,9.42,9.62,mat='accent',off=0.18)
    F=((W2,-D2),(W2,D2))                                # east front, t along v
    for cv in (-4.6,0.2,4.9):                           # three paired bays
        for dv in (-0.85,0.85):
            for h0 in (4.85,7.55):
                s.win(F,(cv+dv+D2)/D,0.92,h0,h0+1.80,'arch',mat='roof')
    for cv in (-4.6,4.9):                               # storefront bays + mezzanine
        dark(F,(cv+D2)/D,3.6,0.55,2.95); dark(F,(cv+D2)/D,3.6,3.12,3.72)
        s.box(W2-0.02,W2+0.20,cv-1.85,cv+1.85,0.20,0.52,mat='trim')
    s.win(F,(0.2+D2)/D,1.55,0.15,3.55,'arch',mat='roof') # inset arched entry
    s.box(W2-0.02,W2+0.34,-0.75,1.15,3.55,3.82,mat='accent')  # entablature/keystone block
    s.box(W2+0.10,W2+0.52,-D2-0.10,-D2+0.42,0,3.85,mat='accent') # square corner column
    S=((-W2,-D2),(W2,-D2))                              # long side: sparse windows
    for u in (-8.5,-4.0,1.5,7.5):
        for h0 in (4.85,7.55): s.win(S,(u+W2)/W,0.92,h0,h0+1.80,'arch',mat='roof')
    for u in (-6.0,4.0): dark(S,(u+W2)/W,2.6,0.55,2.95)
    for v in (-D2,D2):                                  # stone quoins, front corners
        for i in range(9):
            h0=i*1.08; s.box(W2-0.55,W2+0.16,v-0.16 if v<0 else v-0.55,v+0.55 if v<0 else v+0.16,h0,h0+0.62,mat='accent')
    for i in range(22):                                 # corbel dentils, front+side
        v=-D2+0.4+i*0.72; s.box(W2-0.05,W2+0.24,v-0.14,v+0.14,8.82,9.18,mat='wall')
    # vertical half-circle name parapet on front cornice (lettering not modelled)
    for w,mat,off in ((5.3,'accent',0.16),(4.9,'trim',0.22)):
        o=[(-.5,9.55),(.5,9.55)]+[(0.5*math.cos(math.pi*i/12),9.55+(w/2)*math.sin(math.pi*i/12)) for i in range(1,12)]
        s.B.poly(s.T(W2,-D2),s.T(W2,D2),(0.2+D2)/D,w,o,mat,off)
    s.box(W2-0.30,W2+0.30,-2.65,3.05,9.38,9.62,mat='accent')  # parapet seat
    s.cyl(W2-2.6,-D2+2.4,1.45,EAVE-0.1,11.05,mat='wall',seg=8)  # octagonal cupola
    s.cone(W2-2.6,-D2+2.4,1.75,11.05,TOTAL,seg=8)
    s.chimney(-7.0,3.0,EAVE-0.2,10.9,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.7m/total 12.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
