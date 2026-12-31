#!/usr/bin/env python3
"""Perley Block (100007221), Enosburg Falls, Franklin County, VT.
Evidence: Substitute Wikipedia/nomination summary: 1908 Renaissance Revival commercial block, 2.5-story masonry/steel frame, brick exterior.
Evidence: Second story sash groups between banded pilasters under rounded blind arches; c.1960 Modernist ground floor with banded aluminium siding and display windows.
Evidence: Two recessed commercial entries; NPS Text/Photos placeholders.
Match: confident: point-in footprint at 366 Main St. Chosen 35be9d59-3c57-4339-95b6-b7a545adb4c0 score 90.0 dist 0.0m.
Footprint problem: merged L footprint likely includes rear/adjacent volumes; main block + rear mass modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -19.8 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.20 HELD): banded pilasters and blind arches over second-story sash groups, Modernist banded-aluminium ground floor with display glass and recessed entries."""
import sys
from pathlib import Path
REF="100007221"; NAME='Perley Block'; GERS="35be9d59-3c57-4339-95b6-b7a545adb4c0"
ANG=-19.8; EAVE=10.2; TOTAL=12.0
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-72.8044315625, 44.9076635875)
FOOTPRINTS=[
 {'gersId': '35be9d59-3c57-4339-95b6-b7a545adb4c0', 'version': 1, 'outline': [[-72.8046525, 44.9078492], [-72.8047536, 44.9076513], [-72.804472, 44.9075791], [-72.8044418, 44.9076381], [-72.8043533, 44.9076155], [-72.8043434, 44.9076349], [-72.8042485, 44.9076106], [-72.8041874, 44.90773], [-72.8046525, 44.9078492]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004209336d7f3352c092d90f6734744640a6553e15813352c000d6f4ea2d7446400ea320787c3352c03d844c8d2b74464044a275f97b3352c0420d3a7c2d744640807b43867a3352c0ddeba4be2c7446403870bd5c7a3352c0a71a62612d744640da56b3ce783352c060408a952c744640bdb66dce773352c08ecc237f307446404209336d7f3352c092d90f6734744640",-72.8044315625,44.9076635875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-23.4,0.2,-9.9,13.4,0,10.2)
    s.box(-23.4,0.2,-9.9,13.4,10.2,10.7,mat='roof')
    s.walls(0.2,15.6,-2.9,13.4,0,7.0)
    s.box(0.2,15.6,-2.9,13.4,7.0,7.5,mat='roof')
    W(((-23.4,-9.9),(0.2,-9.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.1,4.6,7.4,'arch')
    W(((0.2,13.4),(-23.4,13.4)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.1,4.6,7.4,'arch')
    W(((-23.4,13.4),(-23.4,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,4.6,7.4,'arch')
    W(((0.2,-9.9),(0.2,13.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,4.6,7.4,'arch')
    W(((-23.4,-9.9),(0.2,-9.9)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.1,8.0,10.0,'arch')
    W(((0.2,13.4),(-23.4,13.4)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.1,8.0,10.0,'arch')
    W(((-23.4,13.4),(-23.4,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,8.0,10.0,'arch')
    W(((0.2,-9.9),(0.2,13.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,8.0,10.0,'arch')
    W(((0.2,-2.9),(15.6,-2.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,1.0,3.4,'arch')
    W(((15.6,13.4),(0.2,13.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,1.0,3.4,'arch')
    W(((0.2,13.4),(0.2,-2.9)),[0.125, 0.375, 0.625, 0.875],1.1,1.0,3.4,'arch')
    W(((15.6,-2.9),(15.6,13.4)),[0.125, 0.375, 0.625, 0.875],1.1,1.0,3.4,'arch')
    W(((0.2,-2.9),(15.6,-2.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,4.4,6.7,'arch')
    W(((15.6,13.4),(0.2,13.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.1,4.4,6.7,'arch')
    W(((0.2,13.4),(0.2,-2.9)),[0.125, 0.375, 0.625, 0.875],1.1,4.4,6.7,'arch')
    W(((15.6,-2.9),(15.6,13.4)),[0.125, 0.375, 0.625, 0.875],1.1,4.4,6.7,'arch')
    s.win(((-23.4,-9.9),(0.2,-9.9)),0.35,1.25,0.25,2.85,'door')
    # c.1960 Modernist ground floor: display glass, recessed entries, aluminium banding
    for t in (0.14,0.38,0.62,0.86): s.win(((-23.4,-9.9),(0.2,-9.9)),t,3.6,0.45,3.75)
    for t in (0.26,0.74): s.win(((-23.4,-9.9),(0.2,-9.9)),t,1.7,0.2,3.75,'door')
    for h in (0.55,1.35,2.15,2.95): s.box(-23.4,0.2,-10.06,-9.86,h,h+0.16,mat='trim')  # banded aluminium siding
    s.band(-23.4,0.2,-9.9,13.4,4.05,4.5,mat='trim',off=0.1)
    s.band(-23.4,0.2,-9.9,13.4,9.75,10.3,mat='trim',off=0.12); s.chimney(-18,8,10.5,12.0,w=0.8,mat='wall')
    for i in range(9):  # banded pilasters between sash groups, front
        u=-23.4+i*2.95
        s.box(u-0.34,u+0.34,-10.14,-9.82,4.5,10.2,mat='trim')
        for h in (5.6,7.0,8.4): s.box(u-0.42,u+0.42,-10.18,-9.8,h,h+0.22,mat='wall')
    for i in range(8):  # rounded blind arches over sash groups
        u=-21.92+i*2.95; s.win(((u-1.3,-10.02),(u+1.3,-10.02)),0.5,2.35,8.15,10.05,'arch',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2m/flat 10.7m; Overture height 11.0m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
