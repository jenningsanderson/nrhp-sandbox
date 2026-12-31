#!/usr/bin/env python3
"""Mitchell-Biden House (228 North Star Road, Newark).
Evidence: NPS Text/Photos PDFs not digitized (placeholder PNGs returned 2026-12-30). Delaware Division of Historical and Cultural Affairs (2025-08-18): 'The Mitchell Family built the first block of the dwelling circa 1823-1827 ... adding several stone additions' and 'stone house in Mill Creek Hundred'; listed 2025-07-28. Its front/aerial photos viewed: two-story five-bay pale stuccoed-stone front, black shutters, central door with brick steps, side-gable grey shingle roof, gable-end chimney, lower rear stone wing/sunroom additions.
MATCH: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 229.2 m2. L footprint = main block (u-1.6..8.5, v-10..9.3) + rear west wing on south half (u-4.6..-1.6, v-10..0.5), consistent with aerial photo.
Frame u at 2.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012038"; NAME="Mitchell-Biden House"; GERS="0a8cdd69-ca25-4476-a9aa-886cb0ee192b"
ANG=2.2; EAVE=6.0; TOTAL=10.0
WALL=[0.88, 0.87, 0.82, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.1, 0.1, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-75.72294072857143, 39.758980457142854)
FOOTPRINTS=[
 {'gersId': '0a8cdd69-ca25-4476-a9aa-886cb0ee192b', 'version': 4, 'outline': [[-75.7229945, 39.758983], [-75.7229897, 39.7588883], [-75.7228371, 39.7588928], [-75.7228459, 39.7590678], [-75.7229637, 39.7590643], [-75.7229597, 39.758984], [-75.7229945, 39.758983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000062cb98a45ee52c0289cdd5a26e143401236977645ee52c095e8764023e1434079358af642ee52c0be95366623e143400d23731b43ee52c02c39382229e143407dec890945ee52c0d307dc0429e14340ddf4c2f844ee52c0f817416326e14340062cb98a45ee52c0289cdd5a26e14340",-75.72294072857143,39.758980457142854)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def massing(s):
    s.walls(-1.6,8.5,-10.0,9.3,0,6.0); s.roof_gable(-1.6,8.5,-10.0,9.3,6.0,9.2,axis="v",over=0.35)
    s.walls(-4.6,-1.6,-10.0,0.5,0,4.8); s.roof_gable(-4.6,-1.6,-10.0,0.5,4.8,6.8,axis="v",over=0.3)
def openings(s):
    for v in (-7.7,-3.85,3.85,7.7): winE(s,8.5,-10,9.3,v,1.1,1.0,2.9); winE(s,8.5,-10,9.3,v,1.1,3.7,5.5)
    winE(s,8.5,-10,9.3,0,1.1,3.7,5.5); winE(s,8.5,-10,9.3,0,1.2,0.45,2.9,"door")
    for u in (1.5,5.5):
        winN(s,9.3,-1.6,8.5,u,1.0,1.1,2.8); winN(s,9.3,-1.6,8.5,u,1.0,3.7,5.4)
        winS(s,-10.0,-1.6,8.5,u,1.0,1.1,2.8); winS(s,-10.0,-1.6,8.5,u,1.0,3.7,5.4)
    winN(s,9.3,-1.6,8.5,3.45,0.7,6.8,8.0)
    for v in (2.5,6.0): winW(s,-1.6,0.5,9.3,v,1.0,1.2,2.8); winW(s,-1.6,0.5,9.3,v,1.0,3.7,5.4)
    for v in (-7.5,-4.0): winW(s,-4.6,-10,0.5,v,0.9,1.2,2.7)
def refine(s):
    for v in (-7.7,-3.85,0,3.85,7.7):
        for h0,h1 in ((1.0,2.9),(3.7,5.5)):
            if v==0 and h0<2: continue
            s.box(8.5,8.64,v-1.05,v-0.62,h0,h1,mat='accent'); s.box(8.5,8.64,v+0.62,v+1.05,h0,h1,mat='accent')
    s.box(8.5,9.7,-1.3,1.3,0,0.45,mat='accent')  # brick entry steps/platform (photo)
    s.chimney(3.45,8.9,6.0,10.0,w=1.0); s.chimney(3.45,-9.6,6.0,9.8,w=0.9); s.chimney(-3.1,-8.5,4.8,7.6,w=0.8)
    s.band(-1.6,8.5,-10.0,9.3,5.75,6.0,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0/ridge 9.2 m, chimney 10.0 m from front-photo proportions (two full stories); Overture height 4.57 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
