#!/usr/bin/env python3
"""Golden, Frank, Block (Brougher and Main Sts., Tonopah).
Evidence: 1902 two-story stone commercial 30 ft wide x 100 ft deep at Main/Brougher corner, splayed corner first-floor entry, independent window/door openings both levels, plate-glass storefront modifications on Main, originally flat parapet with two cut-stone band courses (removed 1912 when lodge raised roof/parapet), concrete lintels/sills, fireproof steel shutters, first concrete sidewalk in Tonopah (1903 photo viewed; modelled with raised parapet, bands retained as evidence of original).
MATCH: REASSIGNED by exact size: Belvada Hotel e2795199 31.7x16.7 m/532 m2 is the neighbouring hotel block, rejected; chosen 4b9b0b6a 30.6x10.1 m vs documented 30.5x9.1 m, 24.1 m assumptive, flagged.
Frame u at -162.29 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -12.34..17.38 m, V -5.47..4.32 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003231"; NAME='Golden, Frank, Block'; GERS="4b9b0b6a-7757-4227-9d74-35ad1730b5d1"
ANG=-162.29; EAVE=7.6; TOTAL=8.3
U0,U1,V0,V1=-12.34,17.38,-5.47,4.32
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.74, 0.7, 0.62, 1]; TEXTURE="stone"
ANCHOR=(-117.2313032, 38.0681359)
FOOTPRINTS=[
 {'gersId': '4b9b0b6a-7757-4227-9d74-35ad1730b5d1', 'version': 2, 'outline': [[-117.231185, 38.0682194], [-117.2315176, 38.0681352], [-117.2314821, 38.0680484], [-117.2311746, 38.0681262], [-117.2311567, 38.0681503], [-117.231185, 38.0682194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000d9942bbccb4e5dc0f3f9cd69bb084340b31c322fd14e5dc06cda7ba7b808434000474c9ad04e5dc0c7455acfb50843409eaa8c90cb4e5dc01980fc5bb808434015b07845cb4e5dc036db2626b9084340d9942bbccb4e5dc0f3f9cd69bb084340",-117.2313032,38.0681359)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,7.6)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,7.35,7.6,mat='roof')
    s.band(U0,U1,V0,V1,7.05,7.6,mat='wall',off=0.05)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,0.9,3.4); W(((U1,V1),(U0,V1)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,0.9,3.4)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,0.9,3.4); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,0.9,3.4)
    W(((U0,V0),(U1,V0)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,4.4,6.7); W(((U1,V1),(U0,V1)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,4.4,6.7)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,4.4,6.7); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,4.4,6.7)
    W(((U0,V0),(U1,V0)),[0.16,0.38,0.62,0.84],2.4,0.5,3.5)
    W(((U1,V0),(U1,V1)),[0.5],1.6,0.05,2.9,'door')  # splayed corner entry approximated at end bay
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.85,4.1,mat='trim',off=0.08); s.band(U0,U1,V0,V1,7.0,7.6,mat='trim',off=0.10)

    # stage 5 fix: splayed corner entry, projecting band courses, raised parapet,
    # dark independent openings, steel shutters
    s.prism([(U1-2.6,V0-0.06),(U1+0.06,V0+2.6),(U1+0.06,V0-0.06)],0,3.9,mat='wall')
    s.win(((U1-2.6,V0),(U1,V0+2.6)),0.5,1.8,0.05,3.1,'door')
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.20); s.band(U0,U1,V0,V1,6.95,7.25,mat='trim',off=0.20)
    s.band(U0,U1,V0,V1,7.6,8.3,mat='wall',off=0.14); s.band(U0,U1,V0,V1,8.12,8.3,mat='trim',off=0.22)
    for _t in [0.16,0.38,0.62,0.84]: s.win(((U0,V0),(U1,V0)),_t,2.45,0.5,3.5,mat='roof')
    for _seg in [((U0,V0),(U1,V0)),((U1,V1),(U0,V1))]:
        for _t in [0.143,0.286,0.429,0.571,0.714,0.857]: s.win(_seg,_t,1.02,4.4,6.7,mat='roof')
    for _i in range(6):
        _u=U0+(U1-U0)*[0.143,0.286,0.429,0.571,0.714,0.857][_i]
        s.box(_u-0.95,_u-0.62,V0-0.10,V0,4.4,6.7,mat='accent'); s.box(_u+0.62,_u+0.95,V0-0.10,V0,4.4,6.7,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story stone block; parapet height inferred from 1903 photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
