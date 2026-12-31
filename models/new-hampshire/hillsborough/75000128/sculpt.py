#!/usr/bin/env python3
"""Weston Observatory (75000128), Oak Hill, Derryfield Park, Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1897 five-story eight-sided gray granite uncoursed tower, walls taper above heavy cornice at top of first story, west entrance smooth granite lintel WESTON, spiral stair, roofed open observation platform railed, roof on 8 slim metal posts, small 8-sided cupola, rectangular windows tiers of 3 on every other side reflecting stair, massive base blocks, moulded cornice+plain frieze below platform copper-sheathed as platform roof/cupola. Photo viewed.
MATCH: confident: score62.6 dist2.4 name-sim1.00 Weston Observatory, 7.1x7.0m octagonal footprint; rejected Oak Hill Reservoir 5502m2. Chosen GERS b00f6bb8-3861-4ba3-a3f9-ef1758d845ae v1 score 62.6 dist 2.4m area 38.5m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.43875037499998, 43.00110005200003].
Frame: u at 0deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="75000128"; NAME="Weston Observatory"; GERS="b00f6bb8-3861-4ba3-a3f9-ef1758d845ae"
ANG=0; EAVE=17.3; TOTAL=22.9  # stage5 shallow cupola
WALL=[0.55, 0.54, 0.52, 1]; ROOF=[0.35, 0.55, 0.48, 1]; ACCENT=[0.08, 0.1, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-71.438802021,43.001137879)
FOOTPRINTS=[{'gersId': 'b00f6bb8-3861-4ba3-a3f9-ef1758d845ae', 'version': 1, 'outline': [[-71.4387618, 43.0011252], [-71.4387583, 43.0011354], [-71.4387596, 43.0011459], [-71.4387655, 43.0011556], [-71.4387754, 43.0011633], [-71.4387881, 43.0011682], [-71.4388023, 43.0011699], [-71.4388165, 43.0011681], [-71.4388291, 43.001163], [-71.4388388, 43.0011552], [-71.4388445, 43.0011455], [-71.4388456, 43.001135], [-71.438842, 43.0011249], [-71.438834, 43.0011161], [-71.4388227, 43.0011097], [-71.438809, 43.0011063], [-71.4387946, 43.0011063], [-71.438781, 43.0011098], [-71.4387696, 43.0011163], [-71.4387618, 43.0011252]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000fb6e5fac14dc51c0c999dcde248045404f56b19d14dc51c017ef6c3425804540963325a314dc51c02283818c258045403d47e4bb14dc51c0871ae0dd2580454084526ae514dc51c04cba771e26804540efd7ae1a15dc51c0c96592472680454037fa3d5615dc51c0ab1ed555268045407e1ccd9115dc51c034a6bb46268045401f42a6c615dc51c08d7bf31b26804540d18d55ef15dc51c0341c85da25804540e3e13d0716dc51c0cf8426892580454095ffda0b16dc51c0c3f01131258045401e87c1fc15dc51c00b5b58dc24804540dd9733db15dc51c0e17f869224804540844fceab15dc51c0ac9ad65c24804540310c587215dc51c0e728514024804540542af23515dc51c0e728514024804540cc46e7fc14dc51c0415aad5d24804540a89e16cd14dc51c00bff339424804540fb6e5fac14dc51c0c999dcde24804540",-71.438802021,43.001137879)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    import math as _m
    def _oct(r): return [(r*_m.cos(_m.radians(22.5+45*k)),r*_m.sin(_m.radians(22.5+45*k))) for k in range(8)]
    s.prism(_oct(3.65),0,4.0,mat='wall')
    _lo,_hi=_oct(3.3),_oct(2.85)  # stage5: walls taper above first-story cornice
    for k in range(8): s.B.roof_quad('wall',(s.T(*_lo[k]),4.0),(s.T(*_lo[(k+1)%8]),4.0),(s.T(*_hi[(k+1)%8]),16.5),(s.T(*_hi[k]),16.5))
    s.prism(_oct(3.45),16.5,17.3,mat='trim')
    for k in range(8):
     a=_m.radians(45*k); s.column(3.0*_m.cos(a),3.0*_m.sin(a),17.3,20.0,0.09,mat='accent')
    s.cone(0,0,3.65,20.0,21.6,mat='roof',seg=8)
    s.cyl(0,0,0.95,21.6,22.15,mat='wall',seg=8); s.cone(0,0,1.15,22.15,22.75,mat='roof',seg=8)  # shallow octagonal cupola cap (stage5)
    def _face(r,k):
     a1=_m.radians(22.5+45*k); a2=_m.radians(22.5+45*(k+1))
     return ((r*_m.cos(a2),r*_m.sin(a2)),(r*_m.cos(a1),r*_m.sin(a1)))
    for k in (0,2,4,6):
     for h in (6.2,9.7,13.2): s.win(_face(3.32-(h-4.0)*0.036,k),0.5,0.85,h,h+1.7)  # on tapered face
    s.win(_face(3.65,3),0.5,1.25,0.15,3.1,'door')
    for k in range(8): s.win(_face(0.95,k),0.5,0.42,21.68,22.08)
    s.prism(_oct(3.85),3.75,4.35,mat='trim')
    s.prism(_oct(3.55),16.9,17.3,mat='roof')
    for k in range(8):
     a=_m.radians(45*k+22.5); s.box(3.15*_m.cos(a)-0.35,3.15*_m.cos(a)+0.35,3.15*_m.sin(a)-0.35,3.15*_m.sin(a)+0.35,0,1.1,mat='trim')
    _rp=_oct(3.2)
    for k in range(8): s.rail((_rp[k],_rp[(k+1)%8]),17.35,18.35,n=4)  # perimeter platform railing (stage5, was diameter chord)
    s.box(-3.95,-3.55,-0.95,0.95,3.15,3.65,mat='trim')
    s.box(-0.06,0.06,-0.06,0.06,22.6,22.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.3m/total 24.2m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
