#!/usr/bin/env python3
"""Goldfield City Hall and Fire Station (84000897), Victor Ave. and 9th St., Goldfield.
Evidence (text+photos): Two-story detached clapboard frame rectangular 25x46ft2in flat roof elongated eave brackets, large story-high double doors front NW bell tower rear SW corner, double-hung window either side doors second double window center+one each side, wood belt courses sill/window tops brackets to roof, SW wall no openings, bell tower base lookout windows three sides open belfry pyramidal roof, NE wall window+door first three second windows. Photo 1 viewed weathered clapboard, big doors, sign band, small pyramidal belfry behind.
MATCH: score39.4 dist0.6m margin13.9; footprint 14.1x8.0m vs text 14.1x7.6m excellent.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=14.1m at -32.1deg, v=8.0m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000897"; NAME='Goldfield City Hall and Fire Station'; GERS="40fba90b-9deb-4816-928a-c86b3e08a28c"
ANG=-32.1; EAVE=7.0; TOTAL=7.7; W=14.1; D=8.0
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="wood"
ANCHOR=(-105.1240475,38.718416149999996)
FOOTPRINTS=[
 {'gersId': '40fba90b-9deb-4816-928a-c86b3e08a28c', 'version': 1, 'outline': [[-105.1239542, 38.7184129], [-105.1240914, 38.7184805], [-105.1241408, 38.7184194], [-105.1240036, 38.7183518], [-105.1239542, 38.7184129]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ebcc98ddee475ac0234333f4f45b4340c02d0e1df1475ac02828452bf75b43405b0641ecf1475ac0eee7b92af55b434085a5cbacef475ac0e902a8f3f25b4340ebcc98ddee475ac0234333f4f45b4340",-105.1240475,38.718416149999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.35,W2+0.35,-D2-0.35,D2+0.35,EAVE,TOTAL,mat='roof')
    #STAGE2
    s.win(Lf,0.5,2.7,0.15,3.55,'door'); s.win(Lf,0.16,0.9,1.2,2.9); s.win(Lf,0.84,0.9,1.2,2.9)
    s.win(Lf,0.5,1.7,4.5,6.4); s.win(Lf,0.16,0.9,4.5,6.4); s.win(Lf,0.84,0.9,4.5,6.4)
    for t in (0.25,0.55,0.82): s.win(F,t,0.9,4.5,6.4)
    s.win(F,0.25,0.9,1.2,2.9); s.win(F,0.82,1.0,0.15,2.6,'door')
    #STAGE3
    s.band(-W2,W2,-D2,D2,3.75,4.1,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,6.55,6.95,mat='trim',off=0.1)
    s.brackets(Lf,7.0,n=7); s.brackets(F,7.0,n=12)
    s.box(W2-1.7,W2,-D2,-D2+1.7,7.0,8.7,mat='wall')
    s.win(((W2,-D2),(W2,-D2+1.7)),0.5,0.6,7.5,8.4)
    s.pyramid(W2-0.85,-D2+0.85,1.15,1.15,8.7,10.0,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/total 7.7m two-story, belfry 10.0m photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
