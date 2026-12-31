#!/usr/bin/env python3
"""Campbell and Kelly Building (Corona and Main Sts., Tonopah).
Evidence: ca.1912 single-story tall commercial, 42 ft facade x 58 ft deep, metal siding pressed rusticated stone on north/west front, corrugated elsewhere, flat roof sloping to rear, simple metal cornice with end consoles, three similar storefront bays with wood framing, doors, display windows, panels, transoms.
MATCH: REASSIGNED by name+size: nearest 3a470f1d (59 m2) far too small; chosen named Campbell & Kelly, Inc. 8492e10b, sides ~17x13.6 m vs documented 17.7x12.8 m, 77.8 m from NRHP point (point error flagged).
Frame u at -161.03 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.42..7.46 m, V -7.92..5.28 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82000614"; NAME='Campbell and Kelly Building'; GERS="8492e10b-cbfa-493f-b9dd-f97d041397ab"
ANG=-161.03; EAVE=5.2; TOTAL=5.7
U0,U1,V0,V1=-10.42,7.46,-7.92,5.28
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="metal"
ANCHOR=(-117.23159126, 38.070198)
FOOTPRINTS=[
 {'gersId': '8492e10b-cbfa-493f-b9dd-f97d041397ab', 'version': 1, 'outline': [[-117.2316368, 38.0701335], [-117.2314552, 38.0701831], [-117.2315064, 38.0702992], [-117.2317045, 38.0702452], [-117.2316534, 38.070129], [-117.2316368, 38.0701335]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000035232823d34e5dc0506d7022fa0843404e9f7829d04e5dc0af9d83c2fb08434024343800d14e5dc0ad776e90ff08434082751c3fd44e5dc0ba5972cbfd0843407640c868d34e5dc027c0b0fcf908434035232823d34e5dc0506d7022fa084340",-117.23159126,38.070198)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,5.2)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,4.95,5.2,mat='roof')
    s.band(U0,U1,V0,V1,4.65,5.2,mat='wall',off=0.05)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.25, 0.5, 0.75],1.0,0.7,3.9); W(((U1,V1),(U0,V1)),[0.25, 0.5, 0.75],1.0,0.7,3.9)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,0.7,3.9); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,0.7,3.9)
    W(((U0,V0),(U1,V0)),[0.18,0.5,0.82],2.6,0.5,3.9)
    W(((U0,V0),(U1,V0)),[0.18,0.5,0.82],1.0,0.05,2.6,'door')
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,4.75,5.2,mat='trim',off=0.12)  # metal cornice
    s.box(U0-0.2,U0+0.35,V0-0.2,V0+0.35,4.2,5.2,mat='trim'); s.box(U1-0.35,U1+0.2,V0-0.2,V0+0.35,4.2,5.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tall single story; eave inferred from storefront+transom+cornice proportions.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
