#!/usr/bin/env python3
"""Blake, Wallace, House (S of St. George, St. George).
Evidence: One-story three-bay coursed-rubble limestone farmhouse, stone chimney at east gable end, centered rear projecting bay with hipped roof forming T, east wing extending back forming L, lean-to shed along east side; flat wood lintels, largest windows flanking original entry; granary west. Photo p.1 viewed front/east side looking northwest: stone cottage, steep shingle gable, lower wing with open shed porch.
MATCH: Candidate 50ce73f6 nearest 23.4 m, score 16.6, 165 m2 L-trace; size/form convergence only, identity_held.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="78002709"; NAME='Blake, Wallace, House'; GERS="50ce73f6-fef8-4a34-a916-665a10771da4"
ANG=0; EAVE=3.6; TOTAL=5.6
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-113.60533500000001, 37.046769000000005)
FOOTPRINTS=[
 {'gersId': '50ce73f6-fef8-4a34-a916-665a10771da4', 'version': 2, 'outline': [[-113.605366, 37.046723], [-113.6052, 37.046727], [-113.605202, 37.046812], [-113.605438, 37.046808], [-113.605437, 37.046771], [-113.605367, 37.046773], [-113.605366, 37.046723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000010070951be665cc04a7cee04fb85424082e2c798bb665cc08b6b7c26fb854240535e2ba1bb665cc0ba8784effd8542405d70067fbf665cc07898f6cdfd85424074b2d47abf665cc05bb39597fc854240f8c43a55be665cc0fcaa5ca8fc85424010070951be665cc04a7cee04fb854240",-113.60533500000001,37.046769000000005)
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
    # compact documented house within trace, not sprawling to trace edges
    s.box(U0+3.2,U1-2.2,V0+0.4,V1-0.4,0,0.4,mat='trim')
    s.walls(U0+3.4,CU+0.8,V0+0.6,CV+2.0,0.4,3.6)
    s.roof_gable(U0+3.4,CU+0.8,V0+0.6,CV+2.0,3.6,5.7,axis='u',over=0.35)
    s.walls(CU-2.8,CU+0.2,CV+2.0,V1-0.5,0.4,3.1)
    s.roof_hip(CU-2.8,CU+0.2,CV+2.0,V1-0.5,3.1,4.7,inset=1.5,over=0.3)
    s.walls(CU+0.8,U1-2.4,V0+0.6,V1-0.8,0.4,3.0)
    s.roof_gable(CU+0.8,U1-2.4,V0+0.6,V1-0.8,3.0,4.6,axis='v',over=0.3)
    # front (south): central entry flanked by largest windows; wing paired windows
    W((U0+3.6,V0+0.6),(CU+0.6,V0+0.6),[0.5],1.15,0.4,2.9,'door')
    W((U0+3.6,V0+0.6),(CU+0.6,V0+0.6),[0.16,0.84],1.1,1.1,3.0)
    W((CU+1.0,V0+0.6),(U1-2.6,V0+0.6),[0.3,0.7],1.0,1.1,2.8)
    W((U0+3.4,V0+1.0),(U0+3.4,CV+1.6),[0.5],0.95,1.1,2.9)
    W((U1-2.4,V0+1.0),(U1-2.4,V1-1.2),[0.35,0.7],0.95,1.1,2.8)
    W((CU-2.6,V1-0.5),(CU+0.0,V1-0.5),[0.3,0.7],0.9,1.1,2.7)
    W((U0+3.6,CV+2.0),(CU+0.6,CV+2.0),[0.25,0.75],0.9,1.1,2.8)
    W((CU+1.0,V1-0.8),(U1-2.6,V1-0.8),[0.3,0.7],0.9,1.1,2.7)
    # open lean-to shed porch along east side, inside trace, on columns
    PORCH(U1-4.2,U1-2.4,V0+0.6,V1-0.8,0.25,2.65,'E',ncol=4)
    # stone chimney at east gable end, to scale and seated; smaller rear chimney
    s.chimney(CU+0.55,CV+0.7,3.4,6.1,w=0.62,mat='wall')
    s.chimney(CU-1.3,V1-1.2,3.6,5.2,w=0.55,mat='wall')
    s.band(U0+3.4,CU+0.8,V0+0.6,CV+2.0,3.3,3.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 5.6 m one story from photo vs ~15 m combined length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
