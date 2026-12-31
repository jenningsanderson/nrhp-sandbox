#!/usr/bin/env python3
"""Washington School (Main and Telegraph Sts., Washington).
Evidence: 1908-09 two-story sandstone school, truncated hipped roof, central gable dormer with returns on main (south) facade, symmetrical 7-over-7 piercing, round-arched entrance with arched fanlight/coupled sash above, red sandstone quoins/sills/lintels/voussoirs, plain boxed cornice; 1922 one-story hipped gym extension at rear (north). Photo p.1 viewed main facade from Telegraph St. Now Washington City Museum.
MATCH: NRHP point ~2.1 km north; candidates there rejected. Reassigned to named 'Washington City Museum' footprint 206ba7bc, 667 m2, two-block trace (school + rear gym) at 25 E Telegraph; name/form converge.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="80003992"; NAME='Washington School'; GERS="206ba7bc-29e6-4317-a7bf-87ec03309d50"
ANG=0; EAVE=8.6; TOTAL=12.4
WALL=[0.72, 0.5, 0.38, 1]; ROOF=[0.46, 0.30, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.509378975, 37.1307273375)
FOOTPRINTS=[
 {'gersId': '206ba7bc-29e6-4317-a7bf-87ec03309d50', 'version': 2, 'outline': [[-113.5092925, 37.1308855], [-113.5094495, 37.1308888], [-113.5094559, 37.130695], [-113.509511, 37.1306961], [-113.5095154, 37.1305628], [-113.509259, 37.1305574], [-113.5092521, 37.1307661], [-113.5092964, 37.130767], [-113.5092925, 37.1308855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000047e6913f98605cc0a30227dbc0904240ab5d13d29a605cc0d3b4d5f6c09042404650ebec9a605cc018601f9dba904240f27c06d49b605cc07d9b59a6ba904240bcf37ae69b605cc07f092648b6904240658c0fb397605cc01aa0d91ab6904240d6ba1e9697605cc076768df1bc9042401d7eed4f98605cc0b1321af9bc90424047e6913f98605cc0a30227dbc0904240",-113.509378975,37.1307273375)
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
    # south main school block + north 1922 gym
    s.box(U0+1.2,U1-1.2,V0+0.4,V1-0.4,0,0.7,mat='trim')
    s.walls(U0+1.4,U1-1.4,V0+0.6,CV-1.0,0.7,8.6)
    s.roof_hip(U0+1.4,U1-1.4,V0+0.6,CV-1.0,8.6,12.4,inset=6.0,over=0.5)
    s.walls(CU-7.6,CU+7.6,CV-1.0,V1-0.6,0.7,5.2)
    s.roof_hip(CU-7.6,CU+7.6,CV-1.0,V1-0.6,5.2,8.2,inset=4.6,over=0.45)
    # south facade: central arched entrance, 7-over-7 bays, central gable dormer
    W((U0+2.2,V0+0.6),(U1-2.2,V0+0.6),[0.5],2.7,0.7,5.3,'arch')
    W((U0+2.2,V0+0.6),(U1-2.2,V0+0.6),[0.5],1.5,5.55,7.0,'arch')
    W((U0+2.2,V0+0.6),(U1-2.2,V0+0.6),[0.05,0.20,0.35,0.65,0.80,0.95],1.15,1.8,4.6)
    W((U0+2.2,V0+0.6),(U1-2.2,V0+0.6),[0.05,0.20,0.35,0.5,0.65,0.80,0.95],1.15,5.4,8.0)
    # prominent central pediment dormer, seated into hip slope, arched window
    s.dormer(CU,V0+0.9,'S',7.7,w=3.6,h=3.1,depth=3.6)
    W((CU-1.8,V0+0.9),(CU+1.8,V0+0.9),[0.5],1.5,8.15,10.45,'arch')
    s.box(CU-2.05,CU+2.05,V0+0.65,V0+1.15,10.75,11.0,mat='trim')
    s.steps(((CU-1.8,V0+0.4),(CU+1.8,V0+0.4)),0.5,w=3.0,top=0.7,n=4)
    # side windows regular, gym tall windows
    for uu in (U0+1.4,U1-1.4):
        W((uu,V0+1.2),(uu,CV-1.6),[0.18,0.42,0.66,0.88],1.1,1.8,4.6)
        W((uu,V0+1.2),(uu,CV-1.6),[0.18,0.42,0.66,0.88],1.1,5.4,8.0)
    W((CU-7.6,CV-0.4),(CU-7.6,V1-1.2),[0.25,0.55,0.85],1.3,1.8,4.6)
    W((CU+7.6,CV-0.4),(CU+7.6,V1-1.2),[0.25,0.55,0.85],1.3,1.8,4.6)
    W((CU-6.8,V1-0.6),(CU+6.8,V1-0.6),[0.15,0.38,0.62,0.85],1.3,1.8,4.6)
    # red sandstone quoins (roof-red), segmented, at front corners
    for uu,vv in ((U0+1.4,V0+0.6),(U1-1.4,V0+0.6)):
        for k in range(6):
            ww=0.42 if k%2==0 else 0.34
            s.box(uu-ww,uu+ww,vv-ww,vv+ww,0.7+k*1.32,0.7+(k+1)*1.32,mat='roof')
    # chimney seated deep into roof slope (was floating), to scale
    s.chimney(CU+7.8,CV-5.5,7.6,12.9,w=0.72,mat='wall')
    s.band(U0+1.4,U1-1.4,V0+0.6,CV-1.0,8.25,8.6,mat='trim',off=0.1)
    s.band(U0+1.4,U1-1.4,V0+0.6,CV-1.0,4.95,5.25,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6/truncated hip 12.4 m two stories from photo vs ~23 m frontage.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
