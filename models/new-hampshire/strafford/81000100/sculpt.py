#!/usr/bin/env python3
"""Strafford County Farm (81000100), County Farm Rd., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
Alms House: large 3-story brick, full basement+attic, U plan, main block approx 140x40 ft, wings 102x38 ft, gabled roof large center gable front, two double-window hipped dormers main, four single gabled dormers each wing, main 19x5 bays, 6/6 sash granite footings, center entrance hipped portico; 1964 one-story kitchen/dining infill between wings, 1970 nursing home in front (not modelled), House of Correction/boiler/laundry/barns are separate contributing buildings not modelled. Photo viewed: distant brick U complex on hill, gabled wings, chimneys, dormers.
MATCH: Top candidate 192b7984 score 90 point-in-footprint area 1332.2 m2, 44.4x42.9 m U/complex outline matching Alms House main+wings+infill; confident for Alms House. Rejected 1eaf62dc correctional facility 8245 m2 and overlapping 4f9ffd96 wing duplicate.
Anchor = footprint ring vertex-mean (-70.9413566,43.2176601), never NRHP point.
Frame: u at 75.7 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="81000100"; NAME="Strafford County Farm"; GERS="192b7984-b39d-4b17-b66d-5d65ea0a6328"
ANG=75.7; EAVE=11.0; TOTAL=14.6
WALL=[0.58, 0.36, 0.29, 1]; ROOF=[0.33, 0.32, 0.31, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-70.9413566,43.2176601)
FOOTPRINTS=[{'gersId': '192b7984-b39d-4b17-b66d-5d65ea0a6328', 'version': 1, 'outline': [[-70.9412838, 43.2174125], [-70.9412405, 43.2174045], [-70.9412134, 43.217482], [-70.9411704, 43.2176053], [-70.941156, 43.217647], [-70.941152, 43.2176584], [-70.9411289, 43.2176541], [-70.9410901, 43.2177653], [-70.9412645, 43.2177976], [-70.9412583, 43.2178156], [-70.9413155, 43.2178269], [-70.9413594, 43.2178349], [-70.9414278, 43.2178471], [-70.9414328, 43.217833], [-70.9416044, 43.2178648], [-70.9416437, 43.2177525], [-70.941613, 43.2177468], [-70.9417045, 43.2174848], [-70.9415535, 43.2174568], [-70.9414645, 43.2177115], [-70.9414474, 43.217706], [-70.9413112, 43.2176805], [-70.9413941, 43.217433], [-70.9413286, 43.2174208], [-70.9412838, 43.2174125]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000004b5068fe3dbc51c0ed9e3c2cd49b4540ed4acb483dbc51c06ac020e9d39b4540a5e320d73cbc51c0fdbb3e73d69b4540a6fdc5223cbc51c0d8778f7dda9b4540ca1b60e63bbc51c048895ddbdb9b4540292499d53bbc51c08fd9fe3adc9b454082b4b5743bbc51c08fabec16dc9b4540b885f8d13abc51c011dabcbbdf9b4540b11875ad3dbc51c0da92b0cae09b4540abe573933dbc51c08147af61e19b4540f2ed5d833ebc51c033d879c0e19b45400f327f3b3fbc51c0b6b69503e29b4540e522635a40bc51c0a403ed69e29b45406ed85b6f40bc51c0aa7ea5f3e19b454043f1193f43bc51c08c7967fee29b454001ffefe343bc51c0a60f5d50df9b4540431f2c6343bc51c082678c20df9b4540bf7ff3e244bc51c045b0bb8ad69b4540cc7b9c6942bc51c07b25da9fd59b4540147651f440bc51c0473b6ef8dd9b4540df7998ac40bc51c04d124bcadd9b4540f2d654713ebc51c00c3d62f4dc9b45406e090acd3fbc51c01c0934d8d49b454087f24fba3ebc51c02ebcdc71d49b45404b5068fe3dbc51c0ed9e3c2cd49b4540",-70.9413566,43.2176601)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-25.7,18.7,-18.0,-6.0,0,EAVE)
    s.roof_gable(-25.7,18.7,-18.0,-6.0,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-25.7,-14.0,-6.0,20.0,0,EAVE)
    s.roof_gable(-25.7,-14.0,-6.0,20.0,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(7.0,18.7,-6.0,24.0,0,EAVE)
    s.roof_gable(7.0,18.7,-6.0,24.0,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-14.0,7.0,-6.0,9.0,0,4.2)
    s.box(-14.0,7.0,-6.0,9.0,4.2,4.55,mat='roof')
    F=((-25.7,-18.0),(18.7,-18.0))
    for i in range(13):
        u=-23.5+i*3.35
        if abs(u+3.5)<2.2: continue
        for h in (1.6,5.0,8.4): s.win(F,(u+25.7)/44.4,1.0,h,h+2.1)
    s.win(F,0.5,1.9,0.7,3.7,'arch')
    for seg in (((-25.7,-6.0),(-25.7,20.0)),((18.7,24.0),(18.7,-6.0))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            for h in (1.6,5.0,8.4): s.win(seg,t,1.0,h,h+2.1)
    for seg in (((-14.0,20.0),(-25.7,20.0)),((7.0,24.0),(18.7,24.0))):
        for t in (0.25,0.55,0.85):
            for h in (1.6,5.0,8.4): s.win(seg,t,1.0,h,h+2.1)
    s.box(-6.2,-0.8,-20.0,-18.0,4.0,4.35,mat='roof')
    s.column(-5.7,-19.6,0.7,4.0,0.16); s.column(-1.3,-19.6,0.7,4.0,0.16)
    s.steps(F,0.5,w=3.0,top=0.7,n=3)
    s.dormer(-13.0,-16.8,'S',11.4,w=2.4,h=1.7,depth=1.8)
    s.dormer(6.0,-16.8,'S',11.4,w=2.4,h=1.7,depth=1.8)
    for v in (0.0,7.0,14.0):
        s.dormer(-24.5,v,'W',11.4,w=1.4,h=1.6,depth=1.6)
        s.dormer(17.5,v+2.0,'E',11.4,w=1.4,h=1.6,depth=1.6)
    for u,v in ((-20,-12),(12,-12),(-19.8,14),(12.8,16)): s.chimney(u,v,13.2,TOTAL+1.4,w=1.0)
    s.band(-25.7,18.7,-18.0,-6.0,0,0.8,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
