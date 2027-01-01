#!/usr/bin/env python3
"""Northern Pacific Passenger Depot (88003012), Off 1st St. Southwest, Wadena, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1915 one-story brick depot 25x93ft, hipped asphalt roof, granite foundation/beltcourse at sills, four-bay central area projecting wider than side sections, 1/1 sash with transoms, panel/baggage doors N+S, large end windows, six-light shed dormers N+S, brick chimney mid south roof pitch, quoin-like corner brickwork. Photos pp.1,3,5 viewed.
MATCH: score 34.9, dist 5.1m, area 390.0m2, margin 31.5 over 100.6m2 neighbour; footprint 32.6m long with central projection matches 93ft depot plan (footprint wider than 25ft nominal: central projection to 15.2m, flagged). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -24.4deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88003012"; NAME='Northern Pacific Passenger Depot'; GERS="0f77cbaf-a160-4f0b-a213-0ddb36047630"
ANG=-24.4; EAVE=3.8; TOTAL=7.4
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.13804204,46.44207482)
FOOTPRINTS=[
 {'gersId': '0f77cbaf-a160-4f0b-a213-0ddb36047630', 'version': 1, 'outline': [[-95.1382019, 46.4421776], [-95.1382591, 46.4420993], [-95.1381651, 46.4420667], [-95.1381795, 46.442047], [-95.1380017, 46.4419853], [-95.1379845, 46.4420088], [-95.1378813, 46.441973], [-95.1378245, 46.4420507], [-95.1379211, 46.4420843], [-95.1379081, 46.4421021], [-95.1380811, 46.4421621], [-95.1380966, 46.442141], [-95.1382019, 46.4421776]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000af2fc84cd8c857c00b838d4699384740f637b23cd9c857c0d18ab9b596384740b57c6eb2d7c857c0489341a495384740925ed4eed7c857c0c02500ff94384740b7121505d5c857c008686cf992384740b7b6f0bcd4c857c0a9458ebe93384740b88e160cd3c857c0855b3e92923847409a05da1dd2c857c043d6091e953847406a7b05b3d3c857c09b49e53796384740a0d67e7cd3c857c0187f36cd96384740862c1c52d6c857c0ed8387c498384740152c1f93d6c857c0419c871398384740af2fc84cd8c857c00b838d4699384740",-95.13804204,46.44207482)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: long main block + wider central projection, hipped roof
    s.walls(-16.3,16.3,-4.7,4.9,0,EAVE); s.walls(-8.3,8.1,-7.7,7.5,0,EAVE)
    s.roof_hip(-16.3,16.3,-7.7,7.5,EAVE,TOTAL,7.0,over=0.55)
    # STAGE2
    S=((-16.3,-4.7),(16.3,-4.7)); N=((16.3,4.9),(-16.3,4.9))
    Sc=((-8.3,-7.7),(8.1,-7.7)); Nc=((8.1,7.5),(-8.3,7.5))
    E=((16.3,-4.7),(16.3,4.9)); W=((-16.3,4.9),(-16.3,-4.7))
    for t in (0.38,0.62): s.win(Sc,t,1.0,1.1,3.1)
    s.win(Sc,0.18,1.1,0.15,3.0,'door'); s.win(Sc,0.84,1.1,0.15,3.0,'door')
    for t in (0.78,0.86,0.94): s.win(S,t,1.0,1.1,3.1)
    s.win(S,0.10,1.6,0.15,3.0,'door'); s.win(S,0.20,1.0,1.1,3.1)
    for t in (0.08,0.30,0.55,0.78): s.win(N,t,1.0,1.1,3.1)
    s.win(N,0.42,1.1,0.15,3.0,'door'); s.win(N,0.92,1.6,0.15,3.0,'door')
    for t in (0.25,0.5,0.75): s.win(Nc,t,1.0,1.1,3.1)
    s.win(E,0.5,1.6,1.0,3.2); s.win(W,0.5,1.6,1.0,3.2)
    # STAGE3
    s.band(-16.3,16.3,-4.7,4.9,0.95,1.12,mat='trim',off=0.07)  # granite beltcourse
    s.band(-8.3,8.1,-7.7,7.5,0.95,1.12,mat='trim',off=0.07)
    s.dormer(0,-5.6,'S',4.7,w=2.6,h=1.0,depth=1.6)
    s.dormer(0,5.6,'N',4.7,w=2.6,h=1.0,depth=1.6)
    s.chimney(0,-2.2,5.2,8.0,0.8)
    for u,v in ((-16.3,-4.7),(16.3,-4.7),(-16.3,4.9),(16.3,4.9)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,1.12,EAVE,mat='wall')  # corner quoining mass
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
