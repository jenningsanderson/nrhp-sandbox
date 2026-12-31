#!/usr/bin/env python3
"""Bottoms House (82002124), 500 Hickory, Texarkana.
Evidence: 1910 two-and-half-story buff-brick Prairie/Craftsman house, broad tile clipped-gable (gambrel-profile) roof, prominent central gable dormer with half-timbering + four diamond windows, one-story hip-roofed front porch on huge brick piers with cast-stone capitals/urns flanking central entrance + second-floor balcony, porte-cochere at west corner, 12/1 upper windows, cast-stone banding, exposed rafters, two brick chimneys, Tudor-arched entry with beveled-glass sidelights. Section 7 read; photo viewed.
MATCH: score 90.0 point-in-footprint dist 0.0m area 420.7m2, margin 71.9; identity high.
Frame: u width 25.8m at 120deg, v depth 19.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002124"; NAME="Bottoms House"; GERS="463c0739-c0e8-4b56-9b38-68914a54679c"
ANG=120; EAVE=7.0; TOTAL=10.6; W=25.8; D=19.8
U0=-11.5; U1=14.3; V0=-12.3; V1=7.5
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-94.03487773,33.42905958)
FOOTPRINTS=[
 {'gersId': '463c0739-c0e8-4b56-9b38-68914a54679c', 'version': 5, 'outline': [[-94.034869, 33.4289892], [-94.0348471, 33.4289561], [-94.0347551, 33.4289989], [-94.0347771, 33.4290325], [-94.0347248, 33.429056], [-94.0348193, 33.4291965], [-94.0349102, 33.4291533], [-94.0349301, 33.4291825], [-94.0350231, 33.4291385], [-94.0349691, 33.4290661], [-94.0349355, 33.4290186], [-94.0349403, 33.4290162], [-94.0349098, 33.4289702], [-94.034869, 33.4289892]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000003ba92f4b3b8257c0292b3c1ee9b6404011b754ef3a8257c0b9759208e8b64040a177746d398257c08fc29a6fe9b6404095c9bac9398257c0e7357689eab640400d175eee388257c08813984eebb6404041b1ba7a3a8257c0628731e9efb64040ffd2fdf73b8257c0393cce7eeeb640405849754b3c8257c0fdc1c073efb64040b14687d13d8257c02d7aa702eeb64040b73709ef3c8257c040a951a3ebb640400b7e1b623c8257c01730dc14eab64040ff733d763c8257c0233aba00eab64040d55350f63b8257c0b3fad97ee8b640403ba92f4b3b8257c0292b3c1ee9b64040",-94.03487773,33.42905958)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,4.6,0,7.0)
    s.roof_gable(U0,U1,V0,4.6,7.0,10.6,axis='u',over=0.8)  # broad clipped-gable/gambrel profile approximated
    s.box(U0,U1,4.6,V1,0,0.55,mat='trim')  # porch deck
# STAGE2
    s.win(F,0.5,2.0,0.55,3.6,'arch')
    for t in (0.18,0.32,0.68,0.82):
        s.win(F,t,1.5,1.1,3.5); s.win(F,t,1.4,4.5,6.6)
    s.win(F,0.5,1.7,4.3,6.7,'door')
    for t in (0.42,0.58): s.win(F,t,0.8,4.9,6.2)
    for seg in (L,R):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.3,1.1,3.5); s.win(seg,t,1.3,4.5,6.6)
    for t in (0.25,0.75): s.win(B,t,1.4,1.1,3.5); s.win(B,t,1.4,4.5,6.6)
    s.win(B,0.5,1.6,4.3,6.7,'door')
    s.dormer(1.4,6.4,'S',7.4,w=4.6,h=2.0,depth=2.2)  # central half-timbered dormer
# STAGE3
    s.roof_hip(U0-0.3,U1+0.3,4.3,V1+0.3,3.9,5.0,3.0,over=0.2)  # porch hip roof
    for u in (-10.5,-4.5,7.5,13.3): s.box(u-0.55,u+0.55,6.6,7.5,0.55,3.9,mat='wall')
    for u in (-1.6,4.4):  # huge entrance piers through porch roof
        s.box(u-0.7,u+0.7,6.5,7.5,0.55,6.3,mat='wall')
        s.box(u-0.85,u+0.85,6.4,7.6,6.3,6.75,mat='trim')
        s.cyl(u,7.0,0.32,6.75,7.35,mat='trim')
    s.rail(((-0.9,7.35),(3.7,7.35)),5.0,5.9,n=8)  # balcony balustrade
    s.band(U0,U1,V0,4.6,6.55,6.9,mat='trim',off=0.1)
    s.chimney(-7,-4,8.6,11.4,0.9); s.chimney(9,-5,8.6,11.4,0.9)
    s.steps(F,0.5,w=3.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form, storey count and photo proportion; Overture height 6.45m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
