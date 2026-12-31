#!/usr/bin/env python3
"""Brimhall, Norman, House (04000137), 210 S. Main St., Taylor.
Evidence: 1.5-story Gothic-influenced stone house, gable-front-and-wing, 37x32ft + c.1915 rear addition, coursed ashlar gray/red sandstone, 12/12 gable roof galvanized panels, six gabled wall dormers, segmental-arched front window hood, front porch. Photo 1 viewed.
MATCH: score32.7 dist7.3m area120.8, nearest <=25m on Main St, assumptive; 10.4x12.2m fits 37x32ft+addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.4m at 0deg, v depth 12.2m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="04000137"; NAME="Brimhall, Norman, House"; GERS="7108a805-c024-4e4a-a0d3-79ba97b1a1d8"
ANG=0; EAVE=6.4; TOTAL=9.0; W=10.4; D=12.2
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-110.0914443,34.4616494)
FOOTPRINTS=[{'gersId': '7108a805-c024-4e4a-a0d3-79ba97b1a1d8', 'version': 1, 'outline': [[-110.0913879, 34.4615962], [-110.0913908, 34.4617045], [-110.0915007, 34.4617026], [-110.0914978, 34.4615943], [-110.0913879, 34.4615962]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000270a24cd9855bc09c7a9395153b4140f049cc58d9855bc041f50f22193b4140e983c025db855bc035bd1f12193b4140fba99619db855bc09042a385153b41400270a24cd9855bc09c7a9395153b4140",-110.0914443,34.4616494)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: gable-front-and-wing - two distinct front (west) gables
    # over south/north wings, lower rear addition, six flush wall dormers.
    s.walls(-W2,W2-2.0,-D2,D2,0,EAVE)                       # main wings
    s.roof_gable(-W2,W2-2.0,-D2,0.35,EAVE,TOTAL,axis='u',over=0.35)   # south wing
    s.roof_gable(-W2,W2-2.0,-0.35,D2,EAVE,TOTAL,axis='u',over=0.35)   # north wing
    s.walls(W2-2.0,W2,-D2+2.0,D2-2.0,0,3.4)                 # rear addition
    s.roof_gable(W2-2.0,W2,-D2+2.0,D2-2.0,3.4,5.2,axis='u',over=0.3)
    # west front: arched window + door in south gable, windows in both gables
    s.win(Lf,0.25,1.1,0.9,2.9,'arch'); s.win(Lf,0.08,1.1,0.2,2.8,'door')
    s.win(Lf,0.75,0.95,1.0,2.8)
    s.win(Lf,0.25,0.95,4.2,6.0); s.win(Lf,0.75,0.95,4.2,6.0)
    for t in (0.3,0.7):
     s.win(F,t,0.9,1.0,2.8); s.win(Bk,t,0.9,1.0,2.8)
    east=((W2,D2-2.0),(W2,-D2+2.0))
    for t in (0.3,0.7): s.win(east,t,0.9,1.0,2.8)
    # six gabled wall dormers, flush with N/S wall planes (3 per slope)
    for u in (-3.6,-0.6,2.2):
        s.dormer(u,D2,'N',4.7,w=1.1,h=1.6,depth=1.4)
        s.dormer(u,-D2,'S',4.7,w=1.1,h=1.6,depth=1.4)
    # front porch on the south-west, deck + roof + 4 posts (not a slab)
    s.box(-W2-1.8,-W2,-D2,-D2+4.5,0,0.3,mat='trim')
    s.box(-W2-1.9,-W2+0.1,-D2-0.1,-D2+4.6,2.9,3.15,mat='roof')
    for v in (-D2+0.3,-D2+4.2):
        s.column(-W2-1.6,v,0.3,2.9,0.13); s.column(-W2-0.25,v,0.3,2.9,0.13)
    s.chimney(-0.5,-3.0,7.6,9.5,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
