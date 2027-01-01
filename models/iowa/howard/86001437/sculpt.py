#!/usr/bin/env python3
"""Polygonal Barn, New Oregon Township, off IA 39, Cresco vic. (86001437).
1920 show barn, 16-sided, 70 ft (21.3 m) diameter, two-pitch 16-section
gambrel roof, 13 ft central cement silo, stone foundation, metal roof, small
dormers near top of roof on north and south (nomination/inventory text via
NPS search index; pdfhost 503 on 2026-12-31). Index match 306d6b1a kept but
its ML outline is a 12x18 m rectangle, not the 16-gon: documented 16-sided
form modelled centred on the anchor. footprintProblem: wrong-shape.
Wall colour not photo-verified (weathered red assumed). Held pending judge.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '306d6b1a-e951-4b11-a00a-97b1d0d21484', 'version': 4, 'outline': [[-92.127455, 43.225579], [-92.127425, 43.225743], [-92.127571, 43.225757], [-92.127602, 43.225594], [-92.127455, 43.225579]]},
]
import math, sys
from pathlib import Path
REF="86001437"; NAME="Polygonal Barn, New Oregon Township"; GERS="306d6b1a-e951-4b11-a00a-97b1d0d21484"
ANG=0; EAVE=6.2; TOTAL=11.0
WALL=[0.45, 0.22, 0.16, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.2, 0.16, 0.12, 1]; TEXTURE="wood"
ANCHOR=(-92.12751325, 43.22566825)
WKB="010300000001000000050000008c2d0439280857c00bd5cdc5df9c454057ec2fbb270857c085268925e59c4540c13a8e1f2a0857c0eaebf99ae59c4540de3994a12a0857c04016a243e09c45408c2d0439280857c00bd5cdc5df9c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _gon(r,n=16):
    return [(r*math.cos(math.radians(11.25+360*i/n)),r*math.sin(math.radians(11.25+360*i/n))) for i in range(n)]
def massing(s):
    s.prism(_gon(10.85),0,0.85,mat="trim")                    # stone foundation
    s.prism(_gon(10.67),0.85,6.2)                             # 16-sided wall, 70 ft dia.
    s.cone(0,0,11.05,6.2,9.0,seg=16)                          # two-pitch gambrel, flattened to photo
    s.cone(0,0,6.9,9.0,10.7,seg=16)
    s.cyl(0,0,2.0,0,10.6,mat="trim",seg=16)                   # central silo, 13 ft dia.
    s.cone(0,0,2.05,10.6,11.0,seg=16)                         # small silo cap
def openings(s):
    s.win(((-2.4,-10.45),(2.4,-10.45)),0.5,4.4,0.2,4.6,kind="door")  # south double doors
    for a in (0,45,90,135,180,225,270,315):
        u=10.67*math.cos(math.radians(a)); v=10.67*math.sin(math.radians(a))
        du,dv=-math.sin(math.radians(a)),math.cos(math.radians(a))
        s.win(((u-0.65*du,v-0.65*dv),(u+0.65*du,v+0.65*dv)),0.5,0.95,2.6,4.6)
    s.dormer(0,-7.6,"S",7.7,w=1.2,h=1.1,depth=1.5)           # north/south roof dormers
    s.dormer(0,7.6,"N",7.7,w=1.2,h=1.1,depth=1.5)
def refine(s):
    s.cyl(0,0,10.78,5.85,6.2,mat="accent",seg=16)               # eave band
    s.box(-2.65,-2.35,-10.75,-10.35,0,4.8,mat="trim"); s.box(2.35,2.65,-10.75,-10.35,0,4.8,mat="trim")
    s.box(-2.65,2.65,-10.75,-10.35,4.6,4.95,mat="trim")       # door frame

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
