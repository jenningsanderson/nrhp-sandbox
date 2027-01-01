#!/usr/bin/env python3
"""Quitman County Jail (81000200), Main St., Georgetown, Georgia.
Evidence: 1891 Quitman County Jail, Georgetown: two-story brick (common bond) square-plan jail, no visible foundation, brick water table, east front facade with three off-centre first-floor openings (taller arched-lintel door to misdemeanor cell/stair, arched window, arched door to jailer's office), stringcourse between floors, centrally positioned second-floor four-over-four arched window flanked by inset brick panels with corbelled tops, brick frieze + wood cornice, standing-seam copper hip roof, octagonal wooden cupola with conical metal roof and weathervane, two interior chimney stacks with corbelled caps, all windows barred. Photos 1-2 viewed (east front, NW rear).
MATCH (stage-5 re-root, judge identity finding): previous NW footprint
3e1cf3fd REJECTED - 95000718 Section 7 places the Old Jail northeast of the
courthouse. Re-rooted to NE candidate 665d0a2c (376.9 m2 merged Overture
outline, immediately north of courthouse, east face aligned with courthouse
east/Main St frontage). The outline is one-of-several/merged: only its
southern, east-front square-plan subset is modelled as the jail (10.8x8.8 m,
east face on the outline east face), with the documented small 1995 rear
(west) brick office addition as a low mass in the outline's west strip; the
northern merged neighbour in the outline is NOT modelled. Identity confidence
moderate (direction + frontage + square plan converge; merged outline).
Anchor = merged-outline ring vertex-mean (-85.10918328, 31.88611044), inside the southern subset, never the NRHP point.
Frame: u at 0 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="81000200"; NAME='Quitman County Jail'; GERS="665d0a2c-7ef8-44f1-8ece-26df783092a2"
ANG=0; EAVE=6.6; TOTAL=10.4
WALL=[0.54, 0.3, 0.23, 1]; ROOF=[0.42, 0.52, 0.47, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-85.10918328,31.88611044)
FOOTPRINTS=[
 {'gersId': '665d0a2c-7ef8-44f1-8ece-26df783092a2', 'version': 4, 'outline': [[-85.1091633, 31.8861869], [-85.1091612, 31.8862591], [-85.1092627, 31.8862613], [-85.1092712, 31.8859788], [-85.1092276, 31.8859778], [-85.1092278, 31.8859719], [-85.1091287, 31.8859697], [-85.109124, 31.8861251], [-85.1091669, 31.886126], [-85.1091664, 31.8861412], [-85.1091505, 31.8861409], [-85.1091491, 31.8861866], [-85.1091633, 31.8861869]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001adb1088fc4655c0c4a40925dde23f407fff417ffc4655c04b485ae0e1e23f400dcbfa28fe4655c0e0354305e2e23f404299a14cfe4655c007f3b281cfe23f408474c295fd4655c066fbeb70cfe23f4019349996fd4655c0ccacef0dcfe23f408563f1f6fb4655c037bf06e9cee23f405bcd3ae3fb4655c02caa3418d9e23f4091532a97fc4655c0a3224e27d9e23f409d741195fc4655c061a35126dae23f40e4f56052fc4655c0e4254921dae23f40d2b8814cfc4655c047270120dde23f401adb1088fc4655c0c4a40925dde23f40",-85.10918328,31.88611044)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 re-root: jail = southern east-front subset of merged NE outline.
    # Local frame at merged-outline vertex-mean: outline east face u=+5.6,
    # southern block v=-15.6..+1.7; jail mass u -5.2..5.6, v -14.2..-5.4.
    s.walls(-5.2,5.6,-14.2,-5.4,0,6.6)
    s.roof_hip(-5.2,5.6,-14.2,-5.4,6.6,8.3,3.4,over=0.4)  # shallower hip (judge)
    s.cyl(0.2,-9.8,0.8,8.15,9.0,mat='trim',seg=8)  # small octagonal cupola (judge: was oversized)
    s.cone(0.2,-9.8,1.0,9.0,9.9,mat='roof',seg=8)
    # documented small 1995 rear (west) brick office addition, low mass in west strip
    s.walls(-8.3,-5.2,-13.5,-6.5,0,3.2); s.box(-8.45,-5.05,-13.65,-6.35,3.2,3.45,mat='roof')
    # Stage 2: openings/features
    E=((5.6,-5.4),(5.6,-14.2)); W=((-5.2,-14.2),(-5.2,-5.4))
    N=((-5.2,-5.4),(5.6,-5.4)); S=((5.6,-14.2),(-5.2,-14.2))
    # east front: south tall door, centre window, north door (left-to-right facing facade)
    s.win(E,0.78,1.15,0.15,3.1,'door'); s.win(E,0.52,1.0,1.1,3.0,'arch')
    s.win(E,0.26,1.15,0.15,2.85,'door')
    s.win(E,0.5,1.05,4.15,6.05,'arch')
    for seg in (N,S):
        for t in (0.3,0.65): s.win(seg,t,0.95,1.1,3.0,'arch'); s.win(seg,t,0.95,4.15,6.0,'arch')
    for t in (0.35,0.65): s.win(W,t,0.95,4.15,6.0,'arch')
    # Stage 3: materials/refinement
    s.band(-5.2,5.6,-14.2,-5.4,3.55,3.85,mat='trim',off=0.08)  # stringcourse
    s.band(-5.2,5.6,-14.2,-5.4,6.25,6.6,mat='trim',off=0.1)  # frieze/cornice
    s.band(-5.2,5.6,-14.2,-5.4,0,0.55,mat='wall',off=0.09)  # water table
    for v in (-12.7,-7.1): s.box(5.6,5.72,v-0.85,v+0.85,3.95,6.15,mat='wall')  # inset panels
    s.chimney(-2.85,-9.8,7.4,9.2,0.65); s.chimney(3.15,-9.8,7.4,9.2,0.65)
    # barred windows: vertical bars on east + side upper openings (all windows barred)
    for v,z0,z1 in ((-9.98,1.15,2.95),(-9.8,4.2,6.0)):
        for dv in (-0.28,0,0.28): s.box(5.6,5.66,v+dv-0.03,v+dv+0.03,z0,z1,mat='accent')
    for u in (-1.96,1.82):
        for du in (-0.26,0,0.26):
            s.box(u+du-0.03,u+du+0.03,-5.4,-5.34,4.2,5.95,mat='accent')
            s.box(u+du-0.03,u+du+0.03,-14.26,-14.2,4.2,5.95,mat='accent')
    s.column(0.2,-9.8,9.9,10.4,0.035,mat='accent')  # weathervane rod
    s.box(-0.2,0.6,-9.83,-9.77,10.15,10.32,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m / total 10.4 m incl. small cupola+weathervane from two-story form + photo proportion; merged NE outline has no Overture height.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
