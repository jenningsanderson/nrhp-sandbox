#!/usr/bin/env python3
"""Rabinowitz Building (87001238), 203--205 W. Eleventh St., Alma.
Evidence: 1915 two-story brick commercial building, flat roof, multi-colored glazed green/white brick front facade, recreated first-floor store entrances display windows recessed doorways transoms (two stores), paired sash windows second-floor front (photo 1: three bays, paired windows, checker/diamond glazed pattern, striped pilasters, pressed-metal cornice), numerous regular windows other sides, rear two garage-like doors + windows both floors. Lot 60x80ft.
MATCH: score60.8 dist4.2m name-sim1.00 'Rabinowitz Building' margin39.7 area357.8m2 14.6x24.6m plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -12deg, footprint u -7.7..7.7m v -12.5..12.5m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001238"; NAME='Rabinowitz Building'; GERS="e4d7a5de-e49c-4172-ad6a-89bccebd4ab2"
ANG=-12; EAVE=7.8; TOTAL=8.5; W=15.4; D=25.0
U0=-7.71; U1=7.71; V0=-12.52; V1=12.51
WALL=[0.84, 0.86, 0.78, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.14, 0.32, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-82.46692767,31.54309633)
FOOTPRINTS=[
 {'gersId': 'e4d7a5de-e49c-4172-ad6a-89bccebd4ab2', 'version': 2, 'outline': [[-82.4669809, 31.5432169], [-82.467026, 31.5429985], [-82.4668744, 31.5429758], [-82.4668294, 31.5431941], [-82.4669809, 31.5432169]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d356db03e39d54c06f224443108b3f406e1805c1e39d54c0ed461ff3018b3f40bcd52945e19d54c0fa844776008b3f40ec736b88e09d54c052e1bec40e8b3f40d356db03e39d54c06f224443108b3f40",-82.46692767,31.54309633)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: flat-roof two-story block, parapet/cornice
    s.walls(-7.3,7.3,-12.2,12.2,0,7.8); s.box(-7.05,7.05,-11.95,11.95,7.8,8.08,mat='roof')  # flat roof, inset (no pitched cap)
    s.box(-7.7,7.7,11.9,12.65,7.25,7.85,mat='trim')
    for u in (-7.0,-2.45,2.45,7.0):
        for i in range(14): s.box(u-0.55,u+0.55,12.15,12.62,i*0.56,(i+1)*0.56,mat='accent' if i%2==0 else 'trim')  # striped pilasters
    # Stage 2: two storefronts, paired upper sash, side/rear windows
    F=((-7.3,12.2),(7.3,12.2))
    for t in (0.25,0.75):
        s.win(F,t,1.5,0.2,3.3,'door'); s.win(F,t-0.13,2.3,0.55,3.3); s.win(F,t+0.13,2.3,0.55,3.3)
    for t in (0.13,0.25,0.37,0.5,0.63,0.75,0.87):
        if t not in (0.25,0.75): s.win(F,t,0.95,4.6,7.0)
    s.win(F,0.25,0.95,4.6,7.0); s.win(F,0.75,0.95,4.6,7.0)
    for seg in (((-7.3,12.2),(-7.3,-12.2)),((7.3,-12.2),(7.3,12.2))):
        for t in (0.16,0.36,0.56,0.76,0.92): s.win(seg,t,1.05,1.1,3.4); s.win(seg,t,1.05,4.6,7.0)
    Bk=((7.3,-12.2),(-7.3,-12.2))
    for t in (0.25,0.75): s.win(Bk,t,2.6,0.2,3.1,'door')
    for t in (0.16,0.38,0.62,0.84): s.win(Bk,t,1.05,4.6,7.0)
    # Stage 3: glazed checker bands front
    for h in (3.75,6.95):
        for i in range(14):
            u=-6.5+i*1.0
            if i%2==0: s.box(u-0.32,u+0.32,12.2,12.5,h,h+0.42,mat='accent')
    s.band(-7.3,7.3,-12.2,12.2,7.45,7.8,mat='trim',off=0.1)
    # Stage 5 fix: green/white checker + diamond glazed-brick front, pressed-metal cornice, storefronts
    for row,h0 in enumerate((3.55,4.1,7.0,7.45)):  # checker bands: spandrel + frieze
        for i in range(15):
            u=-6.72+i*0.96
            s.box(u-0.46,u+0.46,12.18,12.44,h0,h0+0.44,mat='accent' if (i+row)%2==0 else 'trim')
    for cx in (-4.7,0,4.7):  # stepped diamond pattern on spandrel
        for k,(du,dh,w) in enumerate(((0,0,1.5),(0,0.0,0.9))):
            s.box(cx-w/2,cx+w/2,12.44,12.58,3.72+k*0.22,4.32-k*0.22,mat='accent' if k==0 else 'trim')
    s.box(-7.85,7.85,11.95,12.95,7.85,8.18,mat='trim'); s.box(-7.7,7.7,12.0,12.8,7.55,7.88,mat='accent')  # pressed-metal cornice
    for i in range(24): s.box(-7.45+i*0.64,-7.2+i*0.64,12.55,12.9,7.5,7.86,mat='trim')  # dentils
    for t in (0.25,0.75):  # recreated storefronts: display windows, recessed door, transom
        s.win(F,t-0.145,2.9,0.5,3.05); s.win(F,t+0.145,2.9,0.5,3.05)
        s.win(F,t,1.35,0.15,3.05,'door'); s.box(-7.3+14.6*t-2.6,-7.3+14.6*t+2.6,12.18,12.42,3.08,3.52,mat='accent')
    for seg in (((-7.3,12.2),(-7.3,-12.2)),((7.3,-12.2),(7.3,12.2))):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(seg,t,1.25,1.0,3.5); s.win(seg,t,1.25,4.55,7.05)
    for t in (0.25,0.75): s.win(Bk,t,3.0,0.15,3.25,'door')  # rear garage-like doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.5m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
