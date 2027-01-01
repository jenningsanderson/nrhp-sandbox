#!/usr/bin/env python3
"""Volstead, Andrew John, House (74001046), 163 9th Ave., Granite Falls.
Evidence: 1878 two-story white-painted frame house, north-facing, stone foundation, L-shaped gabled-hip roof; projecting two-story hip-roofed stair tower near center of front with single round-arched plate-glass window; two-tier veranda east of tower across front and halfway along east side (lower screened/open, upper enclosed panels + four-light windows); screened rear porch; 1/1 sash in white surrounds; pair of one-story hip-roofed hexagonal bays at NW corner (north+west); irregular single-light shed dormers; brick chimney in photos. NPS Text Section 7 read, Photos viewed (east/front and north/west).
MATCH: EXPLICIT REJECTION of nearest/point-in candidate eb4ea00a (score 90, 134.5m2, ML-only hexagon 30m east): chosen candidate is named "Andrew John Volstead House" in OSM, 210.1m2, L-notched outline fitting tower+veranda plan; name+size+plan convergence outweighs NRHP point offset (30.3m). Identity flagged held for judge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -9.2deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001046"; NAME="Volstead, Andrew John, House"; GERS="497afc9d-33b8-4150-b70a-d269f68eadcf"
ANG=-9.2; EAVE=6.4; TOTAL=10.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.24, 0.25, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-95.53998227,44.80920040)
FOOTPRINTS=[
 {'gersId': '497afc9d-33b8-4150-b70a-d269f68eadcf', 'version': 2, 'outline': [[-95.5401012, 44.8091423], [-95.5399815, 44.8091285], [-95.539967, 44.809192], [-95.5398976, 44.809184], [-95.5398786, 44.8092669], [-95.5400677, 44.8092887], [-95.5401012, 44.8091423]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f1a19f0491e257c0b52792f9916746407bbc900e8fe257c07ae1ce8591674640d57abfd18ee257c0a9177c9a9367464017cca9ae8de257c02639605793674640dbb3f85e8de257c01e9eca0e966746400f481d7890e257c0ddc2a9c596674640f1a19f0491e257c0b52792f991674640",-95.53998227,44.80920040)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.4,3.6,-7.6,6.2,0,EAVE)
    s.roof_hip(-7.4,3.6,-7.6,6.2,EAVE,9.0,3.2)
    s.walls(-1.6,1.8,6.2,8.0,0,7.0)  # stair tower, front centre
    s.roof_hip(-1.6,1.8,6.2,8.0,7.0,TOTAL,1.4)
    s.walls(3.6,7.4,1.0,7.6,0,5.6)  # east two-tier veranda block
    s.roof_hip(3.6,7.4,1.0,7.6,5.6,6.6,1.6)
    # Stage 2: openings/features
    F=((-7.4,6.2),(3.6,6.2)); TF=((-1.6,8.0),(1.8,8.0)); VF=((3.6,7.6),(7.4,7.6)); E=((7.4,7.6),(7.4,1.0)); W=((-7.4,-7.6),(-7.4,6.2)); Bk=((3.6,-7.6),(-7.4,-7.6))
    s.win(TF,0.5,1.1,2.6,5.6,'arch')  # round-arched plate glass, tower
    for t in (0.15,0.38,0.82):
        s.win(F,t,0.9,1.1,2.9); s.win(F,t,0.9,3.9,5.7)
    for t in (0.2,0.5,0.8):
        s.win(VF,t,1.2,0.7,2.7); s.win(VF,t,0.95,3.6,5.2)  # veranda tiers
        s.win(E,t,1.1,0.7,2.7); s.win(E,t,0.9,3.6,5.2)
    s.win(VF,0.12,1.0,0.15,2.5,'door')
    for t in (0.2,0.45,0.7,0.9):
        s.win(W,t,0.9,1.1,2.9); s.win(W,t,0.9,3.9,5.7)
        s.win(Bk,t,0.9,1.1,2.9); s.win(Bk,t,0.9,3.9,5.7)
    s.win(Bk,0.55,1.0,0.15,2.5,'door')
    # Stage 3: materials/refinement
    s.band(-7.4,3.6,-7.6,6.2,6.15,6.4,mat='trim')
    s.band(3.6,7.4,1.0,7.6,2.95,3.2,mat='trim')  # veranda tier division
    for u,v in ((-6.6,6.9),(-7.9,4.8)):  # NW hexagonal bays (prism approx)
        s.cyl(u,v,1.15,0,3.1,mat='wall',seg=6); s.cone(u,v,1.35,3.1,4.1,seg=6)
    s.dormer(-4.5,3.4,'N',6.5,w=1.0,h=1.1); s.dormer(1.5,-4.8,'S',6.5,w=1.0,h=1.1)
    s.chimney(-2.5,-1.5,8.0,10.0,0.8)
    s.box(-7.5,7.5,-7.7,8.1,-0.05,0.45,mat='accent')  # stone foundation plinth
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
