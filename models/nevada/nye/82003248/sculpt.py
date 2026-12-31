#!/usr/bin/env python3
"""Stone Jail Building and Row House (Water St., Tonopah).
Evidence: Two adjacent stone buildings Water St: jail 1-story rectangular 20x25ft double-pitched corrugated metal roof uncut random stone chink/mortar, enlarged north steel doorway (garage) board-and-batten gable infill two wood doors, central west window original steel bars; adjacent cut white granite row house rectangular sloping asphalt roof rear/west wall abutting jail east wall, three bays each single room separate east doorways+double-hung window, multi-light/panelled original doors (survey+photo jail oblique north viewed).
MATCH: Top 3.1m score36.9, 277m2 combined jail+row house.
Frame u at 83.29 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.14..10.15 m, V -6.81..6.85 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003248"; NAME='Stone Jail Building and Row House'; GERS="fc1c3b9c-305f-42b6-a425-e2c62b3d1af0"
ANG=83.29; EAVE=3.6; TOTAL=5.4
U0,U1,V0,V1=-10.14,10.15,-6.81,6.85
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.23055875, 38.070366)
FOOTPRINTS=[
 {'gersId': 'fc1c3b9c-305f-42b6-a425-e2c62b3d1af0', 'version': 1, 'outline': [[-117.230623, 38.070464], [-117.230649, 38.070282], [-117.230495, 38.070268], [-117.230468, 38.07045], [-117.230623, 38.070464]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000025adf886c24e5dc0cec5dff604094340baf605f4c24e5dc0adbf2500ff0843400fb9196ec04e5dc048fab48afe08434092b1dafcbf4e5dc069006f810409434025adf886c24e5dc0cec5dff604094340",-117.23055875,38.070366)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U0+7.6,V0,V1,0,EAVE); s.roof_gable(U0,U0+7.6,V0,V1,EAVE,TOTAL,axis='v',over=0.3,mat='roof')
    s.walls(U0+7.6,U1,V0,V1,0,EAVE-0.3); s.roof_shed_v(U0+7.6,U1,V0,V1,EAVE+0.45,EAVE-0.55,over=0.25)
    #2
    W(((U0,V0),(U0+7.6,V0)),[0.5],2.7,0.15,3.15,'door'); W(L,[0.5],1.05,1.35,2.95)
    s.box(U0+2.2,U0+5.4,V0-0.34,V0-0.1,3.18,4.85,mat='trim')
    for t in (0.18,0.5,0.82):
     u=U0+7.6+(U1-U0-7.6)*t
     s.win(((u-1.9,V0),(u+1.9,V0)),0.3,1.05,0.25,2.75,'door')
     s.win(((u-1.9,V0),(u+1.9,V0)),0.74,1.05,1.05,3.0)
    W(B,[0.25,0.6,0.85],1.0,1.1,3.0); W(R,[0.35,0.7],1.0,1.1,3.0)
    #3
    s.band(U0,U0+7.6,V0,V1,EAVE-0.25,EAVE-0.02); s.chimney(U1-1.5,V1-1.5,EAVE,TOTAL+0.2,0.65)

    #5 judge fix: roofs/openings rebuilt in stage-1/2 lines above (see README);
    # barred jail window, board gable, row-house bay surrounds
    for h in (1.7,2.15,2.6): s.box(U0-0.24,U0-0.08,-0.85,0.85,h,h+0.11,mat='roof')
    for i in range(5): s.box(U0+1.15+i*1.25,U0+1.32+i*1.25,V0-0.3,V0-0.12,3.62,4.75,mat='trim')
    s.band(U0+7.6,U1,V0,V1,EAVE-0.55,EAVE-0.28,mat='trim',off=0.1)
    s.box(U0+7.25,U0+7.95,V0-0.1,V1+0.1,2.9,4.35,mat='roof')  # valley flashing closes jail/row-house roof junction
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story each; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
