#!/usr/bin/env python3
"""Clinton Armory (94000281), 723 S. Thirteenth St., Clinton.
Evidence read/viewed: 1935-37 WPA Clinton Armory, one story red brick with cast-concrete detailing, 140ft N-S x 125ft E-W. North drill hall under barrel roof, flat-roofed south offices/garage, castellated/stepped south parapet, stepped entry bay with compound arched portal, pilasters with pediment caps and diamond insets, tall narrow steel multi-light windows, west vehicle doors (4 south + 1 drill hall), north window pairs with central doors, east irregular windows, flagpole and 45th Division diamond sign over south entry. Photos 1-5 viewed.
MATCH: score 90.0 point-in-footprint; bbox 38.6x42.7m matches documented 125x140ft, but outline area 1117m2 is L-shaped missing SE quadrant (ML roof segmentation); modelled documented rectangle rooted in bbox, discrepancy flagged, not silently sculpted around. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, u -19.9..18.7m, v -19.0..23.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000281"; NAME="Clinton Armory"; GERS="15c0917e-0f05-44e6-8911-1415556c78e5"
ANG=0.0; EAVE=5.2; TOTAL=8.6; U0,U1=-19.9,18.7; V0,V1=-19.0,23.7
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-98.97568419,35.50690574)
FOOTPRINTS=[{'gersId': '15c0917e-0f05-44e6-8911-1415556c78e5', 'version': 4, 'outline': [[-98.9754774, 35.5071134], [-98.9758946, 35.5071197], [-98.9759034, 35.5067356], [-98.9757892, 35.5067338], [-98.9757862, 35.506864], [-98.9757299, 35.5068632], [-98.9757291, 35.5068967], [-98.9755254, 35.5068936], [-98.9755248, 35.506919], [-98.9754819, 35.5069184], [-98.9754774, 35.5071134]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000002dbfc2386ebe58c0832e8617e9c04140f4d59f0e75be58c023545f4ce9c0414089c3883375be58c006dc4eb6dcc041408f728b5473be58c08f6335a7dcc04140d738f64773be58c087c267ebe0c04140ae8ed25b72be58c0e0c5b1e4e0c041405a90775872be58c0a479b6fde1c04140b55a16026fbe58c09e46b5e3e1c04140f71b92ff6ebe58c04b5cc7b8e2c04140c295a24b6ebe58c0cedebeb3e2c041402dbfc2386ebe58c0832e8617e9c04140",-98.97568419,35.50690574)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def barrel(s,u0,u1,v0,v1,eave,top):
    # barrel vault, ridge along u, arc across v (explicit strips)
    import math as _m
    n=14
    for i in range(n):
        a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
        ha=eave+(top-eave)*_m.sin(_m.pi*(a-v0)/(v1-v0))**0.7
        hb=eave+(top-eave)*_m.sin(_m.pi*(b-v0)/(v1-v0))**0.7
        s.B.roof_quad("roof",(s.T(u0,a),ha),(s.T(u1,a),ha),(s.T(u1,b),hb),(s.T(u0,b),hb))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - flat south section, barrel-roof north drill hall
    s.walls(U0,U1,V0,2.0,0,5.2)
    s.walls(U0,U1,2.0,V1,0,5.8)
    s.box(U0,U1,V0,2.0,5.2,5.35,mat='roof')
    barrel(s,U0,U1,2.0,V1,5.8,8.6)
    # Stage 2: openings
    s.win(S,0.52,1.8,0.2,3.4,'door')                    # south main entry
    for t in (0.18,0.30,0.38,0.66,0.74,0.86):
        s.win(S,t,1.1,1.2,4.4)
    s.win(S,0.06,1.0,1.2,4.0)                           # garage window west bay
    WS=((U0,V0),(U0,2.0)); WN=((U0,2.0),(U0,V1))
    for t in (0.15,0.38,0.61,0.84):
        s.win(WS,t,3.2,0.1,3.6)                         # west overhead vehicle doors
    s.win(WN,0.5,3.4,0.1,3.8)                           # drill hall overhead door
    for t in (0.18,0.28,0.72,0.82):
        s.win(WN,t,1.1,1.4,4.6)
    s.win(WN,0.36,1.1,0.2,3.0,'door')
    for t in (0.12,0.24,0.36,0.64,0.76,0.88):
        s.win(N,t,1.1,1.4,4.6)                          # north drill hall windows
    s.win(N,0.47,1.1,0.2,3.2,'door'); s.win(N,0.53,1.1,0.2,3.2,'door')
    ES=((U1,V0),(U1,2.0)); EN=((U1,2.0),(U1,V1))
    for t in (0.25,0.5,0.75):
        s.win(ES,t,1.1,1.2,4.4)
    s.win(EN,0.4,1.1,1.4,4.6); s.win(EN,0.7,1.1,1.4,4.6)
    # Stage 3: stepped entry bay, pilasters/caps, castellated parapet, flagpole, sign
    s.box(-3.4,0.6,V0-0.7,V0,0,6.4,mat='wall')
    s.box(-2.6,-0.2,V0-0.85,V0-0.7,6.4,7.1,mat='trim')
    s.win((( -3.4,V0-0.7),(0.6,V0-0.7)),0.5,1.8,0.2,3.6,'arch')
    for u in (-19.5,-12.0,-5.0,3.0,10.0,18.3):
        s.box(u-0.45,u+0.45,V0-0.35,V0+0.05,0,5.9,mat='wall')
        s.box(u-0.6,u+0.6,V0-0.45,V0+0.05,5.9,6.25,mat='trim')   # pediment caps (simplified)
    for v in (-16.0,-6.0,4.0,14.0,23.0):
        s.box(U0-0.35,U0+0.05,v-0.45,v+0.45,0,6.1,mat='wall')
        s.box(U0-0.45,U0+0.05,v-0.6,v+0.6,6.1,6.45,mat='trim')
    for i in range(12):                                  # castellated south parapet
        u=U0+1.5+i*3.1
        s.box(u,u+1.5,V0-0.1,V0+0.35,5.35,5.95,mat='wall')
    s.band(U0,U1,V0,2.0,5.05,5.35,mat='trim',off=0.12)   # cast concrete coping
    s.column(-1.4,V0-0.4,7.1,13.0,0.05,mat='trim')       # flagpole
    s.box(-2.0,-0.8,V0-0.95,V0-0.8,4.6,5.7,mat='accent') # 45th Division diamond sign (simplified)
    s.steps(S,0.52,w=3.0,top=0.5,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
