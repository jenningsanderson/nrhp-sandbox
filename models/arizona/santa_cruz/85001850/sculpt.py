#!/usr/bin/env python3
"""Bowman, W. G., House (85001850), 112 Sierra, Nogales.
Evidence read/viewed: Text PDF not digitized; inventory form+photos in Photos PDF viewed incl. supplemental facade view looking northwest. c.1918 W.G. Bowman House, 2-story 80x50ft Neo-Classical Revival stucco/concrete, hip roof Spanish tile with intersecting pedimented gables, denticulated cornice, first-floor three-vertical-panel windows with toplight, central French-door entry, front porch and west carport supporting balconies above, medallions in frieze, balustrade above porch.
MATCH: identity_held assumptive nearest: score26.0 dist14.0m area210.7m2 (17x12m main block) on Sierra Ave; larger 395.6m2 candidate 23.4m east explicitly rejected (long axis NW-SE, across-street neighbour), smaller fragments rejected. Porch/carport modelled attached to main block.
Frame: u at 42deg, modelled block u[-11,11] v[-7,7] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001850"; NAME='Bowman, W. G., House'; GERS="41bf6ebc-a9ca-4ad7-8585-976860b65a48"
ANG=42; EAVE=6.8; TOTAL=9.0
WALL=[0.87, 0.82, 0.72, 1]; ROOF=[0.66, 0.38, 0.28, 1]; ACCENT=[0.35, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-110.93702450,31.34289285)
FOOTPRINTS=[{'gersId': '41bf6ebc-a9ca-4ad7-8585-976860b65a48', 'version': 1, 'outline': [[-110.9370491, 31.3427995], [-110.9369139, 31.342905], [-110.9369999, 31.3429862], [-110.9371351, 31.3428807], [-110.9370491, 31.3427995]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c2cfc99cf8bb5bc0cd9541b5c1573f40bdeab765f6bb5bc087a2409fc8573f40bdb66dcef7bb5bc0b4fa8ff1cd573f40c29b7f05fabb5bc0f9ed9007c7573f40c2cfc99cf8bb5bc0cd9541b5c1573f40",-110.93702450,31.34289285)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-11,11,-7,7  # 22x14m, toward documented 80x50ft (24.4x15.2m) on assumptive footprint
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def _ped(s,u0,u1,v0,v1,hb,ha,mat='trim'):
    # attached triangular pediment prism, front face at v1, back at v0
    for v in (v0,v1): s.B.g.triangle(mat,P(T(u0,v),hb),P(T(u1,v),hb),P(T((u0+u1)/2,v),ha))
    s.B.roof_quad(mat,(T(u0,v1),hb),(T((u0+u1)/2,v1),ha),(T((u0+u1)/2,v0),ha),(T(u0,v0),hb))
    s.B.roof_quad(mat,(T(u1,v1),hb),(T(u1,v0),hb),(T((u0+u1)/2,v0),ha),(T((u0+u1)/2,v1),ha))
def _dome(s,u,v,r,h0,h1,mat='roof'):
    # shallow saucer/dome profile from stacked rings (not a cone)
    n=6
    for i in range(n):
        a0=i/n; a1=(i+1)/n
        rr=r*math.cos(a0*math.pi/2*0.92)
        s.cyl(u,v,max(rr,0.12),h0+(h1-h0)*a0,h0+(h1-h0)*a1+0.02,mat=mat,seg=18)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.5)
    # Stage 2
    s.win(Bk,0.5,1.7,0.15,3.1,'door')
    for t in (0.16,0.34,0.66,0.84):
        s.win(Bk,t,1.35,0.85,3.15); s.win(Bk,t,1.15,4.15,6.25)
    s.win(Bk,0.5,1.3,4.15,6.25,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.05,1.1,3.0); s.win(seg,t,1.05,4.2,6.2)
    for t in (0.3,0.7): s.win(F,t,1.05,4.2,6.2)
    # Stage 3
    s.box(-7.5,7.5,-9.6,V0,3.35,3.6,mat='trim')
    for u in (-7,-3.5,0,3.5,7): s.column(u,-9.3,0,3.35,0.17)
    s.rail(((-7.5,-9.55),(7.5,-9.55)),3.6,4.45,n=15)
    s.box(-14.2,U0,-5.5,1.5,3.1,3.35,mat='roof')  # west carport
    for v in (-5.1,1.1): s.column(-13.9,v,0,3.1,0.16)
    s.band(U0,U1,V0,V1,6.45,6.8,mat='trim',off=0.1)
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.55,5.95,6.5,'disc')
    # intersecting pedimented gable: triangular pediment + cross-gable roof into hip
    _ped(s,-3.6,3.6,V0,V0-0.4,6.8,8.35,mat='wall')
    s.roof_gable(-3.6,3.6,V0,3.5,6.8,8.35,axis='v',over=0.25)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m two-story, hip total 9.0m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
