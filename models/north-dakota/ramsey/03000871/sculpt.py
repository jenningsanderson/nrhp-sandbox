#!/usr/bin/env python3
"""Central High School (03000871), 325 Seventh St., Devils Lake.
Evidence read/viewed 2026-12-30: Central High School 1936 Art Deco/Moderne 2-story symmetrical, partial basement, light cream wire-cut brick with limestone, saw-tooth/header-bond panels between floors, projecting central entry on Seventh Street south with limestone steps, clean little-ornament design. Later additions excluded. Section 7 read; Photos PDF fetched.
Match: point-in score 90 but outline is whole campus/additions; original 1936 block modeled in south portion, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='03000871'; NAME='Central High School'; GERS='f45865e4-89d4-4fff-baac-d2b9ea55518a'
ANG=9.7; EAVE=8.8; TOTAL=9.6
WALL=[0.84, 0.76, 0.6, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-98.86014921666667,48.115383091666665)
FOOTPRINTS=[
 {"gersId": 'f45865e4-89d4-4fff-baac-d2b9ea55518a', "version": 3, "outline": [[-98.8593806, 48.1154561], [-98.8594733, 48.1154566], [-98.8594723, 48.1155363], [-98.8600146, 48.1155393], [-98.8600142, 48.115568], [-98.8599472, 48.1155677], [-98.8599456, 48.1156964], [-98.860454, 48.1156992], [-98.8604549, 48.1156292], [-98.8607177, 48.1156307], [-98.8607184, 48.1155719], [-98.8608277, 48.1155725], [-98.8608305, 48.115343], [-98.86078, 48.1153427], [-98.8607838, 48.1150273], [-98.8607636, 48.1150272], [-98.8607644, 48.114962], [-98.859993, 48.1149578], [-98.8599921, 48.1150251], [-98.8599641, 48.1150249], [-98.85996, 48.1153584], [-98.8594745, 48.1153558], [-98.8594737, 48.1154233], [-98.859381, 48.1154228], [-98.8593806, 48.1154561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000020000001900000047f47c1700b758c0d6cff643c70e484041d24c9c01b758c0be8d2848c70e484058141b9801b758c01c00bbe4c90e48404845ad7a0ab758c08d73e5fdc90e48401ec6ff780ab758c0693ba6eeca0e48405a12fb5f09b758c0aafc21ecca0e4840b415455909b758c0e921bf23cf0e4840986da7ad11b758c031163c3bcf0e4840b5cb6db111b758c0383b08f0cc0e4840a725b1ff15b758c0f0749dfccc0e484030c4a00216b758c0156b5d0fcb0e48406bbf10cd17b758c092e86514cb0e48408f39cfd817b758c04969368fc30e48404243ff0417b758c08a2ab28cc30e48404d7bef1417b758c0d7d2ed36b90e484095e535c016b758c042131736b90e4840e8e390c316b758c031242713b70e48407e7214200ab758c0c6b5ebefb60e484060144e1c0ab758c00c5c7924b90e4840fb4edda609b758c0e3dccb22b90e484090f7aa9509b758c0d1a86510c40e4840be4f55a101b758c0b43396fac30e48406a51fa9d01b758c02459d130c60e484071732a1900b758c03b9b9f2cc60e484047f47c1700b758c0d6cff643c70e48400b000000b5b1c86512b758c05503835ac20e48408b321b6412b758c03d31467fc30e4840c8afc4a810b758c05573147bc30e4840a435069d10b758c09ef24300cb0e484071033e3f0cb758c0e6b8aef3ca0e48409a82eb400cb758c00af1ed02ca0e4840b2344b5d0db758c0c82f7205ca0e4840054aaf720db758c04c11853bbc0e4840bbe12d4613b758c05849754bbc0e48408b46883c13b758c01442075dc20e4840b5b1c86512b758c05503835ac20e4840',-98.86014921666667,48.115383091666665)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.18),X(0.82),Y(0.04),Y(0.42),0,8.8)
    s.box(X(0.18),X(0.82),Y(0.04),Y(0.42),8.8,9.6,mat="roof")
    s.walls(X(0.42),X(0.58),Y(0.0),Y(0.08),0,7.2)
    s.box(X(0.42),X(0.58),Y(0.0),Y(0.08),7.2,7.8,mat="roof")

def identity(s):
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.045,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.136,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.227,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.318,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.409,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.591,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.682,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.773,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.864,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.955,1.15,1.4,3.8,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.125,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.125,1.15,1.4,3.8,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.375,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.375,1.15,1.4,3.8,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.625,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.625,1.15,1.4,3.8,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.875,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.875,1.15,1.4,3.8,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.045,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.136,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.227,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.318,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.409,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.500,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.591,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.682,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.773,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.864,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.955,1.15,5.2,7.6,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.125,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.125,1.15,5.2,7.6,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.375,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.375,1.15,5.2,7.6,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.625,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.625,1.15,5.2,7.6,"rect")
    s.win(((X(0.82),Y(0.04)),(X(0.82),Y(0.42))),0.875,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.42)),(X(0.18),Y(0.04))),0.875,1.15,5.2,7.6,"rect")
    s.win(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.5,2.2,0.15,3.4,"door")

def finish(s):
    s.band(X(0.18),X(0.82),Y(0.04),Y(0.42),8.25,8.8,mat="trim",off=0.09)
    s.band(X(0.18),X(0.82),Y(0.04),Y(0.42),0,0.9,mat="accent",off=0.07)
    s.steps(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.33999999999999997),X(0.66),Y(0.04)-0.14,Y(0.04)+0.02,7.85,8.549999999999999,mat="trim")

def stage5(s):
# projecting central entry emphasis, saw-tooth panels, limestone trim
    s.box(X(0.40),X(0.60),Y(0.0)-0.45,Y(0.08),0,8.3,mat="wall")
    s.box(X(0.38),X(0.62),Y(0.0)-0.55,Y(0.08),8.3,8.75,mat="trim")
    s.win(((X(0.40),Y(0.0)-0.45),(X(0.60),Y(0.0)-0.45)),0.5,2.1,0.6,4.2,"arch")
    s.win(((X(0.40),Y(0.0)-0.45),(X(0.60),Y(0.0)-0.45)),0.5,1.6,5.0,7.6,"rect")
    for f in [0.22+0.07*i for i in range(9)]:
        s.box(X(f)-0.30,X(f)+0.30,Y(0.04)-0.13,Y(0.04)-0.02,4.35,5.05,mat="accent")
    s.band(X(0.18),X(0.82),Y(0.04),Y(0.42),4.15,4.38,mat="trim",off=0.06)
    s.steps(((X(0.18),Y(0.04)),(X(0.82),Y(0.04))),0.5,w=5.5,top=1.35,n=6)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m, total 9.6m from Section 7/photo proportions; Overture height 6.604709625244141.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
