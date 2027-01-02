#!/usr/bin/env python3
"""Latham House (76001348), 311 E. Main St., Plymouth.
Evidence: NPS PDFs not digitized. Substitute: Wikipedia/NRHP summary --
c.1850 two-story 3x2-bay Greek Revival frame dwelling on high basement,
cross-gable roof, hip-roofed wraparound porch, weatherboard. Colour, chimney
count and exact bay spacing inferred (flagged), white weatherboard assumed.
MATCH: named 'Latham House', score 45.6, dist 19.4 m, area 186.2 m2, margin
41.7; footprint includes wraparound porch. Frame u at 26.0 deg along facade
(derived from polygon edges 26.0/116.3 deg, 15.2x12.2 m), front at +v.
Stage-5 fix (judge J3): main block inset inside the porch-inclusive footprint
(11.4x10.3 m main + 1.9 m porch = 15.2x12.2 m overall), continuous roof over
front and side porches, cross gable rebuilt with front gable wall at the
front wall plane, foundation/chimneys no longer near-black accent."""
import sys
from pathlib import Path
REF="76001348"; NAME="Latham House"; GERS="077b985c-a8fd-43fa-8b0c-01ce8ddaf219"
ANG=26.0; EAVE=7.6; TOTAL=10.2; W=11.4; D=10.3; VC=-0.95  # main v centre; rear v=-6.1
WALL=[0.94,0.93,0.88,1]; ROOF=[0.32,0.33,0.35,1]; ACCENT=[0.18,0.22,0.20,1]; TEXTURE="wood"
ANCHOR=(-76.74559912,35.86714068)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-76.7455536, 35.8672202], [-76.7457046, 35.86716], [-76.7456446, 35.8670612], [-76.7454937, 35.8671213], [-76.7455536, 35.8672202]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000905a7226b72f53c01db74e1201ef4140835ec99fb92f53c01e335019ffee414019dc20a4b82f53c0b5d084dcfbee4140f037352bb62f53c01f95acd4fdee4140905a7226b72f53c01db74e1201ef4140",*ANCHOR)
_T,_th=uv_transform(ANG); W2,D2=W/2,D/2
T=lambda u,v:_T(u,v+VC)  # main rear on polygon rear edge, porch to front edge
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,1.3,mat='trim')            # high basement
    s.walls(-W2,W2,-D2,D2,1.3,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Cross gable: same eave as main roof, ridge along v intersecting the
    # main ridge, front gable triangle in the front wall plane (v=D2)
    s.roof_gable(-2.2,2.2,-1.0,D2,EAVE,TOTAL-0.3,axis='v',over=0.3)
def openings(s):
    for t in (0.18,0.82):
        s.win(F,t,1.0,2.0,4.1); s.win(F,t,1.0,5.2,7.1)
    s.win(F,0.5,1.5,1.45,3.9,'door'); s.win(F,0.5,1.0,5.2,7.1)
    for seg in (Lf,Rt):
        for t in (0.28,0.72):
            s.win(seg,t,1.0,2.0,4.1); s.win(seg,t,1.0,5.2,7.1)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.0,5.2,7.1)
    s.win(Bk,0.5,1.1,1.45,3.7,'door')
def refine(s):
    # Wraparound porch inside footprint: 1.9 m decks front + both sides,
    # continuous porch roof (front and side shed slopes meeting at corners,
    # high at the main wall 5.1, low at the outer edge 4.35)
    s.box(-W2-1.9,W2+1.9,D2,D2+1.9,1.15,1.35,mat='trim')
    s.box(-W2-1.9,-W2,-D2,D2+1.9,1.15,1.35,mat='trim')
    s.box(W2,W2+1.9,-D2,D2+1.9,1.15,1.35,mat='trim')
    s.roof_shed_v(-W2-1.9,W2+1.9,D2-0.3,D2+1.9,5.1,4.35,over=0.12)
    s.roof_shed_u(-W2-1.9,-W2+0.3,-D2,D2+1.9,4.35,5.1,over=0.12)
    s.roof_shed_u(W2-0.3,W2+1.9,-D2,D2+1.9,5.1,4.35,over=0.12)
    for u in (-7.25,-3.6,3.6,7.25): s.column(u,D2+1.6,1.35,4.35,0.11)
    for v in (-4.5,-0.5,3.5):
        s.column(-W2-1.6,v,1.35,4.35,0.11); s.column(W2+1.6,v,1.35,4.35,0.11)
    s.band(-W2,W2,-D2,D2,7.25,7.6,mat='trim',off=0.08)
    s.chimney(-4.2,0,8.6,10.7,0.75,mat='roof'); s.chimney(4.2,0,8.6,10.7,0.75,mat='roof')
    s.steps(((-W2,D2+1.9),(W2,D2+1.9)),0.5,w=2.2,top=1.35,n=4)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.6m/total 10.2m inferred: high basement + two stories; Overture height 7.53m close to eave.",
 photo_credit="NPS PDFs not digitized; web NRHP summary")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
