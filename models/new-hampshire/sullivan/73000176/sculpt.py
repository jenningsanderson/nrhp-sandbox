#!/usr/bin/env python3
"""Claremont City Hall (73000176), Tremont Sq., Claremont.
Evidence: Brick rectangular two-storey (photo three levels incl rusticated ground) city hall/opera house, square clock tower off-center on south side, low hip roof, assembly hall 65x63x16ft. Photo: south front, rusticated stone ground floor, arched windows upper floors, central pedimented entrance below tower, sculptural crest above entry, clock stage with arched belfry openings below, small cupola/chimney right.
MATCH: confident point-in-footprint score107.3 name 'Claremont City Hall;Claremont Police' 1678.5m2 merged complex (south main block + north wing in outline); Community Dental 732m2 rejected by name. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="73000176"; NAME="Claremont City Hall"; GERS="ee4629c9-7664-496a-ae69-3ee855437cbd"
ANG=0; EAVE=11.0; TOTAL=27.0
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.45, 0.35, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-72.33696985,43.372606083)
FOOTPRINTS=[{'gersId': 'ee4629c9-7664-496a-ae69-3ee855437cbd', 'version': 4, 'outline': [[-72.3371245, 43.3726168], [-72.3371205, 43.372515], [-72.3372554, 43.3725099], [-72.3372561, 43.3722969], [-72.3367685, 43.3723099], [-72.3367774, 43.3724762], [-72.3366954, 43.3724783], [-72.3366985, 43.3726297], [-72.3368438, 43.3726338], [-72.3368475, 43.3727763], [-72.3369298, 43.3728241], [-72.3370764, 43.3728236], [-72.3370682, 43.3727779], [-72.3370699, 43.3727126], [-72.3369837, 43.3726458], [-72.3369373, 43.3726467], [-72.336976, 43.3726181], [-72.3370284, 43.3726179], [-72.3371245, 43.3726168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000008b8ba372931552c058f844e8b1af4540ea93dc61931552c07d224f92aeaf45409059ac97951552c0d6f78667aeaf454019f89b9a951552c07bf3c06ca7af4540ac74779d8d1552c00f3dced9a7af45400bc2cbc28d1552c0e9c4d44cadaf4540aceddc6a8c1552c01e7c725eadaf45402f87dd778c1552c057827b54b2af454010374cd98e1552c02e31e076b2af4540520fd1e88e1552c0a89c4022b7af45400f030242901552c090543ab3b8af45403890e4a8921552c0a79608afb8af454062e17f86921552c0f695ac2fb7af4540d33da18d921552c050e7e50bb5af45403fb21424911552c0f2fe89dbb2af45405d137761901552c02dbb16e3b2af45405de2c803911552c0e6b22cf3b1af4540aff490df911552c0bd337ff1b1af45408b8ba372931552c058f844e8b1af4540",-72.33696985,43.372606083)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: south front rescaled to 82ft=25m plot frontage inside merged complex outline;
    # main opera-house block 25x20m (assembly hall 65x63ft), north wing narrower/lower behind
    s.walls(-12.5,12.5,-32,-12,0,EAVE)
    s.roof_hip(-12.5,12.5,-32,-12,EAVE,14.2,7,over=0.4)
    s.walls(-6,6,-12,14,0,7.5)  # stage6: north wing narrower/lower, not blank (below)
    s.roof_hip(-6,6,-12,14,7.5,10.2,5,over=0.4)
    s.walls(0,5,-33,-25,0,19.0)  # stage6: narrower (5m) off-centre tower, centre u=2.5
    s.walls(0.7,4.3,-32.5,-26.5,19.0,23.5,mat='trim')
    s.pyramid(2.5,-29.5,2.4,3.6,23.5,TOTAL,mat='roof')
    F=((12.5,-32),(-12.5,-32))
    s.win(F,0.4,2.4,0.3,4.2,'door')  # entry below off-centre tower
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(F,t,1.7,1.2,4.0,'arch'); s.win(F,t,1.7,5.2,8.2,'arch'); s.win(F,t,1.5,8.8,10.6,'arch')
    for seg in (((-12.5,-32),(-12.5,-12)),((12.5,-12),(12.5,-32))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,1.6,5.2,8.2,'arch'); s.win(seg,t,1.5,1.2,4.0,'arch')
    s.box(1.3,3.7,-32.62,-32.5,20.2,23.0,mat='accent')  # stage6: clock panel behind disc
    s.win(((0.7,-32.5),(4.3,-32.5)),0.5,2.0,20.4,22.8,'disc')
    for seg in (((0.7,-32.5),(0.7,-26.5)),((4.3,-26.5),(4.3,-32.5))):
        s.win(seg,0.5,2.0,20.4,22.8,'disc')
    for t in (0.32,0.68): s.win(((0,-33),(5,-33)),t,0.85,16.8,19.2,'arch')  # belfry arches below clock
    s.win(((0,-33),(5,-33)),0.5,1.0,14.5,17.0,'arch')
    for seg in (((-6,-12),(-6,14)),((6,14),(6,-12))):  # stage6: north-wing openings, regular
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,1.4,1.2,3.6,'arch'); s.win(seg,t,1.4,4.4,6.8,'arch')
    for t in (0.3,0.7): s.win(((6,14),(-6,14)),t,1.4,1.2,3.6,'arch'); s.win(((6,14),(-6,14)),t,1.4,4.4,6.8,'arch')
    s.band(-12.5,12.5,-32,-12,0,4.4,mat='accent',off=0.12)
    s.band(-12.5,12.5,-32,-12,10.5,11.0,mat='trim',off=0.14)
    s.box(0.2,4.8,-33.4,-32,4.5,5.0,mat='trim')
    s.column(0.6,-33.1,0.3,4.5,0.16); s.column(4.4,-33.1,0.3,4.5,0.16)
    s.box(1.9,3.1,-33.2,-32.9,6.0,7.6,mat='accent')
    s.chimney(9,-20,12.5,15.5,1.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 27.0m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
