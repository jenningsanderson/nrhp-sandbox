#!/usr/bin/env python3
"""Redwood Lodge (98000051), 907 E. 66 Ave., Gallup.
Evidence: 1931 Redwood Lodge tourist court: three one-story buildings flat asphalt roofs white cement-stucco adobe, stepped parapets, shed portals bracket supports, I/L-plan lodging wings along side/rear periphery, manager residence centre courtyard facing Route 66 with hipped office front, garages between units, large vertical sign. Photo viewed.
MATCH: score 34.3 nearest 5.7m; footprint 1453m2 is whole tourist-court complex, model is three buildings within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14m at 20deg, v depth 10m, front facade at +v, centre offset (0,10).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000051"; NAME='Redwood Lodge'; GERS="1cb848ed-a4a8-4e65-b950-64660979b210"
ANG=20; EAVE=3.6; TOTAL=4.8; W=14; D=10; CU=0; CV=10
WALL=[0.97, 0.95, 0.92, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.45, 0.22, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-108.73024293,35.53057729)
FOOTPRINTS=[
 {'gersId': '1cb848ed-a4a8-4e65-b950-64660979b210', 'version': 2, 'outline': [[-108.72986, 35.530269], [-108.729826, 35.530721], [-108.730238, 35.530741], [-108.73024, 35.530709], [-108.730323, 35.530713], [-108.730325, 35.530691], [-108.730683, 35.530709], [-108.730688, 35.530635], [-108.730421, 35.530622], [-108.730444, 35.530321], [-108.730265, 35.530312], [-108.730236, 35.530691], [-108.729911, 35.530675], [-108.729941, 35.530273], [-108.72986, 35.530269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f00000026aab706b62e5bc0938ac6dadfc3414050711c78b52e5bc074266daaeec34140f9122a38bc2e5bc0bbd23252efc34140c98e8d40bc2e5bc0b058c345eec341401021ae9cbd2e5bc0f1475167eec34140e09c11a5bd2e5bc009a4c4aeedc34140902fa182c32e5bc0b058c345eec3414019e59997c32e5bc0758e01d9ebc34140f2d3b837bf2e5bc0e144f46bebc34140cee33098bf2e5bc0e6b0fb8ee1c34140761a69a9bc2e5bc093567c43e1c341402997c62fbc2e5bc009a4c4aeedc34140677fa0dcb62e5bc004e78c28edc341409cc0745ab72e5bc0d57954fcdfc3414026aab706b62e5bc0938ac6dadfc34140',-108.73024293,35.53057729)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): white stucco, stepped parapets, bracketed shed portals, garages between units, hipped manager/office front, sign as trim panel with letter bars (teal slab/openings fixed)
    s=UVSculptor(PTS,T,_th)
    # manager residence centre, hipped office front facing road
    s.walls(U0,U1,V0,V1,0,3.7); s.roof_hip(U0,U1,V0,V1,3.7,5.3,3.4,over=0.5)
    s.win(F,0.5,1.8,0.12,2.9,'door')
    for t in (0.18,0.82): s.win(F,t,1.5,0.95,2.75,'rect')
    s.box(U0-0.4,U1+0.4,V1,V1+1.7,2.95,3.18,mat='roof')  # office portal shed
    s.brackets(((U0+0.4,V1+1.25),(U1-0.4,V1+1.25)),2.95,n=6)
    # U lodging wings (I/L plans) with stepped parapets, shed portals, garages between units
    wings=[(U0-23,U0-6,V0-19,V1-6),(U1+6,U1+23,V0-19,V1-6),(U0-23,U1+23,V0-25,V0-19)]
    for (a,b,c,d) in wings:
        s.walls(a,b,c,d,0,3.6); s.box(a-0.18,b+0.18,c-0.18,d+0.18,3.6,4.02,mat='wall')
        for i in range(4):  # stepped parapet blocks along courtyard face
            u=a+(b-a)*(i+0.5)/4; s.box(u-1.15,u+1.15,d-0.32,d+0.2,4.02,4.42,mat='wall')
    for (a,b) in ((U0-23,U0-6),(U1+6,U1+23)):
        s.roof_shed_v(a,b,V1-6.2,V1-4.35,3.35,2.9,over=0.1,mat='roof')  # shed portal
        s.brackets(((a+0.6,V1-4.8),(b-0.6,V1-4.8)),2.9,n=7)
        for i in range(4):
            u=a+2.2+i*4.1
            s.win(((a,V1-6),(b,V1-6)),(u-a)/(b-a),1.05,1.05,2.6,'rect')
            s.win(((a,V1-6),(b,V1-6)),(u+1.75-a)/(b-a),1.15,0.12,2.5,'door')
            if i<3: s.win(((a,V1-6),(b,V1-6)),(u+3.15-a)/(b-a),1.7,0.12,2.45,'door')  # garage between units
    for i in range(7):
        u=U0-19+i*6.3
        s.win(((U0-23,V0-19),(U1+23,V0-19)),(u-(U0-23))/((U1+23)-(U0-23)),1.05,1.05,2.6,'rect')
    # vertical sign: pole, trim panel, dark letter bars, cap
    s.column(CU+14.5,V1+7.5,0,8.2,0.15,mat='roof')
    s.box(CU+12.7,CU+16.3,V1+7.32,V1+7.68,5.1,8.55,mat='trim')
    s.box(CU+12.55,CU+16.45,V1+7.25,V1+7.75,8.55,8.85,mat='accent')
    for i in range(5): s.box(CU+13.35,CU+15.65,V1+7.68,V1+7.78,5.5+i*0.58,5.82+i*0.58,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.8m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
