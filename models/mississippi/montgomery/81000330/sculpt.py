#!/usr/bin/env python3
"""U.S. Post Office (81000330), 306 Summit St., Winona.
Evidence: 1932 Colonial Revival post office, brick with basement + wide double-course limestone water table, limestone steps, 1 full story + limestone frieze/cornice + brick parapet, tile mansard roof concealing mezzanine with recessed dormers corresponding to bays; street facade 5 bays window-window-door-window-window, portico 2 limestone Corinthian columns in antis + architrave + modillioned pediment, pilasters flanking door, leaded eagle transom (simplified); 12/12 double-hung windows limestone lintels + flat brick arches with keystones, limestone panels above; E/W facades 6 bays each; rear north mailing vestibule/platform; corner quoins. Text+Photos PDF read/viewed.
MATCH: db035216 score 108.2 point-in-footprint, named 'Winona Post Office'; outline 28.3x36.5 m includes rear vestibule/platform skewing vertex-mean anchor north, main block modeled centered, anchor unverified.
Frame: u width 25m at 180deg, v depth 17m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000330"; NAME="U.S. Post Office"; GERS="db035216-c627-471c-8250-4f4be648f4a8"
ANG=180; EAVE=5.6; TOTAL=8.4; W=25; D=17
WALL=[0.46, 0.28, 0.24, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.19, 0.24, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-89.7299925,33.4827325)
FOOTPRINTS=[
 {'gersId': 'db035216-c627-471c-8250-4f4be648f4a8', 'version': 2, 'outline': [[-89.7300829, 33.4827509], [-89.730144, 33.4827551], [-89.7301631, 33.4825623], [-89.7300744, 33.4825562], [-89.7299862, 33.4825502], [-89.7299429, 33.4825472], [-89.7299234, 33.4827436], [-89.7299772, 33.4827473], [-89.7299748, 33.4827712], [-89.7298693, 33.4827639], [-89.7298586, 33.4828723], [-89.7299263, 33.482877], [-89.7299351, 33.4827877], [-89.7299749, 33.4827905], [-89.7299721, 33.4828189], [-89.7300755, 33.4828261], [-89.7300829, 33.4827509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000009bb7a0adb96e56c0aace0fc8cabd4040b857e6adba6e56c0153d4bebcabd4040becf02feba6e56c02a64f899c4bd404066e9f989b96e56c0b3bdcc66c4bd404001e20918b86e56c0d1d67734c4bd4040a2dc6c62b76e56c060634d1bc4bd404073e5a210b76e56c0392dd38acabd4040d7344af2b76e56c0bcdddca9cabd4040dd3939e8b76e56c0b0b95972cbbd4040af76b92db66e56c03f181d35cbbd4040146dd800b66e56c0785270c2cebd404061bfcc1cb76e56c0cc7edde9cebd4040f6acb541b76e56c09e34c3fccbbd4040a899a4e8b76e56c0e5284014ccbd4040841fe6dcb76e56c002b27c02cdbd40401807978eb96e56c0de93e23ecdbd40409bb7a0adb96e56c0aace0fc8cabd4040",-89.7299925,33.4827325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (south facade at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.band(-W2,W2,-D2,D2,5.35,5.75,mat='wall')  # brick parapet above frieze
    # Tile mansard: steep frustum inset 2.4 m to flat deck (not a hip roof).
    for (p,q,r,t) in (((-W2-0.25,D2+0.25),(W2+0.25,D2+0.25),(W2-2.4,D2-2.4),(-W2+2.4,D2-2.4)),
                      ((W2+0.25,-D2-0.25),(-W2-0.25,-D2-0.25),(-W2+2.4,-D2+2.4),(W2-2.4,-D2+2.4)),
                      ((W2+0.25,D2+0.25),(W2+0.25,-D2-0.25),(W2-2.4,-D2+2.4),(W2-2.4,D2-2.4)),
                      ((-W2-0.25,-D2-0.25),(-W2-0.25,D2+0.25),(-W2+2.4,D2-2.4),(-W2+2.4,-D2+2.4))):
        s.B.roof_quad('roof',(s.T(*p),5.7),(s.T(*q),5.7),(s.T(*r),TOTAL),(s.T(*t),TOTAL))
    s.box(-W2+2.4,W2-2.4,-D2+2.4,D2-2.4,TOTAL-0.15,TOTAL,mat='roof')
    s.walls(-4.5,4.5,-D2-4.2,-D2,0,3.8)  # rear mailing vestibule, attached
    s.box(-4.8,4.8,-D2-4.5,-D2+0.2,3.8,4.1,mat='roof')
    s.box(-4.5,4.5,-D2-4.2,-D2,0,0.5,mat='trim')  # platform
    # Openings/features
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,1.5,1.4,4.7)
    s.win(F,0.5,1.9,0.5,4.2,'door'); s.win(F,0.5,1.5,4.35,5.15,'arch')
    for seg in (Lf,Rt):
        for i in range(6): s.win(seg,(i+0.5)/6,1.35,1.4,4.7)
    for t in (0.14,0.32,0.68,0.86): s.win(Bk,t,1.35,1.4,4.7)
    s.win(Bk,0.5,2.0,0.3,3.5,'door')
    # Features/materials (stage-5)
    for u in (-2.6,2.6): s.column(u,D2+2.5,0.7,5.5,0.4,mat='trim')  # 2 Corinthian in antis
    for u in (-4.05,4.05): s.box(u-0.32,u+0.32,D2-0.1,D2+0.35,0.7,5.5,mat='trim')  # pilasters
    s.box(-4.3,4.3,D2-0.2,D2+3.2,5.5,6.0,mat='trim')  # architrave attached to facade
    s.brackets(((-4.3,D2+3.2),(4.3,D2+3.2)),5.5,n=11)  # modillions
    s.roof_gable(-4.3,4.3,D2-0.2,D2+3.2,6.0,7.4,axis='v',over=0.25,mat='trim',gable='trim')
    for u in (-10,-5,0,5,10): s.dormer(u,D2-1.55,'S',5.95,1.3,1.7,1.6)  # recessed, bay-aligned
    for v in (-5.5,0,5.5):
        s.dormer(-W2+1.55,v,'W',5.95,1.3,1.7,1.6); s.dormer(W2-1.55,v,'E',5.95,1.3,1.7,1.6)
    s.band(-W2,W2,-D2,D2,0,1.05,mat='trim'); s.band(-W2,W2,-D2,D2,5.05,5.6,mat='trim')  # water table, frieze
    for u in (-W2+0.25,W2-0.25):
        for hh in (1.4,2.3,3.2,4.1,5.0): s.box(u-0.32,u+0.32,D2-0.2,D2+0.2,hh,hh+0.55,mat='trim')  # quoins
    s.steps(F,0.5,w=4.2,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
