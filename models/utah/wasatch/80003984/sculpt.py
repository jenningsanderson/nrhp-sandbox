#!/usr/bin/env python3
"""Fisher, David, House (125 E. 400 South, Heber City).
Evidence: 1892 David Fisher House: 1.5-story brick Queen Anne, irregular plan/massing, bell-cast hip roof broken by half-octagonal roof over left bay and bell-cast pyramidal roof over right rectangular bay projecting at 45 degrees, porch with simplified Eastlake turned columns/knobs/spindle bands, enclosed west porch in white clapboard, rectangular dormer on east front bay, garage south connected by covered walkway (garage NOT modelled). Photos p.1 viewed (south side facing north, front porch). Section 7 read.
MATCH: Top candidate score 38.1, margin 5.1 over 260 m2 north neighbour, 182 m2, 1.9 m; identity held (close second candidate).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003984"; NAME='Fisher, David, House'; GERS="6403a758-3b2f-42e3-b900-b5414b0ccb10"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.41138975, 40.50201045)
FOOTPRINTS=[
 {'gersId': '6403a758-3b2f-42e3-b900-b5414b0ccb10', 'version': 2, 'outline': [[-111.4114129, 40.5019389], [-111.4113164, 40.5019378], [-111.4113151, 40.5020064], [-111.4113378, 40.5020066], [-111.4113363, 40.5020882], [-111.4114932, 40.5020899], [-111.4114947, 40.5020084], [-111.4114116, 40.5020074], [-111.4114129, 40.5019389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c3a9c59654da5bc08c0bac883f404440be93050253da5bc027d0717f3f40444076b691fc52da5bc0fc30e7be41404440f3a6c75b53da5bc026b094c041404440170a7d5553da5bc0905a176d44404440b02193e755da5bc072135a7b444044408dbedded55da5bc09d28aecf414044407bcc519154da5bc0ccac4ac741404440c3a9c59654da5bc08c0bac883f404440",-111.41138975,40.50201045)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5: bell-cast hip + distinct bay roofs, house inset in trace
    s.box(CU-5.6,CU+5.6,V0+2.6,V1-2.6,0,0.6,mat='trim')
    s.walls(CU-5.6,CU+5.6,V0+2.6,V1-2.6,0.6,4.6)
    s.roof_hip(CU-6.5,CU+6.5,V0+1.7,V1-1.7,4.15,5.25,1.05,over=0.3)
    s.roof_hip(CU-6.0,CU+6.0,V0+2.2,V1-2.2,4.85,6.15,1.9,over=0.28)
    s.roof_hip(CU-5.6,CU+5.6,V0+2.6,V1-2.6,5.7,7.7,2.9,over=0.25)
    W((CU-5.6,V1-2.6),(CU+5.6,V1-2.6),[0.5],1.15,0.6,2.9,'door')
    W((CU-5.6,V0+2.6),(CU+5.6,V0+2.6),[0.22,0.5,0.78],1.0,1.1,3.0)
    W((CU-5.6,V0+2.6),(CU-5.6,V1-2.6),[0.3,0.68],1.0,1.1,3.0)
    W((CU+5.6,V0+2.6),(CU+5.6,V1-2.6),[0.3,0.68],1.0,1.1,3.0)
    s.dormer(CU,V1-3.9,'N',5.15,w=1.5,h=1.35,depth=1.5)
    s.cyl(CU-4.6,V1-2.4,2.05,0.6,4.6,seg=8)
    s.cone(CU-4.6,V1-2.4,2.55,4.6,5.65,seg=8); s.cone(CU-4.6,V1-2.4,1.8,5.6,6.9,seg=8)
    W((CU-6.5,V1-0.55),(CU-2.7,V1-0.55),[0.2,0.5,0.8],0.95,1.1,3.1,'arch')
    s.prism([(CU+2.9,V1-2.6),(CU+5.9,V1-2.6),(CU+6.6,V1-0.9),(CU+4.4,V1+0.15),(CU+2.2,V1-0.9)],0.6,4.6,mat='wall')
    s.pyramid(CU+4.4,V1-1.25,2.45,2.0,4.6,6.85)
    W((CU+3.1,V1-0.35),(CU+5.7,V1-0.35),[0.25,0.75],0.95,1.1,3.1,'arch')
    s.roof_hip(CU-2.7,CU+2.2,V1-2.6,V1-0.2,3.2,4.05,0.95,over=0.28)
    for t in (0.06,0.3,0.5,0.7,0.94):
        u=CU-2.7+4.9*t; s.column(u,V1-0.45,0.6,3.25,0.11)
        s.box(u-0.18,u+0.18,V1-0.63,V1-0.27,3.02,3.26,mat='trim')
    s.box(CU-2.7,CU+2.2,V1-2.6,V1-0.2,0.3,0.62,mat='trim')
    s.rail(((CU-2.55,V1-0.45),(CU+2.05,V1-0.45)),0.62,1.5,n=10)
    s.rail(((CU-2.55,V1-0.45),(CU+2.05,V1-0.45)),2.72,3.18,n=10)
    s.walls(CU-6.9,CU-5.6,V0+4.5,V0+8.5,0.6,3.3,mat='trim')
    s.roof_shed_u(CU-6.9,CU-5.5,V0+4.5,V0+8.5,3.05,3.65,over=0.2)
    s.chimney(CU,CV,6.4,8.3,0.75,mat='wall')
    s.band(CU-5.6,CU+5.6,V0+2.6,V1-2.6,4.32,4.62,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.6 m 1.5-story bell-cast hip; Overture height 4.64 m corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
