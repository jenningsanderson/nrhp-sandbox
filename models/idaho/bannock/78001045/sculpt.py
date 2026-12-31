#!/usr/bin/env python3
"""Trinity Episcopal Church (78001045), 248 N. Arthur St., Pocatello, Idaho.
Evidence read/viewed: Stone Gothic parish church, L-shaped plan, 92ft clapboard bell tower with spire (28.0m total), tower rises from two buttress-like piers framing stained-glass window, dormers trefoil stained glass (triangular dormers in photo), stick ornament wing gable, lancets, altar window. Photo: tower right, nave center with triangular dormers, wing left.
MATCH: Chosen d5982d5d v2 score90 point-in-footprint area506m2 L outline; model nave+wing+tower inset in L, not full rect. Rejected 0834b95f large neighbor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.7deg, W=34.2m D=24.9m center offset CU=-1.0 CV=-1.9. Nave along u, tower +u end, wing -u/+v; spire + cross.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001045"; NAME='Trinity Episcopal Church'; GERS="d5982d5d-1218-4494-b1cd-222f296dff33"
ANG=39.7; EAVE=7.4; TOTAL=28.0; W=34.2; D=24.9; CU=-1.0; CV=-1.9
WALL=[0.57, 0.51, 0.45, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="ashlar"
ANCHOR=(-112.452949108,42.862996442)
FOOTPRINTS=[
 {'gersId': 'd5982d5d-1218-4494-b1cd-222f296dff33', 'version': 2, 'outline': [[-112.4530037, 42.8630869], [-112.4530977, 42.8630293], [-112.4530446, 42.8629827], [-112.4531494, 42.8629185], [-112.4530885, 42.8628651], [-112.4529594, 42.8629442], [-112.4528768, 42.8628719], [-112.452685, 42.8629894], [-112.452875, 42.863156], [-112.4529284, 42.8631233], [-112.452806, 42.8630161], [-112.4528748, 42.8629739], [-112.4530037, 42.8630869]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e31d3b03fe1c5cc0928daca1796e454024d97e8dff1c5cc0b17e7dbe776e45404828c7aefe1c5cc0c4c19437766e4540ee4c5766001d5cc0834e081d746e4540666ce866ff1c5cc00dae145d726e45409c5a6c49fd1c5cc0eea29ef4746e45407f47f9eefb1c5cc096911f96726e4540f29881caf81c5cc0b7e5c86f766e4540448b6ce7fb1c5cc04fac53e57b6e45407f5b66c7fc1c5cc032f504d37a6e4540af5b04c6fa1c5cc0f3b5c24f776e4540afcb95e6fb1c5cc09ae6c2ed756e4540e31d3b03fe1c5cc0928daca1796e4540",-112.452949108,42.862996442)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0+7,u1-5.5,CV-6.5,CV+3.5,0,EAVE)
    s.roof_gable(u0+7,u1-5.5,CV-6.5,CV+3.5,EAVE,12.2,axis='u',over=0.4)
    s.walls(u0+1,u0+11,CV+1,CV+10,0,EAVE-0.7)
    s.roof_gable(u0+1,u0+11,CV+1,CV+10,EAVE-0.7,11.2,axis='v',over=0.4)
    s.walls(u1-6.0,u1-0.5,CV-5.5,CV+0.5,0,13.5)
    s.walls(u1-5.5,u1-1.0,CV-5.0,CV+0.0,13.5,18.5,mat='trim')
    s.cone(u1-3.25,CV-2.5,3.0,18.5,26.8,mat='roof',seg=8)
    F=((u1-0.5,CV-5.5),(u1-0.5,CV+0.5)); s.win(F,0.5,1.6,0.3,4.4,'gothic')
    s.win(F,0.5,1.7,6.2,10.6,'gothic')
    s.win(((u1-1.0,CV-5.0),(u1-1.0,CV+0.0)),0.5,1.5,14.2,17.8,'gothic')
    for i in range(4):
     t=(i+0.5)/4; s.win(((u0+7,CV-6.5),(u1-5.5,CV-6.5)),t,1.05,1.8,5.6,'gothic')
    for t in (0.3,0.55,0.8): s.win(((u0+1,CV+1),(u0+11,CV+1)),t,1.05,1.8,5.4,'gothic')
    s.win(((u0+1,CV+1),(u0+1,CV+10)),0.5,1.8,6.4,9.2,'disc')
    s.box(u1-3.35,u1-3.15,CV-2.6,CV-2.4,26.8,TOTAL,mat='trim')
    s.box(u1-3.7,u1-2.8,CV-2.6,CV-2.4,27.45,27.65,mat='trim')
    for uu in (CU-4.5,CU-0.5,CU+3.5): s.pyramid(uu,CV-5.2,1.05,1.15,8.6,10.1,mat='roof')
    for vv in (CV-5.9,CV+0.9): s.box(u1-1.1,u1-0.1,vv-0.45,vv+0.45,0,7.5,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 28.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
