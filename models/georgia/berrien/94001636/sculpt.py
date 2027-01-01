#!/usr/bin/env python3
"""Harrison, William G., House (94001636), 313 S. Bartow St., Nashville.
Evidence read/viewed: NPS nomination Section 7 + Photos 1-2. 1904 one-story frame
Queen Anne cottage, Folk Victorian detailing, multi-gabled roof with pyramidal
main mass, three interior corbelled brick chimneys, shiplap siding, masonry
foundation, tripartite louvered vents in gables, L-shaped front porch with turned
posts/brackets/spindlework, shuttered 2/2 windows, 14-foot ceilings, rear ell.
MATCH: score 54.5, dist 1.1m, area 228.2m2, name match, margin 44.4.
Frame: u north-northwest at 83.7deg along front, v west-southwest outward;
front (west, Bartow St) at +v, south side at -u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001636"; NAME="Harrison, William G., House"; GERS="82fe8e70-0aad-47e5-a86c-29dffec6f9ee"
ANG=83.7; EAVE=4.7; TOTAL=7.6; W=11.62; D=19.67
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.32, 0.20, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-83.25155605,31.2042194)
FOOTPRINTS=[
 {'gersId': '82fe8e70-0aad-47e5-a86c-29dffec6f9ee', 'version': 2, 'outline': [[-83.2514467, 31.2042619], [-83.2516519, 31.2042813], [-83.2516654, 31.2041769], [-83.2514602, 31.2041575], [-83.2514467, 31.2042619]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa4be6b317d054c09e5104824a343f407b1e92101bd054c033af7ec74b343f4039a231491bd054c04219f4ef44343f40b8cf85ec17d054c0aebb79aa43343f40fa4be6b317d054c09e5104824a343f40",-83.25155605,31.2042194)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.9,5.81,-9.83,7.2,0,4.7)  # main cottage block (porch strips reserved)
    s.roof_hip(-3.9,5.81,-9.83,7.2,4.7,7.6,3.0,over=0.35)  # lower hip main mass; gable bays project (stage-5 fix)
    s.walls(-5.81,-3.9,-2.0,4.0,0,4.7)  # projecting south gable bay
    s.roof_gable(-5.81,-3.9,-2.0,4.0,4.7,7.4,axis='u',over=0.35)
    s.walls(2.8,5.81,7.2,9.0,0,4.7)  # projecting front (north) gable bay
    s.roof_gable(2.8,5.81,7.2,9.0,4.7,7.5,axis='v',over=0.35)
    # Stage 2: openings/features
    F=((5.81,7.2),(-3.9,7.2)); SB=((-5.81,4.0),(-5.81,-2.0))
    s.win(F,0.45,1.15,0.25,2.9,'door')
    def shutter(seg,t,w=0.95,h0=1.2,h1=3.5):  # dark shutters, Photos 1-2 (stage-5)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for sg in (-1,1):
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t+sg*(w/2+0.28)/L,0.48,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",0.06)
    for t in (0.14,0.3,0.66,0.86): s.win(F,t,0.95,1.2,3.5); shutter(F,t)
    for t in (0.3,0.7): s.win(SB,t,0.95,1.2,3.5); shutter(SB,t)
    s.win(((5.81,9.0),(2.8,9.0)),0.5,0.95,1.2,3.5); shutter(((5.81,9.0),(2.8,9.0)),0.5)
    N=((5.81,-9.83),(5.81,7.2))
    for t in (0.18,0.45,0.72): s.win(N,t,0.95,1.2,3.5); shutter(N,t)
    Bk=((-3.9,-9.83),(5.81,-9.83))
    for t in (0.3,0.7): s.win(Bk,t,0.9,1.2,3.3)
    s.win(Bk,0.5,1.05,0.25,2.7,'door')
    for seg,yy in ((((5.81,9.0),(2.8,9.0)),5.35),(SB,5.25)):  # tripartite louvered vents: 3 slots, not discs
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for sg in (-0.32,0,0.32):
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5+sg/L,0.20,[(-.5,yy),(.5,yy),(.5,yy+0.85),(-.5,yy+0.85)],"accent",0.07)
    # Stage 3: materials/refinement
    s.box(-5.81,2.8,7.2,9.83,0,0.45,mat='trim')  # L porch deck, front
    s.box(-5.81,-3.9,0.0,7.2,0,0.45,mat='trim')  # L porch deck, south return
    s.roof_shed_v(-5.9,2.9,7.1,9.95,3.9,3.25,over=0.12)
    s.roof_shed_u(-5.95,-3.8,0.0,7.3,3.25,3.9,over=0.12)
    for u in (-5.4,-3.6,-1.8,0.0,1.8,2.6): s.column(u,9.55,0.45,3.25,0.09,mat='trim')  # turned posts
    for v in (0.6,2.6,4.6,6.6): s.column(-5.55,v,0.45,3.25,0.09,mat='trim')
    s.rail(((-5.7,9.6),(2.7,9.6)),2.95,3.25,n=14)  # spindlework frieze band
    s.rail(((-5.6,0.2),(-5.6,7.1)),2.95,3.25,n=10)
    for u,v in ((3.0,-4.0),(0.0,2.0),(-2.0,-7.0)):
        s.chimney(u,v,5.8,8.2,0.60,mat='accent')  # three modest corbelled BRICK chimneys (stage-5)
    s.band(-3.9,5.81,-9.83,7.2,0,0.5,mat='accent',off=0.05)  # masonry foundation
    s.steps(((2.8,9.83),(-5.81,9.83)),0.52,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
