#!/usr/bin/env python3
"""US Post Office--Alamogordo (00000510), 1101 New York Ave., Alamogordo.
Evidence: 1938 two-story Spanish-Pueblo Revival post office/federal building, stucco rounded edges, stepped parapets, vigas/canales, east entrance portale with three arches, five second-story bays above portale, south elevation eight bays, square tower at NE of south mass, carved wood doors, 4/4 windows. Photos 1-4 viewed.
MATCH: score 90.0 point-in-footprint; footprint includes 1961/1986 rear additions, model is 1938 main mass within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32m at -90deg, v depth 30m, front facade at +v, centre offset (0,0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000510"; NAME='US Post Office--Alamogordo'; GERS="fc7ca587-2076-411e-9488-bddd09bb16e4"
ANG=-90; EAVE=8.0; TOTAL=9.0; W=32; D=30; CU=0; CV=0
WALL=[0.93, 0.89, 0.8, 1]; ROOF=[0.62, 0.57, 0.49, 1]; ACCENT=[0.2, 0.14, 0.09, 1]; TEXTURE='stucco'
ANCHOR=(-105.95948466,32.90096429)
FOOTPRINTS=[
 {'gersId': 'fc7ca587-2076-411e-9488-bddd09bb16e4', 'version': 4, 'outline': [[-105.9592299, 32.9008831], [-105.9592579, 32.9008827], [-105.9592623, 32.9010763], [-105.9595078, 32.9010724], [-105.9595095, 32.9011501], [-105.9596275, 32.9011483], [-105.9596251, 32.9010425], [-105.9596505, 32.9010421], [-105.9596487, 32.9009655], [-105.9596261, 32.9009659], [-105.9596254, 32.9009344], [-105.9594591, 32.900937], [-105.959458, 32.9008852], [-105.9595208, 32.9008842], [-105.9595184, 32.9007772], [-105.9592276, 32.9007818], [-105.9592299, 32.9008831]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000001a76ce05647d5ac072022e23507340407f3b3f7b647d5ac01e04d31f507340404ab2b38d647d5ac0b0d9db775673404071506793687d5ac003aa245756734040e2ac889a687d5ac0c124f0e258734040e73576896a7d5ac04aacd6d358734040ed3a657f6a7d5ac02ee7525c55734040c345eee96a7d5ac0dae8f75855734040888961e26a7d5ac082a966d652734040d5f896836a7d5ac0d6a7c1d9527340404c5aa7806a7d5ac0b2eb83d151734040601624c7677d5ac0d06053e751734040adf886c2677d5ac0a7b9cb34507340403cf5edc9687d5ac0d73d682c5073404041fadcbf687d5ac0c17dd3aa4c734040ebda28fc637d5ac07fea69d14c7340401a76ce05647d5ac072022e2350734040',-105.95948466,32.90096429)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): projecting 3-arch portale mass with vigas/flanking arches, stepped parapets, taller square tower, tall 4/4 windows, stepped T-plan rear additions traced, rear/party window rows removed, dark glazing
    s=UVSculptor(PTS,T,_th)
    # T-plan main mass (2 storey) + stepped rear additions (1 storey), traced outline
    s.walls(U0,U1,V0+9,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0+8.85,V1+0.15,EAVE,TOTAL,mat='wall')  # parapet cap, stucco not slab band
    s.walls(U0,U0+20,V0,V0+9,0,4.2); s.box(U0-0.1,U0+20.1,V0-0.1,V0+9,4.2,4.55,mat='wall')
    s.walls(U0+20,U1,V0+4,V0+9,0,4.2); s.box(U0+20,U1+0.1,V0+3.9,V0+9,4.2,4.55,mat='wall')
    # projecting east portale: solid arcade mass, 3 arches, roof + vigas
    s.walls(CU-9,CU+9,V1,V1+3.4,0,4.3)
    s.box(CU-9.3,CU+9.3,V1-0.2,V1+3.7,4.3,4.65,mat='wall')
    PF=((CU-9,V1+3.4),(CU+9,V1+3.4))
    for t in (0.22,0.5,0.78): s.win(PF,t,2.6,0.15,3.7,'arch')
    for t in (0.06,0.94): s.win(PF,t,0.8,1.2,2.9,'arch')  # small flanking arches
    for i in range(9): s.box(CU-8+i*2-0.13,CU-8+i*2+0.13,V1+3.4,V1+4.15,3.95,4.2,mat='accent')  # vigas
    s.win(F,0.5,1.9,0.15,3.0,'door')
    # tall 4/4 windows: 5 above portale, 8-bay south side, sparse north, none rear
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.05,4.9,7.4,'rect')
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.93): s.win(Lf,t,0.95,4.9,7.4,'rect'); s.win(Lf,t,0.95,0.9,3.3,'rect')
    for t in (0.12,0.32): s.win(Rt,t,0.95,4.9,7.4,'rect')  # main mass only; detached rear panel removed
    for u in (CU-8.6,CU-3.0,CU+3.0,CU+8.6): s.box(u-0.55,u+0.55,V1+3.4,V1+4.05,0,4.3,mat='wall')  # projecting portale piers, arches recessed between
    # stepped parapets + square tower (taller, small openings, stepped cap)
    for i,h in enumerate((9.0,9.7,10.4,9.7,9.0)):
        s.box(U0+i*6.4,U0+(i+1)*6.4,V1-0.35,V1+0.15,TOTAL,h,mat='wall')
    s.walls(U1-4.6,U1,V1-5.2,V1,0,11.6)
    s.box(U1-4.9,U1+0.3,V1-5.5,V1+0.3,11.6,12.05,mat='wall')
    s.win(F,0.93,0.8,9.6,11.1,'rect'); s.win(Rt,0.9,0.8,9.6,11.1,'rect')
    for u in (U0+1.2,U1-1.2): s.box(u-0.16,u+0.16,V1,V1+0.85,7.35,7.6,mat='accent')  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
