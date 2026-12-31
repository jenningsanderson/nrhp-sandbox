#!/usr/bin/env python3
"""Oasis Court (94000072), 363 W. 4th St., Benson.
Evidence: Oasis Court auto court: 3 one-story Pueblo Revival buildings, parapeted irregular rounded stucco walls, flat/sloped roofs, 9-light casement front, doors to sleeping rooms, beige/dark brown trim, neon sign (Section 7 + photo 1). Modelled nearest parapet building only; U-shaped sleeping building not in footprint set near point.
MATCH: only candidate near: 122.2m2 at 26.6m score 13.4; assumptive, partial complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.5m at -105.8deg, v depth 9.7m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000072"; NAME="Oasis Court"; GERS="05b97774-bfa1-4dc9-915f-2954f8df4e0e"
ANG=-105.78; EAVE=3.6; TOTAL=4.3; W=14.5; D=9.7; OX=0.0
WALL=[0.86, 0.79, 0.66, 1]; ROOF=[0.72, 0.66, 0.57, 1]; ACCENT=[0.32, 0.22, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.30084803,31.96896320)
FOOTPRINTS=[
 {'gersId': '05b97774-bfa1-4dc9-915f-2954f8df4e0e', 'version': 1, 'outline': [[-110.3008741, 31.9690513], [-110.3009081, 31.9689485], [-110.3008526, 31.9689369], [-110.3008582, 31.968911], [-110.3008163, 31.9689033], [-110.3007789, 31.9690282], [-110.3008741, 31.9690513]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a9ed708541935bc073a5f9be13f83f407f260c1442935bc01d0247020df83f40a97a432b41935bc03b63a93f0cf83f40f06ec04241935bc012bc218d0af83f40a3a6029340935bc08a7cf20b0af83f40ebb424f63f935bc0d9e66b3b12f83f40a9ed708541935bc073a5f9be13f83f40",-110.30084803,31.96896320)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2+OX,W2+OX,-D2,D2,EAVE+0.28,EAVE-0.02,over=0.12)
    for t in (0.3,0.54,0.78): s.win(F,t,1.05,1.05,2.7)  # 9-light casements, one per room bay
    s.win(F,0.93,0.8,1.05,2.7)
    s.win(Lf,0.333,0.95,1.05,2.75); s.win(Rt,0.333,0.95,1.05,2.75)
    s.win(Lf,0.667,0.95,1.05,2.75); s.win(Rt,0.667,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    for t in (0.16,0.42,0.66): s.win(F,t,1.0,0.2,2.35,'door')  # sleeping-room doors
    # irregular rounded parapet: stucco ring + undulating front segments + rounded corners
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.5,mat='wall',off=0.15)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.3,mat='accent',off=0.1)  # dark-brown trim line
    for i,hh in enumerate((4.25,4.6,4.85,4.6,4.9,4.55,4.25)):
        u0=-W2+i*(W/7); s.box(u0,u0+W/7+0.02,D2-0.2,D2+0.2,EAVE,hh,mat='wall')
    for u in (-W2,W2):
        for v in (-D2,D2): s.cyl(u,v,0.42,0,EAVE+0.35,mat='wall',seg=10)
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,EAVE-0.05,EAVE+0.16,mat='roof')  # rolled composition, pale
    # neon sign panel mounted on the front parapet (lettering not modelled), supports to parapet
    for u in (-2.4,2.4): s.column(u,D2+0.32,EAVE+0.3,EAVE+1.0,0.07,mat='accent')
    s.box(-3.4,3.4,D2+0.18,D2+0.48,EAVE+0.95,EAVE+2.05,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
