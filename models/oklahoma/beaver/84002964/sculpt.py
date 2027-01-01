#!/usr/bin/env python3
"""Beaver County Courthouse (84002964), Off US 270, Beaver City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1926 two-story square red brick courthouse, 75 ft square, nine bays each elevation, flat roof, triple-hung single-light windows, three rounded-arch windows above south entrance, stone sills/fascia painted white, east entrance recessed rounded arch, south entrance flat porch, metal/glass doors twin sidelights, 5 ft yellow-brick water table, bricked basement windows, continuous stone sill molding; photo viewed.
MATCH: score 115 point-in-footprint+exact name, area 922.8 bbox 42.7x31.3 includes west annex/appendages; modelled 75 ft square main block + lower west annex; identity confident, footprint complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 22.9m, v north depth 22.9m, centre offset (6.1,0.1) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002964"; NAME="Beaver County Courthouse"; GERS="75d4eb24-c2a9-4272-bbfe-2db46f317fca"
ANG=0.0; EAVE=9.2; TOTAL=10.0; W=22.9; D=22.9; CU=6.1; CV=0.1
WALL=[0.52, 0.29, 0.22, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-100.52163264,36.81591352)
FOOTPRINTS=[
 {'gersId': '75d4eb24-c2a9-4272-bbfe-2db46f317fca', 'version': 2, 'outline': [[-100.5215794, 36.8160292], [-100.5216801, 36.8160305], [-100.5216807, 36.8160009], [-100.5217391, 36.8160017], [-100.5217393, 36.8159913], [-100.5218459, 36.8159927], [-100.5218466, 36.8159592], [-100.5219136, 36.8159601], [-100.5219142, 36.8159305], [-100.5218769, 36.81593], [-100.5218792, 36.8158135], [-100.521693, 36.8158112], [-100.5216942, 36.8157494], [-100.5215135, 36.8157471], [-100.5215127, 36.8157869], [-100.5214777, 36.8157865], [-100.5214773, 36.8158062], [-100.5214647, 36.815806], [-100.5214632, 36.8158852], [-100.5214354, 36.8158848], [-100.5214347, 36.8159236], [-100.5214623, 36.8159239], [-100.5214608, 36.8160014], [-100.5215421, 36.8160024], [-100.5215421, 36.8159984], [-100.52158, 36.8159989], [-100.5215794, 36.8160292]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000001b51908e612159c0604a13a573684240561eee34632159c0ee04fbaf73684240155d7237632159c0d780adb772684240d9e2642c642159c07e7d63be726842406da23b2d642159c007a92567726842404f8358ec652159c02b23e47272684240d82148ef652159c0676fdf59716842409cd54c08672159c0a22b6c61716842405a14d10a672159c08ba71e69706842406c825e6e662159c0a3e9ec64706842409c1d0478662159c05111a7936c6842405663096b632159c0f2da5b806c684240d3e01170632159c0a65df1796a6842400abb287a602159c04727a6666a684240b7bccd76602159c0ab0084b46b684240f9c500e45f2159c0580229b16b684240cf4653e25f2159c0e06f6a566c6842402e217aad5f2159c0b7f0bc546c68424052842fa75f2159c02ca51ded6e684240827e95325f2159c0d9a6c2e96e684240f9dfa52f5f2159c06d043d2f70684240342669a35f2159c02c43c1317068424058891e9d5f2159c0bf3edfbb726842402ebf1df2602159c090ba42c4726842402ebf1df2602159c04ecbb4a272684240da8f1491612159c03689e6a6726842401b51908e612159c0604a13a573684240",-100.52163264,36.81591352)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='wall')
    # lower west annex, reduced and windowed (not a blank dominant slab)
    s.walls(-22.0,U0-0.2,CV-8,CV+5,0,4.6)
    s.box(-22.0,U0-0.2,CV-8,CV+5,4.6,5.0,mat='roof')
    AF=((-22.0,CV-8),(U0-0.2,CV-8)); AB=((U0-0.2,CV+5),(-22.0,CV+5)); AL=((-22.0,CV+5),(-22.0,CV-8))
    for seg in (AF,AB):
     for t in (0.18,0.42,0.66,0.88): s.win(seg,t,1.1,1.6,3.6)
    for t in (0.3,0.7): s.win(AL,t,1.1,1.6,3.6)
    # documented nine bays on each elevation
    for seg in (F,Bk,Lf,Rt):
     for i in range(9):
      t=(i+0.5)/9
      if not (seg is F and i==4): s.win(seg,t,1.05,1.9,4.1)
      if not (seg is F and i in (3,4,5)): s.win(seg,t,1.05,5.3,7.9)
      s.win(seg,t,0.85,0.35,1.15)  # basement windows
    for t in (0.42,0.5,0.58): s.win(F,t,1.15,5.2,7.9,'arch')
    s.win(F,0.5,2.2,0.1,3.3,'door')
    # east recessed rounded-arch entrance with sidelights
    s.box(U1-0.05,U1+0.14,CV-1.7,CV+1.7,0,4.1,mat='trim')
    s.win(Rt,0.5,1.9,0.1,3.7,'arch')
    s.win(Rt,0.435,0.55,0.8,3.0); s.win(Rt,0.565,0.55,0.8,3.0)
    s.band(U0,U1,V0,V1,8.45,8.85,mat='trim',off=0.10)
    s.band(U0,U1,V0,V1,7.95,8.2,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,0,1.5,mat='accent',off=0.06)
    s.band(U0,U1,V0,V1,1.75,1.95,mat='trim',off=0.07)
    # flat recessed south porch slab, no overstated columns
    s.box(CU-2.6,CU+2.6,V0-1.15,V0,3.55,3.85,mat='trim')
    s.box(CU-2.6,CU-2.35,V0-1.15,V0,0,3.55,mat='wall')
    s.box(CU+2.35,CU+2.6,V0-1.15,V0,0,3.55,mat='wall')
    s.steps(F,0.5,w=3.0,top=0.45,n=3); s.steps(Rt,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
