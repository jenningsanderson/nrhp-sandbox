#!/usr/bin/env python3
"""Holy Resurrection Orthodox Church (79000196), Petrograd St., Berlin.
Evidence: Two-story woodframe on granite foundation, 36x63ft excluding entrance/stair, white clapboards/trim, green asphalt gable-on-hip roof, polygonal convex altar roof rear, six gold metal onion domes with gold crosses plus two roof crosses, projecting gabled portico/belfry front with triptych arched windows, four entrance doors, wide exterior stair parallel to wall, side windows small/regular/triple/small. Photos 1+3 viewed (southwest side, side+front southeast).
MATCH: confident: score55.2 margin, dist9.8m, exact name match, 209m2 vs 36x63ft=211m2 nomination dimensions. GERS 87601cfc-e29e-4caa-890b-c05b4f8154fe v5 score 55.2 dist 9.8m area 209.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -18deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="79000196"; NAME='Holy Resurrection Orthodox Church'; GERS="87601cfc-e29e-4caa-890b-c05b4f8154fe"
ANG=-18; EAVE=7.4; TOTAL=11.0
WALL=[0.95, 0.94, 0.91, 1]; ROOF=[0.24, 0.42, 0.3, 1]; ACCENT=[0.85, 0.65, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1911477,44.4681134)
FOOTPRINTS=[{'gersId': '87601cfc-e29e-4caa-890b-c05b4f8154fe', 'version': 5, 'outline': [[-71.1912735, 44.4681998], [-71.19132, 44.4680951], [-71.1911418, 44.4680548], [-71.1911285, 44.4680847], [-71.1910674, 44.4680709], [-71.1910481, 44.4681145], [-71.1911081, 44.4681281], [-71.1910943, 44.4681592], [-71.1912735, 44.4681998]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dac534d33dcc51c0337f96f8ed3b464087c43d963ecc51c07cf54c8aea3b464082f9d0aa3bcc51c02f5e3d38e93b4640593508733bcc51c005210f33ea3b46403b95c2723acc51c0cada4bbfe93b4640a15dcf213acc51c046240a2deb3b46400be0771d3bcc51c058eb1f9feb3b4640ee3c96e33acc51c028a902a4ec3b4640dac534d33dcc51c0337f96f8ed3b4640",-71.1911477,44.4681134)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.5,2.5,-6,6,0,7.4); s.roof_hip(-12.5,2.5,-6,6,7.4,11.0,5)
    s.walls(2.5,7.5,-2.6,2.6,0,6.2); s.roof_gable(2.5,7.5,-2.6,2.6,6.2,8.8,axis='u')  # portico/belfry
    s.cyl(-11,0,4.2,0,7.8,seg=8)  # polygonal altar end
    for seg in [((-12.5,-6),(2.5,-6)),((-12.5,6),(2.5,6))]:
        for t,w in [(0.12,0.8),(0.38,1.0),(0.62,2.2),(0.88,0.8)]:
            s.win(seg,t,w,3.4,6.2); s.win(seg,t,0.8,0.8,2.2)
    F=((7.5,-2.6),(7.5,2.6))
    s.win(F,0.5,2.2,1.8,4.6,'door')
    for t in (0.3,0.5,0.7): s.win(F,t,0.55,5.2,7.0,'arch')
    for t in (0.3,0.7): s.win(((-12.5,-3),(-12.5,3)),t,0.8,3.6,6.0)
    s.band(-12.5,2.5,-6,6,0,1.6,mat='accent',off=0.07)
    for (u,v,r,h) in [(-11,0,1.5,10.2),(-5,0,1.9,11.6),(0.5,0,1.5,10.4),(5,0,1.3,9.2),(-8,-3.5,0.95,9.4),(-8,3.5,0.95,9.4)]:
        s.cyl(u,v,r*0.62,h-1.6,h,seg=8); s.cone(u,v,r,h,h+1.9,mat='accent',seg=8)  # six gold onion domes (conical approx)
        s.box(u-0.07,u+0.07,v-0.07,v+0.07,h+1.9,h+2.7,mat='accent'); s.box(u-0.35,u+0.35,v-0.07,v+0.07,h+2.25,h+2.45,mat='accent')
    s.steps(((7.5,-2.6),(7.5,2.6)),0.5,w=3.4,top=1.8,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
