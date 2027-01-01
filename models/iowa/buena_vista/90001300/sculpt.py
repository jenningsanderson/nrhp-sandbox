#!/usr/bin/env python3
"""Illinois Central Passenger Depot--Storm Lake (90001300). Nomination S.7: Prairie School/Tudor, 90x24 ft, frame stucco+brick veneer, hipped asphalt roof, rectangular plan, off-center bay windows N+S, 90x18 ft trackside canopy on 2 brick pilasters + 5 cast-iron columns dividing facade into 6 bays, brick platform, N rectangular gabled bay, central brick chimney, paired 3/1 sash, transoms, baggage sliding doors, battered brick skirt below sills, stucco above, half-timbered canopy/bay gables. Photos viewed: broad hip roof, canopy, brick skirt, end gable.
u/v frame ANG=-22 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '315978ce-cfcf-47a4-b0e9-9f0c6a052175', 'version': 2, 'outline': [[-95.2012977, 42.6430987], [-95.2013034, 42.6433236], [-95.2024738, 42.6436754], [-95.2025801, 42.6434839], [-95.2012977, 42.6430987]]},
]
import math, sys
from pathlib import Path
REF="90001300"; NAME='Illinois Central Passenger Depot--Storm Lake'; GERS="315978ce-cfcf-47a4-b0e9-9f0c6a052175"
ANG=-22; EAVE=4.2; TOTAL=7.4
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.32, 0.28, 0.24, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-95.20179054, 42.64333606)
WKB="01030000000100000005000000a490bf0fe2cc57c0d14ce60e51524540b6e4a727e2cc57c05c5f7f6d585245400053ab54f5cc57c0af1e9cf46352454082148612f7cc57c0530031ae5d524540a490bf0fe2cc57c0d14ce60e51524540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.box(-15,15,-10.5,5.2,0,0.55,"trim")  # brick/concrete platform
    s.walls(-13.7,13.7,-3.65,3.65,0.4,EAVE)
    s.roof_hip(-13.7,13.7,-3.65,3.65,EAVE,6.9,5.0,over=0.7)
    s.prism([(1.2,-3.65),(5.2,-3.65),(4.4,-5.1),(2.0,-5.1)],0.4,3.6)  # angled trackside bay
    s.walls(1.4,5.0,3.65,5.0,0.4,3.7)  # rectangular driveway bay
    s.roof_gable(1.4,5.0,3.65,5.0,3.7,5.2,axis="v",over=0.25)
    s.roof_shed_v(-13.7,13.7,-9.2,-3.4,3.35,4.05,over=0.35)  # trackside canopy
def openings(s):
    S=((-13.7,-3.65),(13.7,-3.65)); N=((13.7,3.65),(-13.7,3.65))
    for u in (-11.4,-6.8,-2.3,7.5,11.4):
        s.win(S,(u+13.7)/27.4,1.7,1.25,3.35); s.win(N,(13.7-u)/27.4,1.5,1.45,3.35)
    s.win(S,0.5,1.2,0.55,3.3,"door"); s.win(N,0.5,1.2,0.55,3.3,"door")
    s.win(S,0.085,2.6,0.55,3.45,"door")  # baggage sliding doors W
    for v in (-1.8,1.8):
        s.win(((13.7,-3.65),(13.7,3.65)),(v+3.65)/7.3,1.1,1.3,3.3)
        s.win(((-13.7,3.65),(-13.7,-3.65)),(3.65-v)/7.3,1.1,1.3,3.3)
    for u in (-9.1,-4.6,0,4.6,9.1): s.column(u,-8.85,0.55,3.35,r=0.13,mat="accent")
def refinement(s):
    s.band(-13.7,13.7,-3.65,3.65,0.4,1.2,mat="wall",off=0.14)  # battered brick skirt (wall mat darkened by band trim below)
    s.band(-13.7,13.7,-3.65,3.65,1.2,1.38,off=0.16)
    for u in (-13.4,13.4): s.box(u-0.45,u+0.45,-9.3,-8.4,0.4,3.5,"wall")  # brick canopy pilasters
    s.chimney(-1.5,0.8,5.6,7.4,w=0.9)
    s.band(-13.7,13.7,-3.65,3.65,EAVE-0.25,EAVE,off=0.22)
def fix(s):
    for u in (-13.4,13.4):
        s.box(u-0.55,u+0.55,-9.35,-8.35,3.5,4.15,"trim")  # half-timbered canopy end gables
        s.box(u-0.6,u+0.6,-9.4,-8.3,0.4,0.95,"trim")
    for u in (-9.1,-4.6,0,4.6,9.1): s.column(u,-8.85,0.55,3.35,r=0.17,mat="accent")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m total 7.4 m; Footprint strip is not the building; model otherwise reads as depot but placement on strip is conjectural.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held"}))
