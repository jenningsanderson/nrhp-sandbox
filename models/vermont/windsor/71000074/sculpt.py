#!/usr/bin/env python3
"""Eureka Schoolhouse (71000074), Goulds Mill, Windsor County, VT.
Evidence: 1785 one-room schoolhouse, single story hand-hewn timber, wood shingle/hipped pyramid roof, rough-cut boards scored to resemble cut stone (Section 7 + VT Historic Sites).
Evidence: Front facade three bays, entrance left bay, large sash windows other two; brick chimney rear right corner; 20x25ft per SAH.
Evidence: Dismantled 1958, reassembled 1968 at present Charlestown Rd site. Photos viewed.
Match: reassigned from Overture extract: named 'Eureka Schoolhouse' 609c49bc at 43.27013,-72.44786; NRHP point c.300m west erroneous, candidate list missed it. Chosen 609c49bc-f198-44b9-858f-000f2bd686ea score 0.0 dist Nonem.
Footprint problem: assumptive-flagged reassignment but name+coords exact; footprint 8.8x8.2m vs documented 7.6x6.1m, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -29.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="71000074"; NAME='Eureka Schoolhouse'; GERS="609c49bc-f198-44b9-858f-000f2bd686ea"
ANG=-29.9; EAVE=3.2; TOTAL=5.6
WALL=[0.54, 0.48, 0.4]; ROOF=[0.5, 0.44, 0.38]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.447857825, 43.270129775)
FOOTPRINTS=[
 {'gersId': '609c49bc-f198-44b9-858f-000f2bd686ea', 'version': 1, 'outline': [[-72.4477857, 43.270142], [-72.447879, 43.2701815], [-72.44793, 43.2701175], [-72.4478366, 43.2700781], [-72.4477857, 43.270142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000074475a85a81c52c055a3570394a245402c64ae0caa1c52c0fb3db14e95a245406d3997e2aa1c52c0e449d23593a24540ebbcd75aa91c52c0d36e4feb91a2454074475a85a81c52c055a3570394a24540",-72.447857825,43.270129775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-4.4,4.4,-4.1,4.1,0,3.2)
    s.roof_hip(-4.4,4.4,-4.1,4.1,3.2,5.6,2.6)
    # stage-2 identity/openings
    W(((-4.4,-4.1),(4.4,-4.1)),[0.5, 0.833],1.15,1.0,2.85)
    W(((4.4,4.1),(-4.4,4.1)),[0.167, 0.5, 0.833],1.05,1.1,2.8)
    W(((-4.4,4.1),(-4.4,-4.1)),[0.25, 0.75],1.05,1.1,2.8)
    W(((4.4,-4.1),(4.4,4.1)),[0.25, 0.75],1.05,1.1,2.8)
    s.win(((-4.4,-4.1),(4.4,-4.1)),0.18,1.25,0.25,2.85,'door')
    # stage-3 materials/refinement
    s.band(-4.4,4.4,-4.1,4.1,2.9,3.2,mat='trim',off=0.07)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: attached rear-corner brick chimney; dark rough-board walls
    s.box(3.85,4.75,3.25,4.15,0,6.1,mat='roof')  # exterior chimney, rear right corner
    s.box(3.7,4.9,3.1,4.3,5.85,6.15,mat='trim')
    s.band(-4.4,4.4,-4.1,4.1,0,0.45,mat='roof',off=0.06)  # stone-like base course
    u=-4.0
    while u<4.3:  # scored-board vertical joints, front
        s.box(u-0.045,u+0.045,-4.18,-4.08,0.45,3.2,mat='roof'); u+=0.8
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/hip top 5.6m; Overture height 5.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
