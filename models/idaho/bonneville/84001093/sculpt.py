#!/usr/bin/env python3
"""Idaho Falls Public Library (84001093), Elm and Eastern Sts., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1916 library, 1938-40 PWA remodel, one-story red brick raised basement, tripartite facade central projecting entrance pavilion, two bays each side brick piers, large metal sash units flat relieving arches terra-cotta keystones, recessed double doors brick piers, Art Deco terra-cotta, metal cornice+brick parapet, rear addition/side entrance. Photo from northwest.
MATCH: Score38.2 dist1.8m to Museum of Idaho footprint: former library now museum, identity by site; 2377m2/88m footprint is merged museum complex, historic library block inset at west end by NRHP point, additions not modelled overscaled. Rejected Trinity Church 10.7m and modern library 348m exact-name wrong building.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 62deg, model block 27.7x18.5m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001093"; NAME='Idaho Falls Public Library'; GERS="d26a18c2-ba70-4abe-b378-482aab736ec9"
ANG=62; EAVE=6.4; TOTAL=8.0
MU0=-42.6; MU1=-14.9; MV0=-23.4; MV1=-4.9; W=MU1-MU0; D=MV1-MV0
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.27, 0.25, 0.23, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0380115,43.4906519)
FOOTPRINTS=[{'gersId': 'd26a18c2-ba70-4abe-b378-482aab736ec9', 'version': 2, 'outline': [[-112.0378991, 43.4909892], [-112.0379579, 43.4910121], [-112.0380843, 43.4908407], [-112.038059, 43.4908309], [-112.038127, 43.4907385], [-112.0380953, 43.4907262], [-112.0381488, 43.4906545], [-112.0381491, 43.4906083], [-112.0381343, 43.4905689], [-112.0380966, 43.4905317], [-112.0380439, 43.4905113], [-112.0381011, 43.4904344], [-112.0381681, 43.4904606], [-112.0382104, 43.4904037], [-112.0381536, 43.4903815], [-112.0382031, 43.4903149], [-112.038116, 43.4902808], [-112.0381303, 43.4902616], [-112.0380093, 43.4902143], [-112.0376053, 43.4907591], [-112.0377274, 43.4908067], [-112.0376139, 43.4909598], [-112.0377684, 43.49102], [-112.0378002, 43.4909771], [-112.0378839, 43.4910097], [-112.0378991, 43.4909892]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a00000010c358f06c025cc03858eebbd8be4540fdc7f8e66d025cc05bb8077cd9be45406dbf21f96f025cc0db0539ded3be45406214048f6f025cc0e1ae038cd3be45400e863aac70025cc0ad31e884d0be454067e8442770025cc02a25ba1dd0be45406d18aa0771025cc04f9143c4cdbe4540cc37ec0871025cc0b5d2b540ccbe4540c6d6d8ca70025cc0a4f732f6cabe4540afc5b82c70025cc05d9324bec9be4540fd93ae4f6f025cc0c3e80313c9be4540449c983f70025cc0ac6aee8dc6be454007509d5871025cc0ff7cb669c7be45407e97080a72025cc030ab668cc5be4540610ecc1b71025cc01e882cd2c4be4540c6466aeb71025cc0ea1e7ea3c2be4540145d177e70025cc0a9ed7085c1be454026df11ba70025cc0083e61e4c0be4540681c8fbe6e025cc009449957bfbe4540006a0f2068025cc0715bb631d1be4540704a2f206a025cc02f9402c1d2be45400098214468025cc04a534ec5d7be4540a0b426cc6a025cc049d74cbed9be454011b287516b025cc0dfca6d56d8be4540e0e297b06c025cc067c2e567d9be454010c358f06c025cc03858eebbd8be4540",-112.0380115,43.4906519)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.band(MU0,MU1,MV0,MV1,EAVE,7.0,mat='wall',off=0.08)
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,6.75,mat='roof')
    # taller central entrance pavilion, stepped Art Deco parapet
    s.walls(-32.5,-25.0,MV0-1.8,MV0,0,7.5)
    s.box(-33.0,-24.5,MV0-2.1,MV0+0.2,7.5,7.85,mat='trim')
    s.box(-31.5,-26.0,MV0-1.95,MV0+0.1,7.85,TOTAL,mat='wall')
    s.box(-30.2,-27.3,MV0-2.05,MV0,7.85,TOTAL,mat='trim')
    for u in (-39,-35.5,-22,-18):
        winS(u,2.8,2.2,5.4)
        s.box(u-0.28,u+0.28,MV0-0.22,MV0,5.45,6.0,mat='trim')
        winS(u,1.6,0.35,1.35)
    for u in (-41.2,-37.2,-33.4,-24.1,-20.1,-16.2):
        s.box(u-0.35,u+0.35,MV0-0.22,MV0,1.2,EAVE,mat='wall')
    winS(-28.75,2.2,0.8,4.2,'door',v=MV0-1.8)
    winS(-28.75,2.6,4.7,6.7,v=MV0-1.8)
    for u in (-32.3,-25.2):
        s.box(u-0.42,u+0.42,MV0-2.0,MV0-1.55,0,7.5,mat='trim')
        s.cyl(u,MV0-1.95,0.16,0.8,6.9,mat='trim',seg=8)
    for v in (-19,-14,-9):
        winW(v,2.4,2.2,5.4); winE(v,2.4,2.2,5.4)
    for u in (-38,-30,-22): winN(u,2.6,2.2,5.4)
    # outset side entrance (east) with Deco trim piers
    s.walls(MU1,MU1+1.4,-16.5,-12.5,0,4.6)
    s.box(MU1,MU1+1.6,-16.8,-12.2,4.6,4.95,mat='trim')
    winE(-14.5,1.6,0.4,3.4,'door',u=MU1+1.4)
    s.band(MU0,MU1,MV0,MV1,5.8,6.4,mat='trim',off=0.14)
    s.band(MU0,MU1,MV0,MV1,0,1.2,mat='trim',off=0.1)
    s.steps(((-32,MV0-1.8),(-25.5,MV0-1.8)),0.5,w=4.2,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.0m (pavilion parapet) from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
