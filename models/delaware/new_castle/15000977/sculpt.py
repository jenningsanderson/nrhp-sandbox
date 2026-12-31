#!/usr/bin/env python3
"""Grantham-Edwards-McComb House (217 Park Ave., New Castle).
Evidence: NPS Text Sec.7 + exterior photos pp.35-38 viewed (embedded; Photos PDF placeholder). 'two-and-a-half story, Federal Style brick dwelling ... entire exterior covered with white stucco'; 'main block five bays', 'ell eight bays on both longitudinal sides', 'side gable roof of main block flanked by single interior chimney on both ends', 'four pedimented gabled dormers line the roof of the ell' (SW), six-over-six sash with shutters, SE facade central pedimented door, grey asphalt shingles.
MATCH: Top candidate chosen: exact Overture name, score 53.3, dist 11.7 m, area 200.6 m2. L footprint = Period I main block u2.5..10/v-4.6..6.4 + long ell u-17.5..2.5/v0.5..6.4, matching Sec.7 plan.
Frame u at -30.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000977"; NAME="Grantham-Edwards-McComb House"; GERS="23b0e7fb-f51e-4fed-8ca9-3826ae820c36"
ANG=-30.2; EAVE=6.0; TOTAL=8.6
WALL=[0.92, 0.91, 0.87, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.11, 0.11, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-75.61434517142857, 39.64825201428572)
FOOTPRINTS=[
 {'gersId': '23b0e7fb-f51e-4fed-8ca9-3826ae820c36', 'version': 1, 'outline': [[-75.6142717, 39.6481709], [-75.6142068, 39.6482562], [-75.6144841, 39.6483812], [-75.6145187, 39.6483357], [-75.6143165, 39.6482445], [-75.6143467, 39.6482047], [-75.6142717, 39.6481709]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ef963f3a50e752c004dc9843f7d24340c6be092a4fe752c0f136250ffad243405e5a1eb553e752c0aeabb827fed24340f3d13d4654e752c0252a0aaafcd243402a3927f650e752c0eba7ffacf9d24340f439d27451e752c087ce215ff8d24340ef963f3a50e752c004dc9843f7d24340",-75.61434517142857,39.64825201428572)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def massing(s):
    s.walls(2.5,10.0,-4.6,6.4,0,6.0); s.roof_gable(2.5,10.0,-4.6,6.4,6.0,8.6,axis="v",over=0.35)
    s.walls(-17.5,2.5,0.5,6.4,0,5.8); s.roof_gable(-17.5,2.5,0.5,6.4,5.8,8.0,axis="u",over=0.35)
def openings(s):
    for v in (-3.5,-1.3,3.1,5.3): winE(s,10.0,-4.6,6.4,v,1.05,1.0,2.8); winE(s,10.0,-4.6,6.4,v,1.05,3.7,5.4)
    winE(s,10.0,-4.6,6.4,0.9,1.2,0.15,2.9,"door"); winE(s,10.0,-4.6,6.4,0.9,1.05,3.7,5.4)
    for i in range(8):
        u=-15.6+i*2.35
        if i not in (1,6): winS(s,0.5,-17.5,2.5,u,1.0,1.0,2.8)
        winS(s,0.5,-17.5,2.5,u,1.0,3.6,5.3)
        winN(s,6.4,-17.5,2.5,u,1.0,1.0,2.8); winN(s,6.4,-17.5,2.5,u,1.0,3.6,5.3)
    winS(s,0.5,-17.5,2.5,-13.25,1.1,0.15,2.8,"door"); winS(s,0.5,-17.5,2.5,-1.5,1.1,0.15,2.8,"door")
    for u in (4.5,8.0): winN(s,6.4,2.5,10.0,u,1.0,1.1,2.8); winS(s,-4.6,2.5,10.0,u,1.0,3.7,5.4)
    winW(s,-17.5,0.5,6.4,2.2,1.0,1.1,2.8); winW(s,-17.5,0.5,6.4,4.6,0.7,6.2,7.2)
def refine(s):
    for u in (-14.2,-9.6,-5.0,-0.4): s.dormer(u,0.75,"S",5.55,w=1.15,h=1.35,depth=1.25)
    for u in (-11.9,-2.7): s.dormer(u,6.15,"N",5.55,w=1.15,h=1.35,depth=1.25)
    s.chimney(6.25,-4.15,6.0,9.3,w=0.95); s.chimney(6.25,5.95,6.0,9.3,w=0.95); s.chimney(-7.5,3.45,5.8,8.7,w=0.9)
    for v in (-3.5,-1.3,0.9,3.1,5.3):
        s.box(10.0,10.13,v-1.0,v-0.6,3.7,5.4,mat='accent'); s.box(10.0,10.13,v+0.6,v+1.0,3.7,5.4,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.0/ridge 8.6 m, ell eave 5.8/ridge 8.0 m from photos (2.5 stories, shallow gables); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
