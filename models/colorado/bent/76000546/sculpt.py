#!/usr/bin/env python3
"""Bent County Courthouse and Jail (76000546), 725 Carson Ave., Las Animas.
Evidence (text+photos): Red brick courthouse beige stone trim rusticated basement, modified mansard main roof hipped lesser roofs, Romanesque arches, symmetrical setbacks open corner towers arches, double-hung stone surrounds; jail separate building not modelled. Photo1 viewed.
MATCH: candidate#0 score53.7 dist11.3m area622m2 name=Bent County Courthouse and Jail evidence=['dist 11.3m', "name-sim 1.00 'Bent County Courthouse and Jail'"]; problem: none; jail separate, footprint complex outline. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 29.9m at 89.9deg, v depth 26.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='76000546'; NAME='Bent County Courthouse and Jail'; GERS='61bcc11b-b930-4231-9028-05d9091dc86b'
ANG=89.9; EAVE=10.6; TOTAL=14.0; W=29.9; D=26.8
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.45, 0.45, 0.48, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/stone'
ANCHOR=(-103.22064058000001, 38.06437022222222)
FOOTPRINTS=[{"gersId":'61bcc11b-b930-4231-9028-05d9091dc86b',"version":2,"outline":[[-103.220522, 38.0643089], [-103.2205445, 38.064309], [-103.2205444, 38.0643292], [-103.2205125, 38.0643291], [-103.220512, 38.0644118], [-103.2205439, 38.0644119], [-103.2205437, 38.064435], [-103.2205194, 38.0644349], [-103.2205193, 38.0644606], [-103.2204917, 38.0644605], [-103.2204914, 38.0645036], [-103.220558, 38.0645038], [-103.2205582, 38.0644829], [-103.2205936, 38.064483], [-103.2205935, 38.0644967], [-103.2206899, 38.0644971], [-103.2206899, 38.0644834], [-103.2207327, 38.0644835], [-103.2207325, 38.064506], [-103.2207929, 38.0645063], [-103.2207932, 38.064459], [-103.2207637, 38.0644589], [-103.2207638, 38.0644359], [-103.2207429, 38.0644358], [-103.220743, 38.0644126], [-103.2207657, 38.0644127], [-103.2207662, 38.06433], [-103.2207435, 38.06433], [-103.2207436, 38.0643098], [-103.2207684, 38.0643099], [-103.2207685, 38.0642837], [-103.2207977, 38.0642838], [-103.220798, 38.0642395], [-103.2207366, 38.0642393], [-103.2207365, 38.0642626], [-103.2206913, 38.0642624], [-103.2206914, 38.0642458], [-103.220595, 38.0642455], [-103.2205949, 38.0642621], [-103.2205506, 38.0642619], [-103.2205507, 38.064236], [-103.2204955, 38.0642358], [-103.2204952, 38.0642804], [-103.2205222, 38.0642805], [-103.220522, 38.0643089]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000002d0000001b834e081dce59c0be2b27463b08434003b4ad661dce59c053ebfd463b084340385442661dce59c0c41671f03b084340fdf675e01cce59c02f579aef3b08434009185dde1cce59c0fe3c57a53e084340447529641dce59c093fc2da63e084340afb552631dce59c0e0dbf4673f0843408cc866fd1cce59c04b1c1e673f084340c268fbfc1cce59c0b570b43e40084340862238891cce59c021b1dd3d400843402703f6871cce59c0b53c6aa741084340c1374d9f1dce59c0debb17a94108434056f723a01dce59c05c53c5f9400843403e6d9e341ece59c0f1129cfa40084340740d33341ece59c09799886d41084340aec387c81fce59c0ea97e37041084340aec387c81fce59c04411f7fd4008434019ea0b7c20ce59c0d9d0cdfe40084340842a357b20ce59c0a9328cbb41084340192c8b7821ce59c0677110be41084340784bcd7921ce59c0687748314008434037e911fe20ce59c0d3b771304008434001497dfe20ce59c01b98816f3f084340c014d4a620ce59c086d8aa6e3f0843408a743fa720ce59c0a4390dac3e0843400765750621ce59c039f9e3ac3e084340fb438e0821ce59c06a1327f73b0843407e5358a920ce59c06a1327f73b08434049b3c3a920ce59c0f9e7b34d3b084340607fc81121ce59c08ea78a4e3b0843402bdf331221ce59c03b95c2723a0843400d22ad8c21ce59c0d05499733a0843406c41ef8d21ce59c042cefbff38084340ef81678c20ce59c0184f4efe380843402522fc8b20ce59c08fadc2c139084340c00067ce1fce59c0652e15c0390843408b60d2ce1fce59c0e3f3d4343908434050aa7d3a1ece59c024b5503239084340854a123a1ece59c0a7ef90bd390843403e8743801dce59c07d70e3bb3908434009e7ae801dce59c0e99c9fe238084340925a28991cce59c0bf1df2e038084340333be6971cce59c00ce313573a084340b04225091dce59c0a1a2ea573a0843401b834e081dce59c0be2b27463b084340',-103.22064058000001,38.06437022222222)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.5,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,4.0,'arch')
        s.win(Bk,t,1.05,0.9,4.0,'arch')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,0.9,4.0,'arch'); s.win(Rt,t,1.0,0.9,4.0,'arch')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.9,9.0,'arch')
        s.win(Bk,t,1.05,5.9,9.0,'arch')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,5.9,9.0,'arch'); s.win(Rt,t,1.0,5.9,9.0,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,5.0,5.22,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(8.4,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.cyl(-1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(-1*2.6-1.2,-1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    s.cyl(1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(1*2.6-1.2,1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 14.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
