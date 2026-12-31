#!/usr/bin/env python3
"""Smelter Machine Shop (86002154), 360 S. Sixth St., Cottonwood.
Evidence: 1917 Smelter Machine Shop, industrial 1.5 stories 70x35ft form, monitor roof tin sheathing, projecting eaves, patterned brick, 1/1 double-hung concrete lintel/sill, off-center wood entry, 6 metal sliding doors on sides, tin canopy over office entrance, faded UVX emblem/name. West 3/4 photo viewed showing monitor clerestory + sliding doors.
MATCH: score36.9 dist3.1m margin10.3, 570m2. identity confident-ish: score36.9 dist3.1m; footprint larger than 70x35ft form (later/merged industrial mass). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.6deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="86002154"; NAME="Smelter Machine Shop"; GERS="3bef767f-a8fc-4ec2-9a21-79648ba8c5f7"
ANG=0.6; EAVE=5.4; TOTAL=8.5
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-112.0236382,34.7332495)
FOOTPRINTS=[{'gersId': '3bef767f-a8fc-4ec2-9a21-79648ba8c5f7', 'version': 2, 'outline': [[-112.0234751, 34.7331946], [-112.0234818, 34.7333335], [-112.0238815, 34.7333335], [-112.0238775, 34.7331913], [-112.0234751, 34.7331946]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004db1b49d80015cc0494d1652d95d414047c3ceb980015cc0d6c743dfdd5d4140af5e454687015cc0d6c743dfdd5d41400e677e3587015cc01a9b6736d95d41404db1b49d80015cc0494d1652d95d4140",-112.0236382,34.7332495)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: documented 70x35ft (21.3x10.7m) shop centred in merged
    # footprint; monitor-roof silhouette, sliding doors, tin canopy retained.
    # main u -14.3..7.0, v -3.7..7.0 (centre -3.65,1.65)
    s.walls(-14.3,7.0,-3.7,7.0,0,EAVE); s.roof_gable(-14.3,7.0,-3.7,7.0,EAVE,7.1,axis='u',over=0.4)
    s.walls(-11.9,4.6,-0.35,3.65,5.75,7.9); s.roof_gable(-11.9,4.6,-0.35,3.65,7.9,8.5,axis='u',over=0.3)
    s.box(-14.0,-11.0,-5.6,-3.7,3.1,3.35,mat='roof')  # tin canopy, office entry
    for u in (-13.7,-11.3): s.column(u,-5.4,0,3.1,0.1,mat='accent')
    S=((7.0,-3.7),(-14.3,-3.7)); N=((-14.3,7.0),(7.0,7.0)); Wd=((-14.3,7.0),(-14.3,-3.7)); E=((7.0,-3.7),(7.0,7.0))
    W_(S,0.94,1.2,0.15,2.8,'door')  # off-centre office entry, west end
    for t in (0.22,0.5,0.78):
        W_(S,t,3.0,0.15,3.6,'door'); W_(N,t,3.0,0.15,3.6,'door')  # six sliding doors
        s.box(-14.3+21.3*t-1.7,-14.3+21.3*t+1.7,-3.95,-3.68,3.65,3.9,mat='trim')
    for t in (0.08,0.36,0.64,0.9): W_(S,t,1.0,1.5,3.4); W_(N,t,1.0,1.5,3.4)
    for t in (0.3,0.7): W_(Wd,t,1.0,1.5,3.4); W_(E,t,1.0,1.5,3.4)
    for seg in (((4.6,-0.35),(-11.9,-0.35)),((-11.9,3.65),(4.6,3.65))):
     for t in (0.1,0.26,0.42,0.58,0.74,0.9): W_(seg,t,1.25,6.15,7.65)
    s.box(-8.5,1.5,-3.92,-3.68,4.05,4.95,mat='accent')  # faded UVX emblem/name band
    s.band(-14.3,7.0,-3.7,7.0,5.05,5.4,mat='trim',off=0.08)
    s.band(-11.9,4.6,-0.35,3.65,7.65,7.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.5m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
