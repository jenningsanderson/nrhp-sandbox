#!/usr/bin/env python3
"""Ortiz House (82001650), 206 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. 1901 one-story unburned adobe, main element 45x40ft plus rear additions, plastered walls, corrugated V-crimp metal gabled roofs ridge parallel to front, symmetrical front of three bays each a pair of French doors with transom, corbelled chimneys, louvered gable ventilators, front porch removed. Photo: east elevation, raised on terrace.
MATCH: score>=34 nearest; footprint approximates main element, rear additions not separately footprinted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at -90.0deg, v depth 10.7m, front facade at +v (front E). Modelled main mass u -6.3..6.4, v -4.8..5.1; openings are on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001650"; NAME="Ortiz House"; GERS="ef5da309-c950-42b3-92dd-d1f9251a168a"
ANG=-90.00; EAVE=3.4; TOTAL=5.3; W=13.50; D=10.69
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.32, 0.26, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-114.62114200,32.72314083)
U0,U1,V0,V1=-6.32,6.36,-4.78,5.06  # modelled main mass
FOOTPRINTS=[
 {'gersId': 'ef5da309-c950-42b3-92dd-d1f9251a168a', 'version': 2, 'outline': [[-114.621086, 32.7232017], [-114.6211987, 32.7232012], [-114.6211987, 32.7230796], [-114.6210846, 32.7230808], [-114.621086, 32.7232017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000039807edfbfa75cc0aff490df915c4040553431b8c1a75cc0c7365fdb915c4040553431b8c1a75cc0cf3351df8d5c404027439fd9bfa75cc0c92e62e98d5c404039807edfbfa75cc0aff490df915c4040",-114.62114200,32.72314083)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.32,6.36,-4.78,5.06,0,3.4)  # mass 0
    s.roof_gable(-6.32,6.36,-4.78,5.06,3.4,5.3,axis='u',over=0.32)
    s.win(((-6.32,5.06),(6.36,5.06)),0.2,1.6,0.35,3.05,'door')
    s.win(((-6.32,5.06),(6.36,5.06)),0.5,1.6,0.35,3.05,'door')
    s.win(((-6.32,5.06),(6.36,5.06)),0.8,1.6,0.35,3.05,'door')
    s.win(((-6.32,-4.78),(-6.32,5.06)),0.3,0.9,1.0,2.8,'rect')
    s.win(((-6.32,-4.78),(-6.32,5.06)),0.7,0.9,1.0,2.8,'rect')
    s.win(((6.36,5.06),(6.36,-4.78)),0.3,0.9,1.0,2.8,'rect')
    s.win(((6.36,5.06),(6.36,-4.78)),0.7,0.9,1.0,2.8,'rect')
    s.win(((6.36,-4.78),(-6.32,-4.78)),0.3,0.9,1.0,2.8,'rect')
    s.win(((6.36,-4.78),(-6.32,-4.78)),0.7,0.9,1.0,2.8,'rect')
    s.chimney(U0+1.2,0,4.2,5.9,0.65); s.chimney(U1-1.2,0,4.2,5.9,0.65)  # corbelled chimneys
    s.win(((U0,V0),(U0,V1)),0.5,0.7,3.9,4.7,'disc'); s.win(((U1,V1),(U1,V0)),0.5,0.7,3.9,4.7,'disc')  # louvered gable vents
    s.box(U0-0.4,U1+0.4,V1,V1+0.9,0,0.35,mat='trim')  # raised terrace edge
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.3m from nomination form, story count and photo proportion; Overture height 6.085685729980469 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
