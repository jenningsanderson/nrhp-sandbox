#!/usr/bin/env python3
"""Ford House (71000457), S of Sandy Hook on Old Columbia-Covington Rd., Sandy Hook.
Evidence: c.1810 raised vernacular house, 2.5-story, ~50 ft wide incl. overhangs; 1st-story clay brick base with ~2 ft walls, upper 1.5 stories heart-pine clapboard ash-gray, composition roof, chimneys both ends; overhanging 2nd-floor porches front (west, original front facing Pearl River) and back (east, full length, handmade rails, center gate), west porch enclosed at ends leaving ~12-ft center gallery, open covered patios beneath, straight-run exterior stairs both sides to 2nd floor; east 2nd-floor windows 9/9 (4), others 3/1. Barn NW not modeled. Text+Photos PDF read/viewed.
MATCH: 90974915 score 16.2, 23.8 m from NRHP point, only house-size candidate; ML rectangle 22.5x26.3 m diagonal is oversize (porches/trees merged), model 15.2 m width per nomination inside it. Anchor unverified.
Frame: u width 15.2m at 124deg, v depth 13m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000457"; NAME="Ford House"; GERS="90974915-131d-4532-9cbb-423f64d67245"
ANG=124; EAVE=6.4; TOTAL=8.8; W=15.2; D=12.2
WALL=[0.63, 0.63, 0.59, 1]; ROOF=[0.43, 0.39, 0.37, 1]; ACCENT=[0.22, 0.26, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-89.7868036,31.0126165)
FOOTPRINTS=[
 {'gersId': '90974915-131d-4532-9cbb-423f64d67245', 'version': 4, 'outline': [[-89.7869214, 31.0126842], [-89.7868333, 31.0124976], [-89.7866858, 31.0125488], [-89.7867739, 31.0127354], [-89.7869214, 31.0126842]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000716193eb5c7256c0092d90453f033f40d7b90e7a5b7256c04b47ef0a33033f4091ce650f597256c0a39aed6536033f402b76ea805a7256c061808ea042033f40716193eb5c7256c0092d90453f033f40",-89.7868036,31.0126165)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (west front at +v)
    s.walls(-W2+1.5,W2-1.5,-D2+2.2,D2-2.2,0,2.6,mat='roof')  # clay-brick base story
    s.walls(-W2,W2,-D2+2.2,D2-2.2,2.6,EAVE)  # ash-gray clapboard upper walls
    s.roof_gable(-W2,W2,-D2+2.2,D2-2.2,EAVE,TOTAL,axis='u',over=0.55)
    # Openings/features
    FW=((-W2,D2-2.2),(W2,D2-2.2)); BW=((W2,-D2+2.2),(-W2,-D2+2.2))
    for t in (0.14,0.36,0.64,0.86):
        s.win(FW,t,0.9,3.6,5.7); s.win(BW,t,1.05,3.3,6.0)  # east 9/9 taller, west 3/1
        s.win(FW,t,0.85,0.7,2.2); s.win(BW,t,0.85,0.7,2.2)
    s.win(FW,0.5,1.3,2.7,5.4,'door'); s.win(BW,0.5,1.3,2.7,5.4,'door')
    for seg in (Lf,Rt):
        s.win(seg,0.5,0.9,3.6,5.7); s.win(seg,0.5,0.8,6.8,8.0)
    # Features/materials (stage-5)
    for sgn in (1,-1):
        v0,v1=(D2-2.2,D2) if sgn>0 else (-D2,-D2+2.2)
        s.box(-W2,W2,v0,v1,2.5,2.68,mat='trim')
        s.roof_shed_v(-W2-0.2,W2+0.2,v0,v1,5.9 if sgn>0 else 6.5,6.5 if sgn>0 else 5.9)
        for u in (-W2+0.3,-W2/2,0,W2/2,W2-0.3): s.column(u,(v0+v1)/2+sgn*0.85,0,2.5,0.13)
        if sgn<0:  # east full porch, handmade rails + center gate gap
            s.rail(((-W2,(v0+v1)/2+sgn*0.95),(-0.7,(v0+v1)/2+sgn*0.95)),2.68,3.6,n=13)
            s.rail(((0.7,(v0+v1)/2+sgn*0.95),(W2,(v0+v1)/2+sgn*0.95)),2.68,3.6,n=13)
            for u in (-0.7,0.7): s.column(u,(v0+v1)/2+sgn*0.95,2.68,3.75,0.07)
        else:
            s.rail(((-1.85,D2-0.15),(1.85,D2-0.15)),2.68,3.6,n=11)  # ~12 ft center gallery
    for (a,b) in ((-W2,-1.85),(1.85,W2)):  # enclosed west porch ends, walled front
        s.walls(a,b,D2-2.2,D2,2.6,5.9)
        s.win(((a,D2),(b,D2)),0.5,0.95,3.6,5.6)
    s.chimney(-W2-0.5,0,0,9.6,1.4,mat='roof'); s.chimney(W2+0.5,0,0,9.6,1.4,mat='roof')
    s.steps(Lf,0.5,w=1.6,top=2.6,n=9); s.steps(Rt,0.5,w=1.6,top=2.6,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
