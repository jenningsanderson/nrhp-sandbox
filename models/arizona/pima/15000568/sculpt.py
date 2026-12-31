#!/usr/bin/env python3
"""Catalina Foothills Estates Apartments (15000568), 2600 E. Skyline Dr., Tucson.
Evidence: 1963 Wörner Baz Mexican Colonial apartments, two residential compounds 24 units, CMU stucco, built-up/clay-tile roofs, steel windows, decorative pillars/statuary, loggias/glass. Section 7 read; modelled one compound.
MATCH: score59.6 dist10.4m area1556m2 polygon-overlap; one of two compounds, second compound/caretaker not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 44m at -21.7deg, v depth 30m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000568"; NAME="Catalina Foothills Estates Apartments"; GERS="b36a81e2-2617-4522-bfdc-bf901e5a773a"
ANG=-21.7; EAVE=6.8; TOTAL=8.0; W=44; D=30
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.11, 0.15, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-110.93243795,32.32265473)
FOOTPRINTS=[{'gersId': 'b36a81e2-2617-4522-bfdc-bf901e5a773a', 'version': 2, 'outline': [[-110.932384, 32.322496], [-110.932104, 32.322399], [-110.931992, 32.322497], [-110.9320539, 32.322518], [-110.932033, 32.322562], [-110.932074, 32.322595], [-110.932136, 32.3225729], [-110.9321647, 32.3226305], [-110.932245, 32.322602], [-110.932213, 32.322667], [-110.932264, 32.3227088], [-110.932327, 32.322654], [-110.932346, 32.322655], [-110.932435, 32.322686], [-110.93247, 32.322673], [-110.932438, 32.32274], [-110.932489, 32.3227813], [-110.932554, 32.322724], [-110.932598, 32.322726], [-110.932638, 32.322759], [-110.932726, 32.322727], [-110.932725, 32.32275], [-110.932662, 32.322805], [-110.932712, 32.322846], [-110.932775, 32.322791], [-110.9328564, 32.3228241], [-110.9329613, 32.3227388], [-110.932955, 32.322708], [-110.932491, 32.322563], [-110.93242, 32.32256], [-110.932388, 32.322496], [-110.932384, 32.322496]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002000000013d4f02dacbb5bc0a08b868c47294040211e8997a7bb5bc0ada1d45e442940408d08c6c1a5bb5bc07007ea9447294040fea666c5a6bb5bc0882f134548294040bd72bd6da6bb5bc057772cb649294040ecdcb419a7bb5bc0336dffca4a29404027dbc01da8bb5bc0b6099c114a294040153f2196a8bb5bc09818cbf44b29404002b7eee6a9bb5bc0e6cfb7054b294040fdf9b660a9bb5bc0cd3ffa264d2940403ecf9f36aabb5bc0d2109f854e294040618bdd3eabbb5bc038f6ecb94c2940409ca38e8eabbb5bc0087250c24c29404054a9d903adbb5bc043705cc64d29404012a0a696adbb5bc0af264f594d2940400de36e10adbb5bc0378e588b4f2940404eb857e6adbb5bc054a1cbe55029404041f0f8f6aebb5bc031d120054f294040299485afafbb5bc0d2c8e7154f29404070404b57b0bb5bc0adbeba2a50294040408864c8b1bb5bc0a2444b1e4f29404058ca32c4b1bb5bc05a643bdf4f294040340ef5bbb0bb5bc01efe9aac512940408d25ac8db1bb5bc07cd2890453294040b1e1e995b2bb5bc0b9382a3751294040517754ebb3bb5bc029eed34c52294040c1fb4fa3b5bb5bc03d9347814f294040f168e388b5bb5bc02b14e97e4e2940401e34bbeeadbb5bc028f38fbe49294040b988efc4acbb5bc0b77f65a549294040b4cbb73eacbb5bc0a08b868c4729404013d4f02dacbb5bc0a08b868c47294040",-110.93243795,32.32265473)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # courtyard compound (not 78x20 slab): four two-story bars around open courtyard, entry gap in south bar
    bars=[(-22,22,7,15),(-22,-4,-15,-7),(4,22,-15,-7),(-22,-14,-7,7),(14,22,-7,7)]
    for u0,u1,v0,v1 in bars:
        s.walls(u0,u1,v0,v1,0,6.8)
        s.roof_hip(u0,u1,v0,v1,6.8,8.0,3.2,over=0.5)  # clay-tile hip roofs
        s.band(u0,u1,v0,v1,3.25,3.55,mat='trim',off=0.08)
        s.band(u0,u1,v0,v1,6.35,6.8,mat='trim',off=0.10)
    # entry arch over gap in south bar
    s.box(-4.4,4.4,-15.3,-6.7,4.6,6.8,mat='wall'); s.roof_hip(-4.4,4.4,-15.3,-6.7,6.8,7.9,3.0,over=0.4)
    s.win(((-4,-15),(4,-15)),0.5,3.6,0.2,4.4,'arch')
    # regular two-story bays: outer faces + courtyard faces
    for i in range(10):
        u=-19.8+i*4.4
        for seg in (((-22,15),(22,15)),((22,7),(-22,7))):
            s.win(seg,(u+22)/44,2.2,0.7,2.9); s.win(seg,(u+22)/44,2.2,3.9,6.1)
    for i in range(4):
        u=-19.8+i*4.4
        s.win(((-22,-15),(22,-15)),(u+22)/44,2.2,0.7,2.9); s.win(((-22,-15),(22,-15)),(u+22)/44,2.2,3.9,6.1)
        u2=6.2+i*4.4
        s.win(((-22,-15),(22,-15)),(u2+22)/44,2.2,0.7,2.9); s.win(((-22,-15),(22,-15)),(u2+22)/44,2.2,3.9,6.1)
    for v in (-4.5,0,4.5):
        for seg in (((-14,-7),(-14,7)),((14,7),(14,-7))):
            s.win(seg,(v+7)/14,2.0,0.7,2.9); s.win(seg,(v+7)/14,2.0,3.9,6.1)
    # loggias along courtyard north face: columns, beams, recessed balcony rails above
    for u in range(-20,21,4):
        s.column(u,5.6,0,3.25,0.17,mat='trim'); s.column(u,5.6,3.55,6.35,0.15,mat='trim')
    s.box(-22,22,5.25,5.95,3.25,3.55,mat='trim'); s.box(-22,22,5.25,5.95,6.35,6.65,mat='trim')
    s.rail(((-21,5.6),(21,5.6)),3.55,4.45,n=28)
    # decorative pillars with statuary at courtyard corners
    for cu,cv in ((-13,6),(13,6),(-13,-6),(13,-6)):
        s.box(cu-0.45,cu+0.45,cv-0.45,cv+0.45,0,3.6,mat='trim')
        s.box(cu-0.62,cu+0.62,cv-0.62,cv+0.62,3.6,3.9,mat='trim')
        s.cyl(cu,cv,0.30,3.9,5.1,mat='accent',seg=10); s.cone(cu,cv,0.34,5.1,5.75,mat='accent',seg=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.0m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
