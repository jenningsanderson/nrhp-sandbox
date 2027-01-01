#!/usr/bin/env python3
"""Christensen, Herbert & Lillian, House (980 Zion Park Blvd., Springdale).
Evidence: 1930-36 1.5-story storybook/Tudor-Craftsman cottage, 23x44 ft, narrow end to street, facade angled southeast; stucco with cobblestone tapered corner piers and window surrounds, sandstone foundation, steep wood-shingle roof hipped front/rear with bellcast eaves and ball finials, two south dormers + one north, recessed porch at southeast corner, paired front windows under decorative stone arches with keystones, brick chimney center-south of ridge. Nomination photos viewed (front/south).
MATCH: NRHP point is ~780 m west of the house; candidates there rejected. Reassigned to f43d8c3f at published 980 Zion Park Blvd location (37.188286,-113.000986), 141 m2, Shell station NE as in inn directions; size/orientation converge with 23x44 ft + porch/wing.
Frame: u at -28 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="100004812"; NAME='Christensen, Herbert & Lillian, House'; GERS="f43d8c3f-57cf-4860-bc7a-2218e5d09776"
ANG=-28; EAVE=3.4; TOTAL=7.2
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.42, 0.30, 0.20, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-113.001055025, 37.18829225)
FOOTPRINTS=[
 {'gersId': 'f43d8c3f-57cf-4860-bc7a-2218e5d09776', 'version': 2, 'outline': [[-113.0009541, 37.1882965], [-113.0011066, 37.1883615], [-113.0011559, 37.188288], [-113.0010035, 37.188223], [-113.0009541, 37.1882965]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000413c9a10f405cc0c3b986191a984240d3b36a2112405cc0aa29c93a1c984240a32c32f012405cc0581d39d2199842409eebfb7010405cc071adf6b0179842400413c9a10f405cc0c3b986191a984240",-113.001055025,37.18829225)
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
    def PORCH(u0,u1,v0,v1,deck,roofh,edge,ncol=4):
        s.box(u0,u1,v0,v1,0,deck,mat='trim')
        s.box(u0-0.15,u1+0.15,v0-0.15,v1+0.15,roofh,roofh+0.18,mat='roof')
        if edge in 'SN':
            v=v0+0.25 if edge=='S' else v1-0.25
            for i in range(ncol):
                u=u0+0.3+(u1-u0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u0+0.2,v),(u1-0.2,v)),deck+0.05,deck+0.85,n=max(5,int((u1-u0)*2)))
        else:
            u=u0+0.25 if edge=='W' else u1-0.25
            for i in range(ncol):
                v=v0+0.3+(v1-v0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u,v0+0.2),(u,v1-0.2)),deck+0.05,deck+0.85,n=max(5,int((v1-v0)*2)))
    # u along 44-ft depth (front at u+ / southeast), v across 23-ft width
    s.box(CU-6.7,CU+6.7,CV-3.5,CV+3.5,0,0.7,mat='trim')
    s.walls(CU-6.7,CU+6.7,CV-3.5,CV+3.5,0.7,3.4)
    # steep front/rear gables (ridge perpendicular to street), bellcast eave skirt
    s.roof_gable(CU-6.7,CU+6.7,CV-3.5,CV+3.5,3.4,7.2,axis='u',over=0.5)
    s.box(CU-7.15,CU+7.15,CV-3.95,CV+3.95,3.22,3.42,mat='roof')
    s.brackets(((CU-6.5,CV-3.85),(CU+6.5,CV-3.85)),3.22,n=16)
    s.brackets(((CU-6.5,CV+3.85),(CU+6.5,CV+3.85)),3.22,n=16)
    # rear projecting wing (west)
    s.walls(CU-7.6,CU-6.2,CV-1.8,CV+1.8,0.7,3.0)
    s.roof_gable(CU-7.6,CU-6.2,CV-1.8,CV+1.8,3.0,4.6,axis='u',over=0.3)
    # front (u+) paired arched windows + recessed SE porch
    W((CU+6.7,CV-3.5),(CU+6.7,CV+3.5),[0.28,0.52],1.15,1.05,3.25,'arch')
    W((CU+6.7,CV-3.5),(CU+6.7,CV+3.5),[0.40],0.75,4.3,6.1,'arch')
    W((CU+6.7,CV-3.5),(CU+6.7,CV+3.5),[0.82],1.0,0.7,2.9,'door')
    PORCH(CU+5.2,CU+7.3,CV+1.6,CV+3.6,0.7,3.1,'E',ncol=3)
    s.steps(((CU+7.3,CV+1.8),(CU+7.3,CV+3.4)),0.5,w=1.6,top=0.7,n=4)
    # cobblestone tapered corner piers
    # tapered cobblestone corner piers (roof-brown cobble vs stucco), stacked taper
    for uu,vv in ((CU+6.7,CV-3.5),(CU+6.7,CV+3.5),(CU-6.7,CV-3.5),(CU-6.7,CV+3.5)):
        for k,(hh0,hh1,ww) in enumerate(((0.0,1.2,0.62),(1.2,2.3,0.52),(2.3,3.4,0.42))):
            s.box(uu-ww,uu+ww,vv-ww,vv+ww,hh0,hh1,mat='roof')
    # cobblestone row above sandstone foundation + stone keystones over front arches
    s.band(CU-6.7,CU+6.7,CV-3.5,CV+3.5,0.7,0.95,mat='roof',off=0.10)
    for vv in (CV-1.54,CV+0.14):
        s.box(CU+6.55,CU+6.95,vv-0.16,vv+0.16,3.2,3.75,mat='trim')
    # hexagonal porch column on half-height sandstone pier (SE corner)
    s.box(CU+6.85,CU+7.45,CV+2.95,CV+3.55,0.7,1.9,mat='roof')
    s.cyl(CU+7.15,CV+3.25,0.20,1.9,3.1,mat='trim',seg=6)
    # side windows, dense rhythm; dormers south (v-) x2, north x1
    W((CU-6.0,CV-3.5),(CU+6.0,CV-3.5),[0.12,0.32,0.52,0.72,0.90],0.95,1.2,2.9)
    W((CU-6.0,CV+3.5),(CU+6.0,CV+3.5),[0.15,0.38,0.62,0.85],0.95,1.2,2.9)
    W((CU-6.7,CV-3.5),(CU-6.7,CV+3.5),[0.3,0.7],0.9,1.2,2.8)
    s.dormer(CU+2.8,CV-3.2,'S',3.7,w=1.35,h=1.8,depth=1.9)
    s.dormer(CU-1.8,CV-3.2,'S',3.7,w=1.35,h=1.8,depth=1.9)
    s.dormer(CU+0.6,CV+3.2,'N',3.7,w=1.35,h=1.8,depth=1.9)
    # brick chimney seated into roof slope, to scale
    s.chimney(CU+0.4,CV-0.8,4.6,7.7,w=0.58,mat='roof')
    # ball finials on gable/hip ends
    for uu in (CU-6.7,CU+6.7):
        s.cyl(uu,CV,0.13,7.1,7.55,mat='trim',seg=8)
        s.cyl(uu,CV,0.24,7.5,7.82,mat='trim',seg=10)
    s.band(CU-6.7,CU+6.7,CV-3.5,CV+3.5,0.7,1.05,mat='trim',off=0.09)
    s.band(CU-6.7,CU+6.7,CV-3.5,CV+3.5,3.15,3.4,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/ridge 7.2 m: steep 1.5-story roof from photo vs 7.0 m facade width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
