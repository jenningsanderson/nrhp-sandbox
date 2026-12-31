#!/usr/bin/env python3
"""George, James Z., Law Office (72000687), Washington St. between Lexington and Green Sts., Carrollton.
Evidence: 1-story clapboard/matched-boarding white law office 22x34 ft, steep rear roof slope (saltbox profile); portico with heavily molded triangular pediment on 2 square wood columns on 3-ft plinths; pair of 9/9 windows flanking front door with 3-pane transom; west elevation cornice return; rear door + small projecting roof, 2 rear windows; adjoining contemporary similar building (first bank) shares wall/pilaster juncture. Text+Photos PDF read/viewed.
MATCH: Top candidate 54181812 is Carroll County Courthouse, explicitly rejected. 9784c695 (138 m2, OSM, 11.7x14.1 m) is the merged office+bank pair; model is western 6.7x10.4 m unit only, bank not modeled, anchor unverified.
Frame: u width 6.7m at 180deg, v depth 10.4m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000687"; NAME="George, James Z., Law Office"; GERS="9784c695-ca27-4203-bed9-1043bf643d56"
ANG=180; EAVE=3.4; TOTAL=5.6; W=6.7; D=10.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-89.9192169,33.5083873)
FOOTPRINTS=[
 {'gersId': '9784c695-ca27-4203-bed9-1043bf643d56', 'version': 1, 'outline': [[-89.9191438, 33.5084708], [-89.9192695, 33.5084686], [-89.9192669, 33.5083659], [-89.9192467, 33.5083663], [-89.9192461, 33.508343], [-89.9192086, 33.5083436], [-89.9192094, 33.5083706], [-89.9191439, 33.5083695], [-89.9191438, 33.5084708]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008e548440d37a56c0487c389215c1404075adbd4fd57a56c07e05c47f15c14040e6f2d544d57a56c06873412212c140402e5d1cf0d47a56c0bb719c2512c140406f1e98edd47a56c04513286211c14040edcc4e50d47a56c0c290306711c1404040cba953d47a56c0bb9fae4912c1404058b4ef40d37a56c05664744012c140408e548440d37a56c0487c389215c14040",-89.9192169,33.5083873)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (office unit offset to west half of merged pair)
    s.walls(-0.2,6.5,-D2,D2,0,EAVE)
    # Saltbox profile: short steep front slope, long shallow rear slope.
    s.B.roof_quad('roof',(s.T(-0.55,D2+0.35),EAVE),(s.T(6.85,D2+0.35),EAVE),(s.T(6.85,D2-2.3),TOTAL),(s.T(-0.55,D2-2.3),TOTAL))
    s.B.roof_quad('roof',(s.T(6.85,-D2-0.35),2.75),(s.T(-0.55,-D2-0.35),2.75),(s.T(-0.55,D2-2.3),TOTAL),(s.T(6.85,D2-2.3),TOTAL))
    for u in (-0.2,6.5):
        s.B.g.triangle('wall',P(s.T(u,D2),EAVE),P(s.T(u,-D2),2.75),P(s.T(u,D2-2.3),TOTAL))
        s.B.g.triangle('wall',P(s.T(u,-D2),2.75),P(s.T(u,-D2),EAVE),P(s.T(u,D2),EAVE))
    # Openings/features
    seg=(( -0.2,D2),(6.5,D2))
    s.win(seg,0.5,1.25,0.1,2.75,'door'); s.win(seg,0.5,1.25,2.82,3.18)  # 3-pane transom
    s.win(seg,0.16,1.1,0.85,2.95); s.win(seg,0.84,1.1,0.85,2.95)  # paired 9/9 flanking
    for t in (0.3,0.62): s.win(((6.5,D2),(6.5,-D2)),t,1.0,0.9,2.9)
    segb=((6.5,-D2),(-0.2,-D2))
    s.win(segb,0.5,1.15,0.1,2.8,'door'); s.win(segb,0.18,0.9,1.0,2.8); s.win(segb,0.82,0.9,1.0,2.8)
    # Features/materials (stage-5)
    for u in (1.6,4.7):
        s.box(u-0.32,u+0.32,D2+0.9,D2+1.55,0,0.95,mat='trim')
        s.box(u-0.17,u+0.17,D2+1.05,D2+1.4,0.95,3.3,mat='trim')
    s.box(0.9,5.4,D2,D2+1.7,3.3,3.62,mat='trim')
    s.brackets(((0.9,D2+1.7),(5.4,D2+1.7)),3.3,n=9)  # heavily molded pediment
    s.roof_gable(0.9,5.4,D2,D2+1.7,3.62,4.75,axis='v',over=0.22,mat='roof',gable='trim')
    s.band(-0.2,6.5,-D2,D2,3.18,3.4,mat='trim')
    s.box(6.35,6.65,-D2,D2,3.0,3.42,mat='trim')  # west cornice return
    s.box(2.2,4.1,-D2-1.3,-D2+0.1,2.85,3.05,mat='roof')  # rear door roof, attached
    for u in (2.35,3.95): s.column(u,-D2-1.15,0,2.85,0.08)
    s.steps(seg,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
