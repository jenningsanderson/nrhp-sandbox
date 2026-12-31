#!/usr/bin/env python3
"""U.S. Inspection Office, Morley Gate-Nogales, Arizona (14000244), International St. at Morley Ave., Nogales.
Evidence read/viewed: NPS Text PDF Section 7 + photos pp.21-27 viewed (Photos PDF not digitized, 1965-byte placeholder). 1930 Spanish Revival 1-story stucco inspection kiosk, low-pitched hipped Spanish-tile roof, wide eaves, chamfered west front with band of three 1/1 windows facing flat-roofed one-lane porte-cochere of equal floor area on two stucco columns with ogee crowns, arched north entry + arched check-in window, east pair of round-header 1/1 windows, wrap-around concrete stairs, flagpole. Custom House in bound second form is a separate resource; this ref is the Morley Gate kiosk only.
MATCH: identity_held reassignment: nearest 92225f73 (1222m2, score57.5) and 1676195c (710m2) explicitly rejected as the non-contributing port Main/Head buildings, far larger than the documented kiosk; chosen 3afb20eb score48.0 dist22.0m area280.3m2 is the long narrow kiosk+porte-cochere roof strip along International St. Kiosk block modelled at its east end, porte-cochere canopy west (footprint strip longer than documented canopy, not fully modelled); openings on kiosk walls only.
Frame: u at 52.8deg, modelled block u[15,22] v[-3.1,3.1] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="14000244"; NAME='U.S. Inspection Office, Morley Gate-Nogales, Arizona'; GERS="3afb20eb-3f2b-415c-aee2-1e654a8bce86"
ANG=52.8; EAVE=3.4; TOTAL=4.6
WALL=[0.82, 0.66, 0.52, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.94259618,31.33248340)
FOOTPRINTS=[{'gersId': '3afb20eb-3f2b-415c-aee2-1e654a8bce86', 'version': 1, 'outline': [[-110.9424903, 31.3326505], [-110.9427691, 31.3323308], [-110.9427167, 31.3323018], [-110.9424086, 31.3326505], [-110.9424903, 31.3326505]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000006d3d5c251bc5bc0807f4a9528553f407b0b355456bc5bc01a749da113553f4028f96c7855bc5bc0e56613bb11553f40061e296c50bc5bc0807f4a9528553f4006d3d5c251bc5bc0807f4a9528553f40",-110.94259618,31.33248340)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=15,22,-3.1,3.1
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # chamfered west front (documented): octagonal-ish kiosk plan
    s.prism([(U0,-1.6),(U0+1.5,V0),(U1,V0),(U1,V1),(U0+1.5,V1),(U0,1.6)],0,EAVE,mat='wall')
    # one-lane porte-cochere of EQUAL floor area to kiosk (~7x5.6m), not overlong strip
    s.box(7.3,U0,-2.8,2.8,2.95,3.15,mat='roof')
    for v in (-2.5,2.5):  # two stucco columns with ogee crowns
        s.column(8.0,v,0,2.55,0.24); s.cyl(8.0,v,0.34,2.55,2.8,mat='trim',seg=12); s.cyl(8.0,v,0.44,2.8,2.95,mat='trim',seg=12)
    # Stage 2
    for t in (0.22,0.5,0.78): s.win(((U0,-1.6),(U0,1.6)),t,0.8,1.15,2.55)  # three-window band on chamfered front
    s.win(F,0.32,1.05,0.15,2.6,'door'); s.win(F,0.72,1.0,1.1,2.6,'arch')
    for t in (0.36,0.64): s.win(Rt,t,0.8,1.15,2.65,'arch')
    s.win(Bk,0.5,0.9,1.15,2.55)
    # Stage 3
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.2,over=0.55)
    s.band(U0,U1,V0,V1,3.15,3.4,mat='trim',off=0.08)
    s.box(U0-0.4,U1+0.4,V1,V1+0.7,0,0.35,mat='trim')
    s.box(U0-0.7,U1+0.7,V1+0.7,V1+1.15,0,0.18,mat='trim')  # wrap-around stair tiers
    s.box(U1,U1+0.7,V0,V1,0,0.35,mat='trim'); s.box(U1+0.7,U1+1.15,V0,V1,0,0.18,mat='trim')
    s.column(18.5,0,TOTAL-0.4,8.6,0.05,mat='trim')
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 4.6m from photo proportion of 1-story kiosk; no Overture height.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
