#!/usr/bin/env python3
"""Rich, John T., House (275 W. Clark St., Grantsville).
Evidence: c.1880 two-story adobe Italianate box stuccoed, long rectangular two rooms wide/deep rear kitchen extension, small rectangular facade bay + large two-story east bay, double doors small porch flat roofs brackets jigsaw trim, low truncated hip overhang eaves, long narrow windows hood headers, east porch turned balustrade. Photos viewed: north facade bay+porch, east bay porch.
MATCH: Nearest 17.1m score 22.9, 258.5m2; <=25m convergence, identity held. Dup candidate 748b5763 vs Grantsville First Ward list rejected there (east of church = Rich house).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="84002423"; NAME='Rich, John T., House'; GERS="748b5763-38cd-47af-837a-4f1c7372f7bc"
ANG=0; EAVE=6.6; TOTAL=8.6
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.47256716666668, 40.601987650000005)
FOOTPRINTS=[
 {'gersId': '748b5763-38cd-47af-837a-4f1c7372f7bc', 'version': 5, 'outline': [[-112.4724248, 40.602054], [-112.4726988, 40.602054], [-112.4726988, 40.601967], [-112.4725779, 40.601967], [-112.4725778, 40.6019419], [-112.4724249, 40.601942], [-112.4724248, 40.602054]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000070743a353c1e5cc08736001b104d4440f1b677b2401e5cc08736001b104d4440f1b677b2401e5cc0b82231410d4d4440fe5360b73e1e5cc0b82231410d4d444033f4f4b63e1e5cc0ca4ba36e0c4d44403ad4a5353c1e5cc05f0b7a6f0c4d444070743a353c1e5cc08736001b104d4440",-112.47256716666668,40.601987650000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.1,12.0,-5.1,7.3  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+3,b-5,c,d,0,6.6); s.roof_hip(a+3,b-5,c,d,6.6,8.6,3.0,over=0.6)
    s.box(a+3,b-5,c+3.5,d-3.5,8.35,8.65,mat='roof')
    s.walls(b-5,b,c+2,d-2,0,6.2); s.box(b-5.3,b+0.3,c+1.7,d-1.7,6.2,6.55,mat='roof')
    s.walls(a+7,a+12,d,d+1.8,0,3.4); s.box(a+6.7,a+12.3,d-0.2,d+2.1,3.4,3.7,mat='roof')
    # identity: openings/features

    W(((a+3,d),(b-5,d)),[.28],1.5,0.3,3.5,'door'); W(((a+7,d+1.8),(a+12,d+1.8)),[.5],1.7,1.2,3.2)
    W(((a+3,d),(b-5,d)),[.62,.85],0.95,1.4,4.2); W(((a+3,d),(b-5,d)),[.28,.62,.85],0.95,4.6,6.3)
    for seg in [((b,c+2),(b,d-2)),((a+3,d),(a+3,c)),((b-5,c),(a+3,c))]:
        W(seg,[.3,.7],0.95,1.4,4.2); W(seg,[.3,.7],0.95,4.6,6.3)
    # materials/refinement

    s.band(a+3,b-5,c,d,6.2,6.65,off=0.22); s.brackets(((a+2.7,d),(b-5.3,d)),6.25,n=10)
    s.roof_hip(a+3.5,a+7.5,d,d+2.0,3.5,4.3,0.8,over=0.3)
    for u in (a+3.9,a+7.1): s.column(u,d+1.6,0.3,3.5,0.12)
    s.box(b-5,b+1.6,c+3,d-3,3.3,3.55,mat='trim')
    for v in (c+3.6,0,d-3.6): s.column(b+1.2,v,0.3,3.3,0.12)
    s.rail(((b+1.2,c+3.6),(b+1.2,d-3.6)),3.55,4.4,n=9)
    s.chimney(a+5,0,7.8,9.2,0.8,mat='accent')
    s.steps(((a+3,d),(b-5,d)),0.28,w=1.9,top=0.5,n=3)
    # Stage 5: proper truncated hip, projecting facade/east bays, porch/balustrade, long windows
    s.roof_hip(a+2.7,b-4.7,c-0.3,d+0.3,6.55,8.75,3.1,over=0.45); s.box(a+5.6,b-7.6,c+3.2,d-3.2,8.6,8.9,mat='roof')
    s.brackets(((a+2.75,d+0.25),(b-5.25,d+0.25)),6.35,n=12); s.brackets(((b-4.75,c+0.3),(b-4.75,d-0.3)),6.35,n=10)
    s.walls(a+7,a+12,d-0.2,d+2.0,0,6.35); s.box(a+6.7,a+12.3,d-0.5,d+2.3,6.35,6.7,mat='roof')
    W(((a+7,d+2.0),(a+12,d+2.0)),[.3,.7],0.95,1.4,4.2); W(((a+7,d+2.0),(a+12,d+2.0)),[.3,.7],0.95,4.6,6.15)
    s.walls(b-5.2,b+0.25,c+1.8,d-1.8,0,6.35); W(((b+0.25,c+1.8),(b+0.25,d-1.8)),[.28,.72],0.95,1.4,4.2)
    W(((b+0.25,c+1.8),(b+0.25,d-1.8)),[.28,.72],0.95,4.6,6.15)
    s.rail(((b+1.35,c+3.4),(b+1.35,d-3.4)),3.55,4.45,n=10)
    for seg in [((a+3,d),(b-5,d)),((b-5,c),(a+3,c))]: W(seg,[.45,.74],0.92,1.4,4.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, truncated hip 8.6 from photos; Overture ML 5.2 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
