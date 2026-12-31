#!/usr/bin/env python3
"""U.S. Post Office (81000328), 104 Heber Ladner Dr., Lumberton.
Evidence: 1932 Colonial Revival post office: brick basement to limestone water table, one full story with limestone dentil frieze/cornice, brick parapet with balustrade panels, tile mansard mezzanine with 6/6 dormers, flat roof; street (SE) facade five bays window-window-door-window-window, limestone tetrastyle Corinthian portico with modillioned pediment, 12/12 windows with limestone lintels/keystones, brick quoins; NE/SW sides six bays, rear mailing vestibule/platform. Photos 1-2 viewed.
MATCH: REASSIGNED: reject nearest 157.0m2 sliver (32.9, 7.1m, 6.4m wide) as too small for five-bay front/six-bay sides; choose 393.0m2 footprint (31.7, 8.3m, 17.9x26.7m) on size/plan convergence. Score below 34, identity flagged assumptive.
Frame: u width 17.9m at -114deg, v depth 26.7m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="81000328"; NAME='U.S. Post Office'; GERS="8d9abde8-127a-4cf5-960d-bbd7bccd1d17"
ANG=-114; EAVE=6.2; TOTAL=9.2; W=16.4; D=24.4  # trimmed inside irregular footprint (was 17.9x26.7 rectangle)
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.45, 0.3, 0.24, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-89.4530602,31.0006635)
FOOTPRINTS=[
 {'gersId': '8d9abde8-127a-4cf5-960d-bbd7bccd1d17', 'version': 5, 'outline': [[-89.4528827, 31.0006816], [-89.4530751, 31.0007522], [-89.4530961, 31.0007102], [-89.4531596, 31.0007335], [-89.4531854, 31.0006817], [-89.4531217, 31.0006583], [-89.4531478, 31.0006061], [-89.4529557, 31.0005356], [-89.4529173, 31.0006124], [-89.4528827, 31.0006816]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000265bb807fc5c56c07eb559ab2c003f407248b42eff5c56c06a66d24b31003f407ddcc886ff5c56c00cc62d8b2e003f4095771f91005d56c0f982161230003f40940156fd005d56c0a83407ad2c003f40e8a628f2ff5c56c091f870242b003f404750a15f005d56c098adabb827003f405b82e739fd5c56c0d67be01923003f40bad2d798fc5c56c0daf85d2228003f40265bb807fc5c56c07eb559ab2c003f40",-89.4530602,31.0006635)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: shallow mansard behind brick parapet, not a pyramidal hip.
    s.walls(-W2,W2,-D2,D2,0,5.55)
    s.band(-W2,W2,-D2,D2,5.55,6.05,mat='trim',off=0.1)       # dentil frieze/cornice
    s.band(-W2,W2,-D2,D2,0.95,1.25,mat='trim',off=0.07)      # limestone water table
    s.walls(-W2,W2,-D2,D2,6.05,7.0)                          # brick parapet
    s.band(-W2,W2,-D2,D2,6.92,7.05,mat='trim',off=0.05)      # limestone coping
    for u in (-6.0,-3.0,3.0,6.0):                            # front balustrade panels
        s.box(u-1.05,u+1.05,D2-0.02,D2+0.1,6.18,6.82,mat='trim')
    for v in (-8.5,-4.5,0.0,4.5,8.5):                        # side balustrade panels
        s.box(-W2-0.1,-W2+0.02,v-0.95,v+0.95,6.18,6.82,mat='trim')
        s.box(W2-0.02,W2+0.1,v-0.95,v+0.95,6.18,6.82,mat='trim')
    s.roof_hip(-W2+1.7,W2-1.7,-D2+1.7,D2-1.7,6.65,8.55,2.3,over=0.0)  # steep shallow tile mansard band
    s.box(-W2+4.0,W2-4.0,-D2+4.0,D2-4.0,8.5,8.72,mat='trim') # enlarged flat built-up roof field (light read vs tile mansard)
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,1.35,1.5,4.9)
    s.win(F,0.5,1.7,1.15,4.4,'door')
    for seg in (Lf,Rt):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(seg,t,1.3,1.5,4.9)
    for t in (0.2,0.8): s.win(Bk,t,1.3,1.5,4.9)
    s.win(Bk,0.5,1.6,0.4,3.2,'door')
    # limestone lintels + keystones over front and side windows
    for u in (-6.23,-3.28,3.28,6.23):
        s.box(u-0.85,u+0.85,D2-0.02,D2+0.12,4.95,5.22,mat='trim')
        s.box(u-0.14,u+0.14,D2-0.02,D2+0.16,4.9,5.35,mat='trim')
    for v in (-9.76,-5.86,-1.95,1.95,5.86,9.76):
        for sgn in (-1,1):
            s.box(sgn*W2-0.06,sgn*W2+0.06,v-0.8,v+0.8,4.95,5.2,mat='trim')
    for cu in (-W2,W2):                                      # brick quoins, alternating blocks
        for cv in (-D2,D2):
            for i in range(7):
                s.box(cu-0.32,cu+0.32,cv-0.32,cv+0.32,1.3+i*0.62,1.3+i*0.62+0.42,mat='trim')
    for u in (-2.7,-0.9,0.9,2.7): s.column(u,D2+1.85,1.15,5.75,0.34)
    s.box(-3.9,3.9,D2,D2+2.35,5.75,6.15,mat='trim')
    s.roof_gable(-3.9,3.9,D2,D2+2.35,6.15,7.35,axis='v',over=0.12,mat='trim',gable='trim')  # triangular pediment
    for u in (-6.0,-3.0,3.0,6.0): s.dormer(u,D2-1.85,'N',6.8,w=1.1,h=1.25,depth=1.0)
    for v in (-8.5,-4.25,0.0,4.25,8.5): s.dormer(W2-1.85,v,'E',6.8,w=1.05,h=1.2,depth=1.0)   # NE five
    for v in (-7.5,-2.5,2.5,7.5): s.dormer(-W2+1.85,v,'W',6.8,w=1.05,h=1.2,depth=1.0)       # SW four
    s.steps(((-3.0,D2+2.35),(3.0,D2+2.35)),0.5,w=4.6,top=1.15,n=7)  # lengthened granite steps
    s.box(-2.6,2.6,-D2-1.2,-D2,0,3.2,mat='wall')             # rear mailing vestibule, trimmed
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
