#!/usr/bin/env python3
"""Rock House (100011142), 20000 NE 23rd Street, Harrah. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: Frank and Lillian Primm Rock House designed/built 1930-1942, Tudor Revival adapted with native fieldstone, with contributing garage apartment, lake and rock garden; main house completed 1942. Steep gables inferred. MATCH: score 31.9, margin 31.9 over next coordinator candidate, dist 8.1 m, area 227.4 m2; GERS 0fda66d7-f42d-48ab-9f19-e99d2ad34f06 v4; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=16.3 m D=16.3 m at 1.3 deg, footprint fill 0.69. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100011142'; NAME='Rock House'; GERS='0fda66d7-f42d-48ab-9f19-e99d2ad34f06'
ANG=1.277; EAVE=7.5; TOTAL=11.0; W=16.287; D=16.285; CU=-0.577; CV=0.255; PX=16.578; PY=-0.016; BAYS=5; FLOORS=2
WALL=[0.45, 0.38, 0.3, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.72, 0.66, 0.55, 1]; TEXTURE='stone'
ANCHOR=(-97.17649486,35.49258181)
FOOTPRINTS=[{'gersId':'0fda66d7-f42d-48ab-9f19-e99d2ad34f06','version':4,'outline':[[-97.1764213, 35.4925298], [-97.1764222, 35.4925625], [-97.1764008, 35.4925629], [-97.1764027, 35.4926306], [-97.1764456, 35.4926298], [-97.1764466, 35.4926669], [-97.176507, 35.4926658], [-97.1765062, 35.4926365], [-97.1765691, 35.4926353], [-97.1765681, 35.4925991], [-97.1766016, 35.4925985], [-97.1765997, 35.4925286], [-97.1765393, 35.4925298], [-97.1765385, 35.4925014], [-97.1764742, 35.4925026], [-97.1764749, 35.4925288], [-97.1764213, 35.4925298]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000005774907c4a4b58c018a76b370bbf414075d256804a4b58c0355eba490cbf41403fbf94264a4b58c0895c154d0cbf414045db8c2e4a4b58c02201fe840ebf41407a617ce24a4b58c07c04487e0ebf4140631faee64a4b58c02ea97fb50fbf4140f72004e44b4b58c0c86d45ac0fbf4140a422a9e04b4b58c070287cb60ebf4140fc7e7be84c4b58c0762d6bac0ebf414014c149e44c4b58c0ff44c07c0dbf4140f61acc704d4b58c082c7b7770dbf4140f0fed3684d4b58c01eac5a2d0bbf41405cfd7d6b4c4b58c018a76b370bbf414009ff22684c4b58c0fb1d2f490abf41409e65715a4b4b58c0f51840530abf41402704615d4b4b58c0482b082f0bbf41405774907c4a4b58c018a76b370bbf4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    # Stage 5 fix (judge HELD 2.2): cross-gable front wing on the footprint
    # protrusion (generic dormer/tower + chimney removed), grouped Tudor
    # casements with stone mullions, darker variegated fieldstone front.
    # Evidence still held: nomination not digitized, gables/bays inferred.
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.6,8.5,-5.7,6.1,0,EAVE)                          # main block
    s.walls(-0.9,4.6,6.1,9.3,0,EAVE-.4)                        # front cross-gable wing
    s.walls(-4.2,1.7,-8.8,-5.7,0,6.4)                          # rear wing, lower
    s.roof_gable(-9.6,8.5,-5.7,6.1,EAVE,TOTAL,axis='u',over=.4) # steep main roof
    s.roof_gable(-0.9,4.6,6.1,9.3,EAVE-.4,TOTAL-.6,axis='v',over=.35)
    s.roof_gable(-4.2,1.7,-8.8,-5.7,6.4,8.8,axis='v',over=.3)
    # Fieldstone read: irregular lighter stone blocks proud of the front wall
    for (u,v,h,w) in [(-8.6,6.16,1.1,1.5),(-6.2,6.16,2.3,1.1),(-3.4,6.16,1.4,1.7),
                      (6.4,6.16,1.8,1.3),(7.6,6.16,3.4,1.0),(-7.4,6.16,4.6,1.2),
                      (5.8,6.16,5.2,1.5),(-1.9,9.36,1.2,1.1),(3.9,9.36,2.6,1.2)]:
        s.box(u-w/2,u+w/2,v-.07,v+.07,h-.42,h+.42,mat='accent')
    s.band(-9.6,8.5,-5.7,6.1,0,.85,mat='accent',off=.08)       # stone plinth
    # Grouped casements: triples with mullions on front, pairs elsewhere
    def group(seg,t,n=3):
        for k in range(n): s.win(seg,t+(k-(n-1)/2)*.055,.78,1.5,4.1)
        for k in range(n): s.win(seg,t+(k-(n-1)/2)*.055,.78,5.0,6.9)
    group(((-9.6,6.1),(-0.9,6.1)),.32); group(((4.6,6.1),(8.5,6.1)),.5,2)
    group(((-9.6,-5.7),(8.5,-5.7)),.3); group(((-9.6,-5.7),(8.5,-5.7)),.72,2)
    group(((-9.6,-5.7),(-9.6,6.1)),.5,2); group(((8.5,6.1),(8.5,-5.7)),.5,2)
    # Arched entry + gable window in the cross-gable wing
    s.win(((-0.9,9.3),(4.6,9.3)),.5,1.35,.15,3.1,'arch')
    s.win(((-0.9,9.3),(4.6,9.3)),.5,.95,4.6,6.8,'arch')
    s.win(((-0.9,9.3),(4.6,9.3)),.5,.8,EAVE+.2,TOTAL-1.7,'arch')
    s.steps(((-0.9,9.3),(4.6,9.3)),.5,w=2.6,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5 m/total 11.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
