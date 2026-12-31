#!/usr/bin/env python3
"""Fern--Marylyn Apartments (2579 Adams Ave., Ogden).
Evidence: Fern/Marylyn: two joined 3-story brick flat-roof buildings; Fern (north, 1926) narrow end to Adams, centered entrance framed by full-height dark-brick pilasters + raised parapet, dark brick over windows, diamond brick sections above upper windows, light accents; Marylyn (south, 1923) horizontal, two vestibules in south facade, lower roofline, decorative metal canopies. Photo p.1: Adams front, Fern right taller, Marylyn left lower.
MATCH: Point-in-footprint score 90, 466 m2 joined trace; accepted, modelled as two stepped volumes in one trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002163"; NAME='Fern--Marylyn Apartments'; GERS="7bf3616f-d659-42d2-8d01-601bc4fb2c1f"
ANG=0; EAVE=10.8; TOTAL=12.3
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96805507,41.218799)
FOOTPRINTS=[
 {'gersId': '7bf3616f-d659-42d2-8d01-601bc4fb2c1f', 'version': 2, 'outline': [[-111.967909, 41.2186823], [-111.9679048, 41.2189048], [-111.9680889, 41.2189067], [-111.9680908, 41.2188071], [-111.9681673, 41.218808], [-111.9681696, 41.2186851], [-111.967909, 41.2186823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000043209738f2fd5bc0665b17c8fd9b44400d69f926f2fd5bc0fd778e12059c4440b847252bf5fd5bc009b07e22059c4440be631d33f5fd5bc0f950fdde019c4440a0a3fa73f6fd5bc0350d8ae6019c4440cf3ea07df6fd5bc0ae4f94dffd9b444043209738f2fd5bc0665b17c8fd9b4440",-111.96805507,41.218799)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,10.8)
     block(s,U0+0.7,U1-0.7,CV+1,V1-0.7,11.6)  # Fern north, raised parapet
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),6,1.5,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),6,1.5,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),6,1.5,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.1,9.9)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     s.box(min(U0+0.7,U0+0.7+-1*1.7),max(U0+0.7,U0+0.7+-1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,CV+1,10.8,11.20000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.25,10.8,mat='trim',off=0.13)
     for i in range(2):
      v=V0+Dp*(i+0.5)/2; s.box(U0+0.7-0.28,U0+0.7+0.28,v-0.32,v+0.32,0,10.8,mat='wall')
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.4,12.3,w=0.75)  # seated on flat roof
     for v in (CV+3.5,CV+7): s.box(U0+0.35,U0+0.85,v-0.55,v+0.55,9.2,10.3,mat='accent')  # diamond brick panels (dark accent)
def stage5(s):
    # Fern-Marylyn: height step sharpened, pilasters/diamonds, Marylyn vestibules
    block(s,U0+0.7,U1-0.7,CV+1,V1-0.7,11.9)  # Fern (north) raised parapet, taller than Marylyn
    s.box(U0+0.15,U1-0.15,CV+0.6,V1-0.15,11.9,12.3,mat='roof')
    s.seg((U0+0.62,CV+1.2),(U0+0.62,V1-1.2),10.8,11.9,mat='trim',off=0.10)  # step band, west
    v=CV+6.0
    s.win(((U0+0.7,v-1.1),(U0+0.7,v+1.1)),0.5,1.6,0.2,3.3,'door')  # Fern centred entrance
    for dv in (-1.75,1.75): s.box(U0+0.30,U0+0.82,v+dv-0.38,v+dv+0.38,0,11.9,mat='accent')  # full-height dark pilasters
    s.box(U0-0.55,U0+0.7,v-2.2,v+2.2,3.45,3.72,mat='roof')  # Fern canopy
    for vv in (CV+3.2,CV+8.8):  # diamond brick sections above upper windows
        for (hw,h0,h1) in ((0.30,9.0,9.4),(0.75,9.4,9.9),(0.30,9.9,10.3)):
            s.box(U0+0.30,U0+0.78,vv-hw,vv+hw,h0,h1,mat='accent')
    for u in (CU-5.2,CU+5.2):  # Marylyn two south vestibules
        s.walls(u-2.1,u+2.1,V0-1.45,V0+0.7,0,7.4)
        s.box(u-2.5,u+2.5,V0-1.85,V0+0.7,7.4,7.72,mat='roof')
        s.win(((u-1.0,V0-1.45),(u+1.0,V0-1.45)),0.5,1.5,0.2,3.2,'door')
        s.box(u-2.3,u+2.3,V0-2.15,V0+0.4,3.4,3.66,mat='roof')  # decorative metal canopy
        s.win(((u-1.3,V0-1.45),(u+1.3,V0-1.45)),0.5,2.1,4.7,6.7)
        s.steps(((u-1.3,V0-1.7),(u+1.3,V0-1.7)),0.5,w=2.3,top=0.45,n=3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 10.8, cornice 11.350000000000001, chimney 12.3; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
