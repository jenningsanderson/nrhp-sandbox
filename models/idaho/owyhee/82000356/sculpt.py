#!/usr/bin/env python3
"""Bruneau Episcopal Church (82000356), Off ID 51, Bruneau.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1911 shiplap frame Gothic Revival church, rectangular nave, enclosed sacristy, front-facing gabled roof, outset gable-roofed porch/belfry entry tower with open belfry, four lancet windows each nave side, one lancet each side of porch, triangular light over double doors, small cross on main ridge. Photo from south-southeast viewed.
MATCH: Nearest footprint 1.5 m, 198.4 m2, 21.1x9.9 m E-W; length includes porch/belfry west and sacristy east, wider than nave so nave modelled inset. Next candidate 52.4 m2 at 4.7 m rejected as fragment/neighbour, not the 4-lancet nave. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.1m at 0deg, v depth 9.9m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (HELD round): open railed belfry stage built between porch and belfry gable (no bell, per text); sacristy shrunk; true bisected triangular light over doors. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="82000356"; NAME="Bruneau Episcopal Church"; GERS="87f44b3d-b526-40cd-92c7-97fc090ff768"
ANG=0; EAVE=3.7; TOTAL=7.3; W=21.11; D=9.88
U0=-10.56; U1=10.56; V0=-4.94; V1=4.94
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-115.798572200,42.880599200)
FOOTPRINTS=[
 {'gersId': '87f44b3d-b526-40cd-92c7-97fc090ff768', 'version': 5, 'outline': [[-115.7984453, 42.8806439], [-115.7987016, 42.8806398], [-115.7986991, 42.8805545], [-115.7984428, 42.8805586], [-115.7984453, 42.8806439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000046c950ba19f35cc001f676f0b8704540d3d050ed1df35cc02a4712ceb87045400e76d4e21df35cc03eec8502b6704540826ed4af19f35cc0149bea24b670454046c950ba19f35cc001f676f0b8704540",-115.798572200,42.880599200)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    def tri(mat,a,b,c): s.B.g.triangle(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]))
    pwalls(-6.0,8.0,-3.4,3.4,0,EAVE)
    s.roof_gable(-6.0,8.0,-3.4,3.4,EAVE,TOTAL,axis='u',over=0.4)
    pwalls(-10.4,-6.0,-2.3,2.3,0,3.1)  # enclosed entry porch
    s.walls(8.0,10.1,-2.2,2.2,0,2.7)  # sacristy, shrunk to photo scale
    s.roof_gable(8.0,10.1,-2.2,2.2,2.7,3.9,axis='u',over=0.3)
    # open belfry stage between porch roof and its gable: floor, corner posts, rails, top plate; no bell (text: bell gone)
    s.box(-10.45,-5.95,-2.35,2.35,3.1,3.28,mat='trim')  # belfry floor over porch
    for u in (-10.15,-6.25):
        for v in (-2.05,2.05): s.box(u-0.11,u+0.11,v-0.11,v+0.11,3.28,4.7,mat='trim')  # belfry posts
    s.rail(((-10.15,-2.05),(-10.15,2.05)),3.28,4.05,n=7)  # open belfry rail, west
    s.rail(((-10.15,2.05),(-6.25,2.05)),3.28,4.05,n=7)  # rail, north
    s.rail(((-6.25,-2.05),(-10.15,-2.05)),3.28,4.05,n=7)  # rail, south
    s.band(-10.4,-6.0,-2.3,2.3,4.42,4.7,mat='trim',off=0.06)  # belfry top plate/bed molding
    s.roof_gable(-10.5,-5.9,-2.5,2.5,4.7,6.5,axis='u',over=0.35)  # belfry gable, just below main ridge
    for t in (0.16,0.39,0.62,0.85): s.win(((-6.0,-3.4),(8.0,-3.4)),t,0.85,1.15,3.15,'gothic'); s.win(((8.0,3.4),(-6.0,3.4)),t,0.85,1.15,3.15,'gothic')  #S2 four lancets/side, regular
    s.win(((-6.0,-3.4),(-6.0,3.4)),0.16,0.8,1.15,3.0,'gothic'); s.win(((-6.0,-3.4),(-6.0,3.4)),0.84,0.8,1.15,3.0,'gothic')  #S2 forward lancets flanking porch
    s.win(((-10.4,2.3),(-10.4,-2.3)),0.5,1.5,0.25,2.55,'door')  #S2 double doors
    # bisected triangular light over the doors (not a gothic window)
    tri('trim',(-10.47,-0.68,2.6),(-10.47,0.68,2.6),(-10.47,0,3.12))
    tri('accent',(-10.51,-0.56,2.64),(-10.51,0.56,2.64),(-10.51,0,3.04))
    s.box(-10.53,-10.49,-0.035,0.035,2.64,3.04,mat='trim')  # triangular-light bisection
    s.box(-6.15,-5.95,-0.09,0.09,TOTAL,TOTAL+0.75,mat='trim'); s.box(-6.15,-5.95,-0.34,0.34,TOTAL+0.42,TOTAL+0.58,mat='trim')  # ridge cross #S3
    s.band(-10.4,-6.0,-2.3,2.3,2.85,3.1,mat='trim',off=0.07)  #S3
    s.steps(((-10.4,2.3),(-10.4,-2.3)),0.5,w=2.0,top=0.25,n=2)  #S3
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.3m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
