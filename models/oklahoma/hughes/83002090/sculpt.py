#!/usr/bin/env python3
"""Turner, John E., House (83002090), 401 E. 10th St., Holdenville.
Evidence: 1910-11 three-story square white clapboard house, bell-curve hipped red-tile roof ridge cresting, four double-window shingled dormers, corbelled brick chimney, broad dentil eaves, tile veranda east+north ten Tuscan columns buff-stone plinths pedimented front, 1/1 windows triple groups east, rusticated buff foundation. Carriage house separate, not modelled. Photos viewed.
MATCH: assumptive identity_held: nearest score29.7 dist10.3 area128 square plan fits house; larger NE candidate likely carriage house; GERS 2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4 v4 score 29.7 dist 10.3m area 128.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 15.0m at 297.8deg, v depth 8.6m, front at +v, centre offset (0.0,-0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002090"; NAME='Turner, John E., House'; GERS="2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4"
ANG=297.8; EAVE=7.2; TOTAL=11.0; W=15.0; D=8.6; CU=0.0; CV=-0.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.55, 0.24, 0.16, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-96.39512312,35.08313512)
FOOTPRINTS=[{'gersId': '2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4', 'version': 4, 'outline': [[-96.395203, 35.0831773], [-96.3951269, 35.0830574], [-96.3950432, 35.0830929], [-96.3951194, 35.0832129], [-96.395203, 35.0831773]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fd1186014b1958c082a2c38da58a4140455156c2491958c06c58f89fa18a414076204663481958c0d003c4c9a28a4140f840e1a2491958c07b0d66b8a68a4140fd1186014b1958c082a2c38da58a4140",-96.39512312,35.08313512)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.2,over=.65)
    s.walls(-W2*.62,W2*.62,-D2*.62,D2*.62,EAVE,TOTAL-1.6)
    s.roof_hip(-W2*.62,W2*.62,-D2*.62,D2*.62,TOTAL-1.6,TOTAL+.4,2.2,over=.5)
    # Stage 2: openings/features
    for t in (.22,.5,.78): s.win(F,t,1.6,4.1,6.4)
    s.win(F,.62,1.5,.25,3.1,'door'); s.win(F,.28,1.8,1.0,3.0)
    for seg in (Lf,Rt,Bk):
        for t in (.28,.55,.8): s.win(seg,t,1.15,1.0,3.0); s.win(seg,t,1.15,4.1,6.4)
    # Stage 3: materials/refinement
    s.box(-W2-.4,W2+.4,D2,D2+2.75,3.45,3.82,mat='roof')
    s.box(-W2-2.75,-W2,-D2,D2,3.45,3.82,mat='roof')
    for u in (-W2+.4,-W2/2,0,W2/2,W2-.4): s.column(u,D2+2.42,.55,3.5,.22)
    s.pyramid(0,D2+1.4,3.9,1.75,3.82,5.25)
    s.dormer(0,D2-2.4,'N',7.8,w=2.6,h=1.7,depth=2.2)
    s.dormer(0,-D2+2.4,'S',7.8,w=2.6,h=1.7,depth=2.2)
    s.dormer(-W2+2.4,0,'W',7.8,w=2.6,h=1.7,depth=2.2)
    s.dormer(W2-2.4,0,'E',7.8,w=2.6,h=1.7,depth=2.2)
    s.chimney(1.8,1.5,8.6,11.8,.9)
    s.steps(F,.62,w=2.6,top=.5,n=4)

    # Stage 5 fix (judge: bell-curve roof read as steep pyramid, tile
    # veranda a thin side porch, triple groups/pediment underscaled):
    # flared lower roof tier, deeper veranda with columns+buff plinths on
    # BOTH documented elevations, rusticated foundation band, dentil-eave
    # brackets, triple-window flanks, dormer double-window mullions, ridge
    # cresting. Identity/footprint held unchanged.
    s.roof_hip(-W2-.85,W2+.85,-D2-.85,D2+.85,EAVE-.3,EAVE+1.2,2.7,over=.12)
    for v in (-D2+.5,-D2/2,0,D2/2,D2-.5): s.column(-W2-2.42,v,.55,3.5,.22)
    for u in (-W2+.4,-W2/2,0,W2/2,W2-.4): s.box(u-.34,u+.34,D2+2.08,D2+2.76,0,.55,mat='accent')
    for v in (-D2+.5,-D2/2,0,D2/2,D2-.5): s.box(-W2-2.76,-W2-2.08,v-.34,v+.34,0,.55,mat='accent')
    s.box(-W2-.45,W2+.45,D2,D2+2.8,0,.32,mat='accent'); s.box(-W2-2.8,-W2,-D2,D2,0,.32,mat='accent')
    s.band(-W2,W2,-D2,D2,0,.85,mat='accent',off=.14)
    s.brackets(F,7.15,n=15); s.brackets(Lf,7.15,n=9); s.brackets(Rt,7.15,n=9)
    for t in (.22,.5,.78):
        for dt in (-.078,.078): s.win(F,t+dt,.55,4.1,6.4)
    for seg in (Lf,Rt,Bk):
        for t in (.28,.55,.8):
            for dt in (-.115,.115): s.win(seg,t+dt,.5,1.0,3.0); s.win(seg,t+dt,.5,4.1,6.4)
    s.box(-.1,.1,D2-2.52,D2-2.28,8.05,9.35,mat='trim'); s.box(-.1,.1,-D2+2.28,-D2+2.52,8.05,9.35,mat='trim')
    s.box(-W2+2.28,-W2+2.52,-.1,.1,8.05,9.35,mat='trim'); s.box(W2-2.52,W2-2.28,-.1,.1,8.05,9.35,mat='trim')
    for i in range(9): s.box(-4+i-.13,-4+i+.13,-.13,.13,TOTAL+.28,TOTAL+.68,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.0m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
