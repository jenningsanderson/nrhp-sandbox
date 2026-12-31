#!/usr/bin/env python3
"""Purnell, James C., House (90001077), 504 Summit St., Winona.
Evidence: Greek Revival/Italianate I-house, 2-story frame weatherboard, slate roof, brick piers, 3x1 bay eave-oriented central-hall single-pile; central 1-bay pedimented tetrastyle portico, 4 colossal Greek Doric columns, bracketed frieze, circular jigsaw ventilator in tympanum; recessed paired doors + transom + sidelights; paired floor-length 4/4 windows with pedimented lintels + louvered blinds both levels flanking; upper central door onto 1-bay balcony with scroll brackets + jigsaw balustrade; bracketed cornice incomplete returns; 2 interior stuccoed chimneys; 1-story gabled rear wing, 2-story hipped west addition, kitchen via covered walkway. Text+Photos PDF read/viewed.
MATCH: 9ade911f score 37.9, 2.1 m from NRHP point, OSM outline 19.2x21.8 m includes rear wing + west addition; main I-house + simplified additions modeled inside it.
Frame: u width 15m at 180deg, v depth 8.5m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001077"; NAME="Purnell, James C., House"; GERS="9ade911f-a4c6-4ce9-8a7b-65b97decc49f"
ANG=180; EAVE=7.0; TOTAL=9.6; W=15; D=8.5
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.24, 0.3, 0.26, 1]; TEXTURE="weatherboard"
ANCHOR=(-89.7347707,33.4831967)
FOOTPRINTS=[
 {'gersId': '9ade911f-a4c6-4ce9-8a7b-65b97decc49f', 'version': 1, 'outline': [[-89.7346916, 33.4833144], [-89.7348116, 33.4833228], [-89.7348224, 33.4832169], [-89.7348696, 33.4832202], [-89.7348756, 33.4831606], [-89.7348158, 33.4831564], [-89.7348184, 33.4831306], [-89.7347501, 33.4831258], [-89.734748, 33.4831469], [-89.7346753, 33.4831417], [-89.7346683, 33.483211], [-89.7347019, 33.4832133], [-89.7346916, 33.4833144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000057a9ea2f056f56c0cad70a3fddbd40402cae3b27076f56c0a1b48185ddbd404091178854076f56c0f02f270ddabd4040c6b4801a086f56c01fe2d528dabd40403728ab33086f56c09ddbdf34d8bd40406265d938076f56c0326da411d8bd4040f01fc143076f56c033593739d7bd4040e58e4825066f56c04b6df310d7bd40404ab3791c066f56c0f754f3c1d7bd404075ab8ceb046f56c0bb6a5496d7bd40401b7a30ce046f56c0a208a9dbd9bd4040c8331e5b056f56c0023ff4eed9bd404057a9ea2f056f56c0cad70a3fddbd4040",-89.7347707,33.4831967)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (south front at +v)
    s.walls(-W2,W2,-D2,D2,0.6,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)  # eave-oriented I-house gable
    s.walls(-3.5,3.5,-D2-8.5,-D2,0.5,3.9)  # rear wing
    s.roof_gable(-3.5,3.5,-D2-8.5,-D2,3.9,6.1,axis='v',over=0.4)
    s.walls(W2,W2+4.2,-3,3,0.5,6.4)  # west addition (u positive = west)
    s.roof_hip(W2,W2+4.2,-3,3,6.4,8.4,inset=2.2,over=0.4)
    # Openings/features
    for t in (0.14,0.3,0.7,0.86):  # paired floor-length 4/4, pedimented lintels, blinds
        s.win(F,t,1.05,0.95,4.0); s.win(F,t,1.05,4.45,6.75)
        u=-W2+15*t
        for hh in (4.02,6.77): s.box(u-0.72,u+0.72,D2-0.05,D2+0.22,hh,hh+0.2,mat='trim')
        for du in (-0.82,0.82): s.box(u+du-0.24,u+du+0.24,D2-0.04,D2+0.1,0.95,4.0,mat='accent')
    s.win(F,0.5,1.9,0.7,3.7,'door'); s.win(F,0.5,1.4,4.4,6.7,'door')
    for seg in (Lf,Rt):
        s.win(seg,0.5,1.0,1.2,3.8); s.win(seg,0.5,1.0,4.6,6.6)
    for t in (0.25,0.5,0.75): s.win(((-3.5,-D2-8.5),(3.5,-D2-8.5)),t,1.0,1.2,3.4)
    # Features/materials (stage-5)
    for u in (-2.7,-0.9,0.9,2.7): s.column(u,D2+2.3,0.65,7.05,0.33)  # 4 colossal Doric
    s.box(-3.7,3.7,D2-0.1,D2+2.9,7.05,7.55,mat='trim')  # bracketed frieze/entablature
    s.brackets(((-3.7,D2+2.9),(3.7,D2+2.9)),7.05,n=11)
    s.roof_gable(-3.7,3.7,D2-0.1,D2+2.9,7.55,8.95,axis='v',over=0.22,mat='roof',gable='trim')  # distinct pediment
    s.win(((-3.7,D2+2.9),(3.7,D2+2.9)),0.5,0.9,7.8,8.7,'disc')  # circular jigsaw ventilator
    s.box(-1.5,1.5,D2,D2+1.5,4.05,4.2,mat='trim')  # balcony
    s.rail(((-1.5,D2+1.45),(1.5,D2+1.45)),4.2,5.05,n=13)  # jigsaw balustrade
    for u in (-1.25,0,1.25): s.box(u-0.09,u+0.09,D2+0.9,D2+1.4,3.55,4.05,mat='trim')  # scroll brackets
    for seg in (((-3.5,-D2-8.5),(3.5,-D2-8.5)),((W2+4.2,-3),(W2+4.2,3))):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.3,3.6)
    s.box(-1.1,1.1,-D2-11.5,-D2-8.5,2.9,3.15,mat='roof')  # kitchen covered walkway
    for v in (-D2-11.2,-D2-9.8):
        s.column(-0.95,v,0,2.9,0.09); s.column(0.95,v,0,2.9,0.09)
    s.brackets(F,6.95,n=13); s.band(-W2,W2,-D2,D2,6.72,7.0,mat='trim')
    s.chimney(-4.6,0,8.4,10.5,0.85); s.chimney(4.6,0,8.4,10.5,0.85); s.chimney(0,-D2-5,5.2,7.2,0.75)
    s.steps(F,0.5,w=2.8,top=0.65,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
