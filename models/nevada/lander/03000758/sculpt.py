#!/usr/bin/env python3
"""St. Augustine's Catholic Church (03000758), 113 Virginia St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1866 NW-facing one-story nave American-bond brick on granite basement, front-gable corrugated metal roof decorative rafter ends, centered three-story entry/belfry tower tall octagonal spire cross (1886 Sanborn 75ft), round-arched paired tower windows, lancet belfry louvers, flanking secondary entries, side tall paired 6/6 segmental windows blue/amber glass (4 SW,3 NE+sacristy), ca1900 rear sacristy shed, rear round stained-glass window + ridge cross, 7-bay basement SW. Photos 1-3 viewed.
MATCH: score 61.5 name-sim0.92 dist1.4m margin44.5; 11.4x21.9m nave+tower. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.4m at 43.5deg, v depth 21.9m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000758"; NAME="St. Augustine's Catholic Church"; GERS="548a37a4-2382-42a1-bfed-03b38d67ef12"
ANG=43.5; EAVE=7.0; TOTAL=22.9; W=11.4; D=21.9
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.62, 0.6, 0.58, 1]; ACCENT=[0.3, 0.35, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-117.07068735,39.4932079)
FOOTPRINTS=[
 {'gersId': '548a37a4-2382-42a1-bfed-03b38d67ef12', 'version': 1, 'outline': [[-117.0708235, 39.4932446], [-117.0706479, 39.4931008], [-117.0705512, 39.4931712], [-117.0707268, 39.493315], [-117.0708235, 39.4932446]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000073124a5f88445dc0dcf698a322bf4340fd01c57e85445dc0d3d050ed1dbf4340632c2ee983445dc01faadf3b20bf4340d93cb3c986445dc029d027f224bf434073124a5f88445dc0dcf698a322bf4340",-117.07068735,39.4932079)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,10.2,axis='v',over=0.4)
    s.walls(-2.1,2.1,D2-1.2,D2+2.2,0,13.2)  # centered entry/belfry tower
    s.walls(W2-3.6,W2,-D2-3.4,-D2,0,4.2)  # rear sacristy
    # Stage 2: openings/features
    s.win(((-2.1,D2+2.2),(2.1,D2+2.2)),0.5,1.9,0.3,3.4,'door')
    s.win(F,0.16,1.05,0.3,2.9,'door'); s.win(F,0.84,1.05,0.3,2.9,'door')
    for t in (0.16,0.38,0.6,0.82): s.win(Lf,t,1.35,2.6,6.1,'arch')
    for t in (0.3,0.55,0.8): s.win(Rt,t,1.35,2.6,6.1,'arch')
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(Lf,t,0.8,0.7,2.1)
    s.win(Bk,0.5,1.25,7.3,8.55,'disc')  # rear round window
    # Stage 3: materials/refinement
    for seg in [((-2.1,D2+2.2),(2.1,D2+2.2)),((2.1,D2+2.2),(2.1,D2-1.2)),((-2.1,D2-1.2),(-2.1,D2+2.2))]:
        s.win(seg,0.5,1.25,9.6,12.3,'gothic')
    s.win(((-2.1,D2+2.2),(2.1,D2+2.2)),0.32,0.72,5.6,8.6,'arch'); s.win(((-2.1,D2+2.2),(2.1,D2+2.2)),0.68,0.72,5.6,8.6,'arch')
    s.cone(0,D2+0.5,2.35,13.2,22.2,seg=8)  # octagonal spire
    s.box(-0.09,0.09,D2+0.41,D2+0.59,22.2,23.3,mat='trim'); s.box(-0.42,0.42,D2+0.41,D2+0.59,22.75,22.92,mat='trim')
    s.roof_shed_v(W2-3.6,W2,-D2-3.4,-D2,3.7,4.5,over=0.25)
    s.brackets(((-W2-0.35,-D2),(-W2-0.35,D2)),6.95,n=14); s.brackets(((W2+0.35,D2),(W2+0.35,-D2)),6.95,n=14)
    s.box(-0.08,0.08,-D2+0.4,-D2+0.56,10.2,11.1,mat='trim'); s.box(-0.35,0.35,-D2+0.4,-D2+0.56,10.65,10.8,mat='trim')  # ridge cross
    s.steps(((-2.1,D2+2.2),(2.1,D2+2.2)),0.5,w=2.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 22.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
