#!/usr/bin/env python3
"""Haakon County Courthouse, Philip (100003442). Art Deco courthouse 1930, four-story rectangular brick + Indiana limestone, west facade seven bays (five-bay centre, stepped-back side bays), two-story projecting entrance with quoins/engaged columns and dedication panel, paired/single windows separated by brick pilasters, flat roof, stepped stone parapet inscribed Haakon County Court House, east mirrors west, N/S five bays. No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': '5ce9c27d-e885-4ef4-bebe-9d4ee818cf84', 'version': 2, 'outline': [[-101.6663664, 44.0389657], [-101.6666002, 44.0389652], [-101.6665994, 44.0387489], [-101.6663655, 44.0387494], [-101.6663664, 44.0389657]]},
]
import math, sys
from pathlib import Path
REF="100003442"; NAME="Haakon County Courthouse"
GERS="5ce9c27d-e885-4ef4-bebe-9d4ee818cf84"
ANG=0; EAVE=11.2; TOTAL=12.6
WALL=[0.72, 0.55, 0.38, 1]; ROOF=[0.4, 0.39, 0.37, 1]; ACCENT=[0.22, 0.26, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-101.666482875, 44.038857300000004)
WKB="01030000000100000005000000cfc941bfa56a59c03795fbd3fc04464074a0e293a96a59c04fd7c9cffc04464020a28790a96a59c0c42055b9f5044640b16b7bbba56a59c0acde86bdf5044640cfc941bfa56a59c03795fbd3fc044640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Footprint x -9.35..9.35 (E-W depth), y -11.95..11.95 (N-S facade width).
    # Centre mass + stepped-back side bays (N/S outer bays recessed 0.35 so
    # the N/S centre three bays project to the footprint edge); facade west.
    s.prism([(-9.35,-8.6),(9.35,-8.6),(9.35,8.6),(-9.35,8.6)],0,EAVE,mat="wall")
    s.prism([(-8.55,-11.60),(8.55,-11.60),(8.55,-8.6),(-8.55,-8.6)],0,EAVE,mat="wall")
    s.prism([(-8.55,8.6),(8.55,8.6),(8.55,11.60),(-8.55,11.60)],0,EAVE,mat="wall")
    s.prism([(-5.4,11.60),(5.4,11.60),(5.4,11.95),(-5.4,11.95)],0,EAVE,mat="wall")   # N projecting centre
    s.prism([(-5.4,-11.95),(5.4,-11.95),(5.4,-11.60),(-5.4,-11.60)],0,EAVE,mat="wall") # S projecting centre
    s.box(-9.35,9.35,-11.95,11.95,EAVE-0.25,EAVE,mat="roof")  # flat roof
    # Thinned stepped west parapet: coping + raised inscribed centre panel
    s.box(-9.55,-9.22,-8.6,8.6,EAVE,11.55,"trim")
    s.box(-9.55,-9.22,-3.4,3.4,11.55,TOTAL,"trim")
    s.box(9.22,9.55,-8.6,8.6,EAVE,11.5,"trim")                 # east parapet (not stepped)
    # Two-story projecting west entrance + east mirror, quoin/column panels
    for sx in (-1,1):
        x0,x1=(9.35,10.15) if sx>0 else (-10.15,-9.35)
        s.box(x0,x1,-2.6,2.6,0,7.4,"trim")
        s.box(x0-0.1,x1+0.1,-2.85,2.85,7.4,7.85,"trim")  # dedication panel cap
        seg=((sx*10.15,-2.6),(sx*10.15,2.6)) if sx<0 else ((sx*10.15,2.6),(sx*10.15,-2.6))
        s.win(seg,0.5,2.0,0.15,2.9,"door"); s.win(seg,0.5,2.4,4.3,6.9,"rect")
        for y in (-2.35,2.35):  # engaged-column / quoin panels flanking entry
            qx0,qx1=(10.02,10.22) if sx>0 else (-10.22,-10.02)
            s.box(qx0,qx1,y-0.28,y+0.28,0.85,7.4,"wall")
            s.box(qx0-0.04,qx1+0.04,y-0.36,y+0.36,6.9,7.4,"trim")  # capital
    # Floors 1-3 paired/single windows + FOURTH-floor small window/panel row
    FLOORS=((0.95,3.05),(3.75,5.85),(6.55,8.65))
    W=((-9.35,8.6),(-9.35,-8.6)); E=((9.35,-8.6),(9.35,8.6))
    for seg in (W,E):
        for t in (0.14,0.32,0.68,0.86):
            for z0,z1 in FLOORS:
                s.win(seg,t,1.7,z0,z1,"rect")
            s.win(seg,t,1.25,9.35,10.45,"rect")  # fourth-floor paired window
    for seg in (((-8.55,11.60),(-8.55,8.6)),((-8.55,-8.6),(-8.55,-11.60)),
                ((8.55,8.6),(8.55,11.60)),((8.55,-11.60),(8.55,-8.6))):
        for z0,z1 in FLOORS:
            s.win(seg,0.5,1.3,z0,z1,"rect")   # outer single-window bays
        s.win(seg,0.5,0.95,9.35,10.45,"rect")
    # North/south: FIVE bays, centre three on the projecting centre mass,
    # carved panels above fourth-floor windows
    for sgn in (1,-1):
        for x in (-7.0,-3.5,0.0,3.5,7.0):
            y=sgn*(11.95 if abs(x)<=5.4 else 11.60)
            seg=((x-0.7,y),(x+0.7,y)) if sgn>0 else ((x+0.7,y),(x-0.7,y))
            for z0,z1 in FLOORS:
                s.win(seg,0.5,1.4,z0,z1,"rect")
            s.win(seg,0.5,1.05,9.35,10.30,"rect")  # fourth floor
            py0,py1=(y,y+0.10) if sgn>0 else (y-0.10,y)
            s.box(x-0.55,x+0.55,py0,py1,10.42,10.95,"trim")  # carved stone panel
        for x in (-5.4,-1.75,1.75,5.4):  # N/S pilasters between bays
            y=sgn*11.95; py0,py1=(y-0.06,y+0.14) if sgn>0 else (y-0.14,y+0.06)
            s.box(x-0.26,x+0.26,py0,py1,0.85,10.95,"wall")
    # Carved panels between capitals on west/east, below parapet
    for sx in (-1,1):
        for y in (-6.9,-3.45,0.0,3.45,6.9):
            x0,x1=(9.35,9.48) if sx>0 else (-9.48,-9.35)
            s.box(x0,x1,y-0.75,y+0.75,10.55,11.05,"trim")
    s.chimney(5.5,5.5,11.2,12.4,w=0.8,mat="wall")  # brick chimney
    s.steps(((-10.15,2.6),(-10.15,-2.6)),0.5,w=3.2,top=0.75,n=4)
    s.band(-9.35,9.35,-8.6,8.6,0,0.85,mat="trim",off=0.05)  # limestone foundation
    for y in (-8.6,-5.2,-1.8,1.8,5.2,8.6):                  # brick pilasters, west+east
        s.box(-9.58,-9.3,y-0.30,y+0.30,0.85,10.95,"wall")
        s.box(-9.62,-9.28,y-0.40,y+0.40,10.95,11.2,"trim")   # carved capitals
        s.box(9.3,9.58,y-0.30,y+0.30,0.85,10.95,"wall")
        s.box(9.28,9.62,y-0.40,y+0.40,10.95,11.2,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'none',
                "heldReason":'held pending re-judge after stage-5 fourth-floor/N-S five-bay fix; stage-3 mean 3.40'}))
