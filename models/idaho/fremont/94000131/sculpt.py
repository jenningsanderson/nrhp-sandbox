#!/usr/bin/env python3
"""Big Falls Inn (94000131), W bank of Henrys Fork at Upper Mesa Falls in Targhee NF, Island Park, Idaho.
Evidence read/viewed: NPS Section 7 + Photos 1-3 viewed. 1.5-story log inn, truncated T plan main 62x30ft + rear ell 21x34ft, three gables + dormer gable over west entrance, fish-scale/diamond shingle gable ends, peeled round logs saddle-notched, inset front porch with log columns, balcony above, 2/1 and fixed windows, stone fireplaces at main-room ends.
MATCH: Chosen 0440a45c v1 score58.1 named Big Falls Inn 6.9m; T footprint 21.4x20.7m matches main+ell. Rejected tiny unnamed outbuildings west.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="94000131"; NAME='Big Falls Inn'; GERS="0440a45c-0f6b-47a1-9898-39a465db04f1"
ANG=0; EAVE=4.2; TOTAL=9.6; W=11.5; D=20.7; CX=-5.25; CY=0.45
WALL=[0.32, 0.2, 0.13, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="log"
ANCHOR=(-111.32787880000001,44.187735575)
FOOTPRINTS=[
 {'gersId': '0440a45c-0f6b-47a1-9898-39a465db04f1', 'version': 1, 'outline': [[-111.3278708, 44.1878304], [-111.3280078, 44.1878336], [-111.3280163, 44.1876491], [-111.3278822, 44.187646], [-111.3278801, 44.1876921], [-111.3277518, 44.1876891], [-111.327748, 44.1877707], [-111.3278734, 44.1877736], [-111.3278708, 44.1878304]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000ed4ced5fbd45bc0e99898d30a1846404e756d14fed45bc0838b70ee0a18464084431438fed45bc0dacfbde204184640327c9f05fcd45bc0d49cbcc80418464097a0d0fcfbd45bc0d99b734b06184640218dafe2f9d45bc068284932061846401555bfd2f9d45bc0d2d2cbde081846409d8eb6e0fbd45bc0ae861ff7081846400ed4ced5fbd45bc0e99898d30a184640",-111.32787880000001,44.187735575)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    s.roof_gable(CX-W2,CX+W2,CY-D2,CY+D2,EAVE,TOTAL,axis='v',over=0.6)
    s.walls(CX+W2-0.4,10.35,-5.0,4.05,0,3.9)
    s.roof_gable(CX+W2-0.4,10.35,-5.0,4.05,3.9,7.6,axis='u',over=0.5)
    s.walls(CX-W2-1.7,CX-W2+0.6,-3.1,3.1,3.4,5.9,sides='NSW')
    s.roof_gable(CX-W2-1.7,CX-W2+0.6,-3.1,3.1,5.9,8.6,axis='u',over=0.35)
    s.walls(CX-W2-1.5,CX-W2,-8.6,8.6,0,3.1,sides='NS')
def openings(s):
    s.win(FW,0.5,1.7,0.15,2.6,'door')
    for t in (0.14,0.3,0.7,0.86): s.win(FW,t,1.6,0.9,2.7,'arch')
    s.win(((-12.7,-3.1),(-12.7,3.1)),0.5,1.7,3.7,5.6,'door')
    for t in (0.3,0.5,0.7):
        s.win(FN,t,1.15,1.0,2.7); s.win(FS,t,1.15,1.0,2.7)
    s.win(FN,0.5,1.0,4.6,6.2); s.win(FS,0.5,1.0,4.6,6.2)
    for t in (0.25,0.55,0.82):
        s.win(((0.1,-5.0),(10.35,-5.0)),t,1.15,1.0,2.6)
        s.win(((10.35,4.05),(0.1,4.05)),t,1.15,1.0,2.6)
    s.win(((10.35,-5.0),(10.35,4.05)),0.5,1.2,1.0,2.7)
def refinement(s):
    for v in (-8.4,-5.6,-2.8,2.8,5.6,8.4): s.column(CX-W2-1.35,v,0,3.15,0.24)
    s.box(CX-W2-1.65,CX-W2-1.05,-8.8,8.8,3.05,3.45,mat='wall')
    s.rail(((CX-W2-1.55,-3.0),(CX-W2-1.55,3.0)),3.45,4.35,n=11)
    s.chimney(CX,CY+D2-0.7,6.5,10.4,1.0,mat='accent')
    s.chimney(CX,CY-D2+0.7,6.5,10.4,1.0,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story steep-roof inn eave 4.2m/ridge 9.6m from photo proportion over 11.5m main width.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
