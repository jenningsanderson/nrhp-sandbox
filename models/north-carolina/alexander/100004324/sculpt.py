#!/usr/bin/env python3
"""Taylorsville Milling Company Roller Mill (100004324), 53 Second Ave. North, Taylorsville.
Evidence: NPS Text PDF in cache-shared is the real 3.9MB nomination; Section 7 extracted/read (Photos placeholder, no photos viewed): 1902 three-story heavy-timber main block, shed-roofed loading dock spanning east elevation (square posts, railing, center steps, lattice below), one-story west wing (1924-38 office) and south wing (1902 grist + mid-20c east office), corrugated-sheet-metal siding extensively rusted on main block over wide horizontal boards, standing-seam metal roof, random-course stone foundation, black-stenciled A & M Feed Service sign between east 2nd/3rd stories, multipane wood sash: east 4/4s + 4 small square 3rd-story, north 2/2s + 6/6, west covered 2nd + 3 small 3rd, south gable single 2/2, horizontal-board doors. Footprint is a plain rectangle including wings, so main/west/south partition inside it is approximated; dock projects east of footprint as documented.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 328.8m2, margin 76.7 over next (13.3). Identity strong, not identity_held. Footprint likely merges main block + wings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.5m at -12.4deg, v depth 19.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004324"; NAME='Taylorsville Milling Company Roller Mill'; GERS="89fcb56f-f418-4906-a7d4-0933d6637343"
ANG=-12.4; EAVE=9.2; TOTAL=11.6; W=16.5; D=19.8
WALL=[0.48, 0.42, 0.38, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.18, 0.19, 0.2, 1]; TEXTURE="metal"
ANCHOR=(-81.1728283,35.92427315)
FOOTPRINTS=[
 {'gersId': '89fcb56f-f418-4906-a7d4-0933d6637343', 'version': 4, 'outline': [[-81.1727149, 35.9243446], [-81.1728939, 35.9243767], [-81.1729417, 35.9242017], [-81.1727627, 35.9241696], [-81.1727149, 35.9243446]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000bc2cbc20d4b54c0fa9d81ec50f64140638b93b1104b54c09bd7c7f951f641405667107a114b54c02c34c63d4cf64140ff9d488b0e4b54c08cfa7f304bf641400bc2cbc20d4b54c0fa9d81ec50f64140",-81.1728283,35.92427315)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-1.0,W2,-4.0,D2,0,EAVE)  # 3-story main block, NE of footprint
    s.roof_gable(-1.0,W2,-4.0,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-W2,-1.0,-4.0,D2,0,3.4); s.roof_shed_u(-W2,-1.0,-4.0,D2,3.05,3.75,over=0.3)  # west wing
    s.walls(-W2,W2,-D2,-4.0,0,3.4); s.roof_shed_v(-W2,W2,-D2,-4.0,3.05,3.75,over=0.3)  # south wing
    s.box(W2,W2+2.0,-4.0,D2,3.15,3.4,mat='roof')  # east loading-dock shed roof
    s.box(W2,W2+1.9,-4.0,D2,0.95,1.15,mat='trim')  # dock deck
def openings(s):
    E=((W2,-4.0),(W2,D2)); N=((-1.0,D2),(W2,D2)); Wd=((-1.0,D2),(-1.0,-4.0)); S=((W2,-4.0),(-1.0,-4.0))
    for i in range(4):
        t=(i+0.5)/4; s.win(E,t,1.05,1.35,3.0); s.win(E,t,1.05,4.35,6.0); s.win(E,t,0.8,7.55,8.55)
    s.win(E,0.14,1.5,1.15,3.05,'door'); s.win(E,0.86,1.3,1.15,3.05,'door')
    for i in range(3):
        t=(i+0.5)/3; s.win(N,t,1.0,4.35,6.0)
    s.win(N,0.5,1.0,7.35,8.85)
    for i in range(3):
        t=(i+0.5)/3; s.win(Wd,t,0.8,7.55,8.55)
    s.win(S,0.5,1.0,7.35,8.85)  # south gable sash (on main south wall above wing)
    s.win(((-W2,-D2),(-W2,-4.0)),0.5,1.0,1.25,2.75)
    s.win(((W2,-D2),(W2,-4.0)),0.5,1.0,1.25,2.75)
def refine(s):
    s.band(-1.0,W2,-4.0,D2,0,0.8,mat='trim',off=0.1)  # stone foundation
    s.box(W2+0.02,W2+0.14,-3.4,9.3,6.35,7.15,mat='accent')  # stenciled sign band, lettering not modelled
    for v in (-3.4,0.6,4.6,9.3): s.column(W2+1.75,v,1.15,3.15,0.16)  # dock posts
    s.rail(((W2+1.85,-4.0),(W2+1.85,D2)),1.15,2.05,n=18)
    s.steps(((W2+1.9,1.8),(W2+1.9,3.8)),0.5,w=2.0,top=1.15,n=5)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 9.2m, gable ridge 11.6m inferred three stories; wings ~3.4m. Overture height 5.73m not used (below 3-story main block).',photo_credit="NRHP nomination substitute text (see README); NPS PDFs placeholder/not digitized except where noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
