#!/usr/bin/env python3
"""Hitchcock, Rev. George B., House, 63788 567th Lane Lewis (77000500).
Section 7 read: 1856 two-story rectangular locally-quarried reddish-brown sandstone, random ashlar rough-dressed blocks, limestone rubble foundation, vernacular Federal; front (south) symmetrical three-bay, central entry flanked by single windows first floor, three across second; rear (north) central door closely flanked by two windows first, one second left of center; east/west two symmetrically placed windows each floor, basement entry just off-center east cut into slope with concrete/sandstone sidewalls and double doors; 2/2 double-hung windows, front door sidelights + five-pane transom, cantilevered porch hood early-20th-c., dressed sandstone lintels/sills, hip roof wood shingles. Photos viewed (south/east stone elevations, hood). Named candidate 'Hitchcock House' 134 m2 fits plan.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ccba24c1-abdf-4654-af79-15c4c20db345', 'version': 2, 'outline': [[-95.10342, 41.303296], [-95.1035837, 41.3032973], [-95.103585, 41.3032093], [-95.1034213, 41.303208], [-95.10342, 41.303296]]},
]
import sys
from pathlib import Path
REF="77000500"; NAME="Hitchcock, Rev. George B., House"; GERS="ccba24c1-abdf-4654-af79-15c4c20db345"
EAVE=7.0; TOTAL=9.6
WALL=[0.52, 0.36, 0.27, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.3, 0.34, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-95.10350250, 41.30325265)
WKB="010300000001000000050000002670eb6e9ec657c0fa804067d2a6444084f9861da1c657c0883b2872d2a64440cbd6fa22a1c657c0e9abf58fcfa644406d4d5f749ec657c05af10d85cfa644402670eb6e9ec657c0fa804067d2a64440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.walls(-6.85,6.85,-4.9,4.9,0,7.0)  # two-story stone rectangle
    s.roof_hip(-6.85,6.85,-4.9,4.9,7.0,9.6,3.4,over=0.45)  # wood-shingle hip roof
    s.box(-7.0,7.0,-5.05,5.05,0,0.7,mat="trim")  # limestone rubble foundation
    S=((-6.85,-4.9),(6.85,-4.9)); N=((6.85,4.9),(-6.85,4.9)); E=((6.85,-4.9),(6.85,4.9)); W=((-6.85,4.9),(-6.85,-4.9))
    s.win(S,0.5,1.5,0.25,2.9,kind="door")  # central south entry, sidelights/transom
    for t in (0.18,0.5,0.82): s.win(S,t,1.0,4.1,6.3)
    for t in (0.18,0.82): s.win(S,t,1.0,1.1,3.1)
    s.win(N,0.5,1.2,0.25,2.7,kind="door")
    for t in (0.36,0.64): s.win(N,t,0.95,1.1,3.1)
    s.win(N,0.38,0.95,4.1,6.3)  # single north second-floor window left of center
    for seg in (E,W):
        for t in (0.28,0.72): s.win(seg,t,0.95,1.1,3.1); s.win(seg,t,0.95,4.1,6.3)
    s.win(E,0.5,1.5,0.05,1.15,kind="door")  # east basement entry, double doors
    s.box(-1.35,1.35,-6.15,-4.9,3.05,3.3,mat="roof")  # cantilevered porch hood over front door
    for u in (-1.15,1.15): s.box(u-0.08,u+0.08,-5.6,-4.9,2.55,3.05,mat="trim")  # hood brackets
    s.band(-6.85,6.85,-4.9,4.9,6.72,7.02,off=0.12)  # eaves course
    s.box(5.6,7.6,-0.95,0.95,0,0.35,mat="trim")  # basement-entry sidewalls/steps, east
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-independent-judge", "footprint_problem": "none"}))
