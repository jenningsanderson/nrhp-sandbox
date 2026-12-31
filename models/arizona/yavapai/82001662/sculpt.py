#!/usr/bin/env python3
"""Clark Memorial Clubhouse (82001662), Off N. 9th St., Clarkdale.
Evidence: 1926 Spanish Colonial Revival/Neo-Classical clubhouse, buff stucco, Spanish tile hipped/shed roofs, 3 elements: north Gymnasium/Auditorium 133x62ft 1.5-story with recessed 3-arch arcade, flankers with round windows/balconets, 6 pilaster bays N/S; lower connector; south Men's Lounge with 3x1-bay hipped portico on 4 piers + 3 round arches. West elevation panorama viewed.
MATCH: score115 point-in + name-sim1.00, 1293m2 complex plan. identity confident: point-in-footprint + exact name. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 7.9deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="82001662"; NAME="Clark Memorial Clubhouse"; GERS="a1d2c1bf-88d4-49ed-af07-bb932243af43"
ANG=7.9; EAVE=7.5; TOTAL=9.8
WALL=[0.85, 0.76, 0.62, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.05634274,34.77216609)
FOOTPRINTS=[{'gersId': 'a1d2c1bf-88d4-49ed-af07-bb932243af43', 'version': 2, 'outline': [[-112.0565733, 34.7723506], [-112.0566326, 34.7723437], [-112.0566081, 34.7722004], [-112.0565485, 34.7722073], [-112.0565457, 34.7721908], [-112.0563343, 34.7722152], [-112.0563075, 34.7720586], [-112.0563719, 34.7720512], [-112.0563572, 34.771965], [-112.0562935, 34.7719723], [-112.0562753, 34.7718652], [-112.0561479, 34.7718799], [-112.0561664, 34.7719881], [-112.0561478, 34.7719902], [-112.0561625, 34.7720764], [-112.0561804, 34.7720744], [-112.0562096, 34.7722454], [-112.0561607, 34.7722511], [-112.0561852, 34.7723944], [-112.0562617, 34.7723856], [-112.0562641, 34.7723998], [-112.0565755, 34.7723639], [-112.0565733, 34.7723506]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000ea549ee59e035cc0e3056c62dc624140cc3857de9f035cc0c5628a28dc624140148c94779f035cc0a4fa7376d7624140d388997d9e035cc0c19d55b0d7624140af0edb719e035cc0d322ec25d762414028092efb9a035cc0afbc9af2d762414040c1c58a9a035cc03bccf2d0d262414075bae2989b035cc0356bdf92d262414039b93a5b9b035cc00d54c6bfcf6241408d5e0d509a035cc07ef502fdcf624140a544b7039a035cc0d375977acc6241404d8f5ced97035cc04a78e7f5cc62414094c8f43a98035cc05a338d81d0624140832ff1ec97035cc08fea2a93d0624140be30992a98035cc0b8014466d3624140472bad7598035cc0170a7d55d3624140296e26f098035cc044bef0efd862414083740c2398035cc06766c11fd96241403b21cf8998035cc089ced7d1dd6241401c61acca99035cc05ff30588dd624140175cbdd499035cc0ee3724ffdd6241404f90d8ee9e035cc0368efdd1dc624140ea549ee59e035cc0e3056c62dc624140",-112.05634274,34.77216609)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing
    s.walls(-23.5,17.8,7.0,23.0,0,7.5); s.roof_hip(-23.5,17.8,7.0,23.0,7.5,9.8,inset=5.0,over=0.4)
    s.walls(-4.4,1.5,-21.8,7.0,0,4.6); s.roof_hip(-4.4,1.5,-21.8,7.0,4.6,6.0,inset=2.0,over=0.35)
    s.walls(1.5,15.0,-33.8,-12.1,0,5.2); s.roof_hip(1.5,15.0,-33.8,-12.1,5.2,7.4,inset=4.0,over=0.4)
    s.box(-1.5,1.5,-29.0,-17.0,0,0.35,mat='trim'); s.roof_hip(-1.5,1.5,-29.0,-17.0,4.6,5.6,inset=1.0,over=0.3)
    for v in (-28.2,-24.6,-21.0,-17.8): s.box(-1.35,-0.75,v-0.3,v+0.3,0.35,4.6,mat='wall')
    # Stage 2: openings/features
    GW=((-23.5,23.0),(-23.5,7.0)); GN=((-23.5,23.0),(17.8,23.0)); GS=((17.8,7.0),(-23.5,7.0))
    for t in (0.38,0.5,0.62): W_(GW,t,1.9,0.2,4.6,'arch')
    for t in (0.14,0.86): W_(GW,t,1.1,3.4,5.4,'arch')
    for t in (0.10,0.26,0.42,0.58,0.74,0.90):
     W_(GN,t,1.7,1.6,4.8); W_(GS,t,1.7,1.6,4.8)
    MW=((1.5,-12.1),(1.5,-33.8)); ME=((15.0,-33.8),(15.0,-12.1)); MS=((15.0,-33.8),(1.5,-33.8))
    for t in (0.35,0.5,0.65): W_(MW,t,1.8,0.35,4.2,'arch')
    for t in (0.2,0.5,0.8): W_(ME,t,1.4,1.4,3.9); W_(MS,t,1.4,1.4,3.9)
    CW=((-4.4,7.0),(-4.4,-21.8))
    for t in (0.2,0.45,0.7,0.9): W_(CW,t,1.2,1.2,3.6)
    # Stage 3: materials/refinement
    for t in (0.10,0.26,0.42,0.58,0.74,0.90):
     u=-23.5+41.3*t; s.box(u-1.1,u+1.1,22.95,23.2,0,7.5,mat='trim'); s.box(u-1.1,u+1.1,6.8,7.05,0,7.5,mat='trim')
    s.rail(((-23.7,9.2),(-23.7,11.0)),3.2,3.95,n=4); s.rail(((-23.7,19.0),(-23.7,20.8)),3.2,3.95,n=4)
    s.band(-23.5,17.8,7.0,23.0,7.05,7.5,mat='trim',off=0.1); s.band(1.5,15.0,-33.8,-12.1,4.8,5.2,mat='trim',off=0.1)
    s.box(-23.65,-23.45,13.2,16.8,5.6,6.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 9.8m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
