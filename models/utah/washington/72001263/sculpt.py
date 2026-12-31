#!/usr/bin/env python3
"""Deseret Telegraph and Post Office (On UT 15, Rockville).
Evidence: 1864 rectangular red sandstone rock house with gabled roof; small frame clapboard telegraph/post office c.1870s attached at west end, about 19x12 ft, shed-type roof; frame shed at rear of rock house; photo p.1 viewed: stone wall left, wood office front with door + window and DESERET TELEGRAPH sign, front looking south (facade north).
MATCH: Candidate b003b4e2 point-in-footprint, score 90.0, 130 m2 incl. house+office; accepted.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="72001263"; NAME='Deseret Telegraph and Post Office'; GERS="b003b4e2-bb9a-4837-b727-b195c2575d8a"
ANG=0; EAVE=4.6; TOTAL=6.4
WALL=[0.7, 0.48, 0.36, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.0435947, 37.16083895)
FOOTPRINTS=[
 {'gersId': 'b003b4e2-bb9a-4837-b727-b195c2575d8a', 'version': 1, 'outline': [[-113.0435276, 37.1608883], [-113.0436618, 37.1608883], [-113.0436618, 37.1607896], [-113.0435276, 37.1607896], [-113.0435276, 37.1608883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c9efc27c9425cc08f67e1fc9794424068c5dc5acb425cc08f67e1fc9794424068c5dc5acb425cc0bac4ecc0949442404c9efc27c9425cc0bac4ecc0949442404c9efc27c9425cc08f67e1fc97944240",-113.0435947,37.16083895)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0+0.1,U1-0.1,V0+0.8,V1-0.2,0,0.45,mat='trim')
    # rock house east
    s.walls(CU-0.4,U1-0.3,V0+1.2,V1-0.4,0.45,4.6)
    s.roof_gable(CU-0.4,U1-0.3,V0+1.2,V1-0.4,4.6,6.4,axis='u',over=0.35)
    # frame clapboard office west (cream trim) vs red sandstone rock house (wall)
    s.walls(U0+0.3,CU-0.4,CV-0.6,V1-0.6,0.45,3.4,mat='trim')
    # shed roof sloping down to front (north, v+), not a gable
    s.roof_shed_v(U0+0.3,CU-0.4,CV-0.6,V1-0.6,4.25,3.45,over=0.32)
    # horizontal clapboard shadow lines on office front/west
    for hh in (1.0,1.55,2.1,2.65,3.2):
        s.box(U0+0.28,CU-0.38,V1-0.68,V1-0.56,hh,hh+0.07,mat='roof')
        s.box(U0+0.22,U0+0.34,CV-0.55,V1-0.65,hh,hh+0.07,mat='roof')
    # rear frame shed behind rock house
    s.walls(CU+0.6,U1-0.8,V0+0.15,V0+1.25,0.45,2.7,mat='trim')
    s.roof_shed_v(CU+0.6,U1-0.8,V0+0.15,V0+1.25,2.75,3.35,over=0.22)
    # office front (north): door + window + sign band
    W((U0+0.5,V1-0.6),(CU-0.6,V1-0.6),[0.38],1.1,0.45,2.9,'door')
    W((U0+0.5,V1-0.6),(CU-0.6,V1-0.6),[0.78],1.0,1.2,3.0)
    s.box(U0+0.45,CU-0.55,V1-0.80,V1-0.52,3.02,3.42,mat='accent')
    W((U0+0.3,CV-0.2),(U0+0.3,V1-1.0),[0.5],0.9,1.2,2.9)
    # rock house openings
    W((CU-0.1,V1-0.4),(U1-0.6,V1-0.4),[0.25,0.75],1.0,1.3,3.4)
    W((CU-0.1,V1-0.4),(U1-0.6,V1-0.4),[0.5],1.15,0.45,3.0,'door')
    W((CU-0.1,V0+1.2),(U1-0.6,V0+1.2),[0.25,0.75],1.0,1.3,3.4)
    W((U1-0.3,V0+1.6),(U1-0.3,V1-0.8),[0.35,0.7],0.95,1.3,3.4)
    W((U1-0.3,V0+1.6),(U1-0.3,V1-0.8),[0.52],0.7,4.9,5.9)
    s.chimney(U1-1.4,CV+1.8,4.9,6.9,w=0.6,mat='wall')
    s.steps(((U0+1.6,V1-0.5),(U0+3.4,V1-0.5)),0.5,w=1.6,top=0.45,n=3)
    s.band(CU-0.4,U1-0.3,V0+1.2,V1-0.4,4.3,4.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'House eave 4.6/ridge 6.4, office shed to 4.2 m from photo vs 11.9 m combined width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
