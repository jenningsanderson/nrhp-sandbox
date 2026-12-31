#!/usr/bin/env python3
"""Price Municipal Building (200 East and Main St., Price).
Evidence: Two-story flat-roofed irregular roughly-rectangular WPA municipal building, concrete + light brick, city offices, auditorium/gymnasium (now museum), fire-station garage NE corner, entrances north (Main) and west (200 East foyer). Photos pp.1-4 viewed: flat parapet, regular punched windows, projecting entrance bay, flagpole.
MATCH: Top candidate point-in score 90, named 'Prehistoric Museum' (gym/museum wing), 1741 m2; adjacent c5f7d4ad 'Price City Hall' (1200 m2, score 53) tiles with it as one complex. Modelled footprint is the matched GERS only; identity held as complex-part.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002652"; NAME='Price Municipal Building'; GERS="f50ae014-ef5e-4fe4-a955-b4f7cb74265b"
ANG=0; EAVE=8.2; TOTAL=8.6
WALL=[0.78, 0.62, 0.45, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.80805445555556, 39.60013068888889)
FOOTPRINTS=[
 {'gersId': 'f50ae014-ef5e-4fe4-a955-b4f7cb74265b', 'version': 4, 'outline': [[-110.8080666, 39.6002509], [-110.8085653, 39.6002523], [-110.8085661, 39.6000797], [-110.8080907, 39.6000784], [-110.8080909, 39.6000339], [-110.8080319, 39.6000357], [-110.807506, 39.6000327], [-110.8075058, 39.6002055], [-110.8080668, 39.6002071], [-110.8080666, 39.6002509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000005bfff85cb7b35bc081728005d5cc43408c0bac88bfb35bc0a5ec3e11d5cc4340df09078cbfb35bc02b3f5f69cfcc4340e92c0ec2b7b35bc09c84775ecfcc43407eece4c2b7b35bc0e47e2ce9cdcc4340fc276ecbb6b35bc05bf745f8cdcc4340b954a52daeb35bc0ea831bdfcdcc43402495ce2caeb35bc08eb0a888d3cc4340f0becf5db7b35bc0dba91496d3cc43405bfff85cb7b35bc081728005d5cc4340",-110.80805445555556,39.60013068888889)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5 fix: walls to full matched L footprint at two-story height,
    # flat roof cap inside parapet (no cantilever slab over partial volume).
    # Footprint: west block x -43.9..-1.0/y -5.8..13.4 + east block
    # x -3.1..47.1/y -10.8..8.4 (complex-part identity remains held).
    s.prism([(x,y) for x,y in PTS],0,8.2,cap='roof')
    s.walls(-43.9,-1.0,-5.8,13.4,8.2,8.65,mat='wall')  # west parapet
    s.walls(-3.1,47.1,-10.8,8.4,8.2,8.65,mat='wall')  # east parapet
    s.band(-43.9,-1.0,-5.8,13.4,7.7,8.2,mat='trim',off=0.1)
    s.band(-3.1,47.1,-10.8,8.4,7.7,8.2,mat='trim',off=0.1)
    s.band(-43.9,-1.0,-5.8,13.4,3.9,4.25,mat='trim',off=0.07)
    s.band(-3.1,47.1,-10.8,8.4,3.9,4.25,mat='trim',off=0.07)
    # projecting entrance bays: north Main + west 200 East foyer
    s.box(-26,-19,13.4,14.6,0,8.2,mat='wall')
    s.box(-26.3,-18.7,13.4,14.9,8.2,8.7,mat='trim')
    s.box(-45.1,-43.9,0.5,7.5,0,8.2,mat='wall')
    s.box(-45.4,-43.9,0.2,7.8,8.2,8.7,mat='trim')
    W((-26,14.6),(-19,14.6),[0.5],2.4,0.15,3.6,'door')
    W((-45.1,0.5),(-45.1,7.5),[0.5],2.2,0.15,3.6,'door')
    W((-26,14.6),(-19,14.6),[0.22,0.78],1.3,4.8,7.2)
    W((-45.1,0.5),(-45.1,7.5),[0.2,0.8],1.2,4.8,7.2)
    # regular punched windows, two floors, all elevations
    for t in (0.06,0.16,0.26,0.62,0.72,0.82,0.93):
     W((-43.9,13.4),(-1.0,13.4),[t],1.3,1.4,3.5); W((-43.9,13.4),(-1.0,13.4),[t],1.3,4.8,7.2)
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
     W((-3.1,-10.8),(47.1,-10.8),[t],1.3,1.4,3.5); W((-3.1,-10.8),(47.1,-10.8),[t],1.3,4.8,7.2)
     W((-1.0,8.4),(47.1,8.4),[t],1.3,1.4,3.5); W((-1.0,8.4),(47.1,8.4),[t],1.3,4.8,7.2)
    for t in (0.15,0.38,0.62,0.85):
     W((-43.9,-5.8),(-43.9,13.4),[t],1.3,1.4,3.5); W((-43.9,-5.8),(-43.9,13.4),[t],1.3,4.8,7.2)
     W((47.1,-10.8),(47.1,8.4),[t],1.3,4.8,7.2)
    # fire-station garage, NE/east end ground floor
    W((47.1,-10.8),(47.1,8.4),[0.32],4.2,0.1,3.9,'door')
    W((47.1,-10.8),(47.1,8.4),[0.68],4.2,0.1,3.9,'door')
    s.box(46.9,47.35,-6.5,3.5,3.9,4.25,mat='trim')
    s.cyl(-22.5,16.2,0.07,0,11.5,mat='roof',seg=6)  # flagpole
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 8.2/total 8.6 m, two tall stories from photos; Overture height 5.44 m rejected as ML underestimate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
