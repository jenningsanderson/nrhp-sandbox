#!/usr/bin/env python3
"""Richards, Dexter, & Sons Woolen Mill (100000468), 169 Sunapee St., Newport.
Evidence: Text-only (Photos PDF not digitized). 1905 complex: main 4-story brick mill 142x116ft, 15-bay north facade, Romanesque 5-story SW tower (not in chosen footprint, see match); contributing 1905 office 45x30ft brick, slate flared hip roof, granite belt below windows, header-brick course above, centered north entry under copper canopy flanked by arched 6/2 windows, east secondary entry + three arched 6/1, west two bays, south five openings each of two levels.
MATCH: identity_held: score35.4 dist4.6m area185m2 irregular ML fragment at NRHP point; main mill footprint absent from candidates (next 275m+), chosen fragment is office-area (office 13.7x9.1m) so office sculpted inside fragment, main mill/tower not modelled - footprint does not contain them. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="100000468"; NAME="Richards, Dexter, & Sons Woolen Mill"; GERS="f618b287-e036-4fe5-beab-2ad2da24a093"
ANG=-8; EAVE=4.3; TOTAL=20.5  # stage5 total = 5-storey mill tower; office eave unchanged
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.25, 0.45, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-72.163844033,43.366166083)
FOOTPRINTS=[{'gersId': 'f618b287-e036-4fe5-beab-2ad2da24a093', 'version': 4, 'outline': [[-72.1638756, 43.3661915], [-72.1638915, 43.3661964], [-72.163939, 43.3661157], [-72.1637893, 43.3660691], [-72.1637175, 43.3661911], [-72.1638513, 43.3662327], [-72.1638756, 43.3661915]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000031a715f07c0a52c05e49f25cdfae4540ea25c6327d0a52c0dbf40c86dfae45407ee200fa7d0a52c0ad0617e1dcae4540d3bb1d867b0a52c0bf492e5adbae45401b12f7587a0a52c00b4b9759dfae45400eba298a7c0a52c0e69c8eb6e0ae454031a715f07c0a52c05e49f25cdfae4540",-72.163844033,43.366166083)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.8,6.8,-6.6,2.6,0,EAVE)
    s.box(-7.35,7.35,-7.15,3.15,4.05,4.32,mat='roof')  # stage5: flared slate eave
    s.roof_hip(-6.8,6.8,-6.6,2.6,EAVE,6.9,3.4,over=0.55)
    s.band(-6.8,6.8,-6.6,2.6,0,0.8,mat='accent',off=0.08)
    F=((-6.8,2.6),(6.8,2.6)); Bk=((6.8,-6.6),(-6.8,-6.6))
    s.win(F,0.5,1.3,0.3,3.0,'door')
    for t in (0.22,0.78): s.win(F,t,1.1,1.2,3.4,'arch')
    for t in (0.15,0.32,0.5,0.68,0.85):  # stage5: south five openings on EACH of two levels, regular
        s.win(Bk,t,1.0,1.35,3.3); s.win(Bk,t,0.95,0.15,1.05)
    for seg in (((6.8,2.6),(6.8,-6.6)),((-6.8,-6.6),(-6.8,2.6))):
        for t in (0.3,0.65): s.win(seg,t,1.0,1.2,3.3,'arch')
    s.win(((6.8,2.6),(6.8,-6.6)),0.12,1.1,0.3,2.9,'door')
    s.band(-6.8,6.8,-6.6,2.6,1.0,1.25,mat='trim',off=0.07)
    s.band(-6.8,6.8,-6.6,2.6,3.55,3.8,mat='accent',off=0.07)
    s.box(-1.2,1.2,2.6,3.9,3.15,3.35,mat='accent')
    s.column(-1.0,3.7,0.3,3.15,0.08); s.column(1.0,3.7,0.3,3.15,0.08)
    # stage5: main mill + tower modelled at nomination size south of office (toward Sugar River);
    # no mill footprint exists in Overture here (searched 500m: only house-size outlines), so this
    # massing is rooted relative to the office fragment and flagged in README, not footprint-locked.
    s.walls(-18,25.3,-42,-6.6,0,14.5)  # 142x116ft, 4 storeys, flat roof
    s.box(-18.3,25.6,-42.3,-6.3,14.5,15.0,mat='roof')
    s.band(-18,25.3,-42,-6.6,13.9,14.5,mat='trim',off=0.1)
    NF=((-11,-6.6),(25.3,-6.6))  # stage6: 15-bay north facade EAST of NW tower
    for i in range(15):
        t=(i+0.5)/15
        for h0,h1 in ((2.2,5.2),(6.2,9.2),(10.2,13.2)): s.win(NF,t,1.5,h0,h1,'arch')
        if i<8: s.win(NF,t,1.3,0.2,1.8)
    EF=((25.3,-6.6),(25.3,-42))
    for i in range(10):
        t=(i+0.5)/10
        for h0,h1 in ((2.2,5.2),(6.2,9.2),(10.2,13.2)): s.win(EF,t,1.5,h0,h1,'arch')
    SF=((25.3,-42),(-11,-42))
    for i in range(12):
        t=(i+0.5)/12
        for h0,h1 in ((2.2,5.2),(6.2,9.2),(10.2,13.2)): s.win(SF,t,1.5,h0,h1,'arch')
    # stage6: tower at front/west (NW) corner per Section 7, entrance on north face
    s.walls(-18,-11,-13.6,-6.6,0,18.0)
    s.band(-18,-11,-13.6,-6.6,4.8,5.2,mat='trim',off=0.12)
    s.band(-18,-11,-13.6,-6.6,15.8,16.2,mat='trim',off=0.12)
    s.pyramid(-14.5,-10.1,4.1,4.1,18.0,TOTAL,mat='roof')
    s.win(((-18,-6.6),(-11,-6.6)),0.5,2.2,0.2,3.6,'arch')  # tower entrance, north
    for seg in (((-18,-6.6),(-11,-6.6)),((-18,-13.6),(-18,-6.6)),((-11,-6.6),(-11,-13.6))):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.85,16.4,17.8,'arch')  # triple top arches
        s.win(seg,0.5,0.9,9.5,12.5,'arch'); s.win(seg,0.5,0.9,6.0,8.5,'arch')
    # stage6: picker/boiler/dye appendages (documented, sizes inferred) low blocks south
    for (a,b) in ((-16,-4),(-2,10),(12,24)):
        s.walls(a,b,-47.5,-42,0,4.6); s.box(a-0.2,b+0.2,-47.7,-41.8,4.6,5.0,mat='roof')
        for t in (0.25,0.5,0.75): s.win(((a,-47.5),(b,-47.5)),t,1.3,1.2,3.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.9m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
