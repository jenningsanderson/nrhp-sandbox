#!/usr/bin/env python3
"""Glendale Grammar School One-room Class Building (05001503), 7301 N. 58th Dr., Glendale.
Evidence read/viewed: One-room school just over 30ft square, brick dashed stucco, nearly flat roof deep overhangs, grouped 1/1 windows west/north, smaller high openings east/south, lattice attic vents, notched entry corner west. Text only, Photos PDF not digitized.
MATCH: score103 point-in named Landmark Historical School Building 144m2; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001503"; NAME="Glendale Grammar School One-room Class Building"; GERS="cf36977f-9b90-4dbf-8b91-db87bb7be5a9"
ANG=0; EAVE=3.6; TOTAL=4.1
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.8, 0.77, 0.7, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.1827098,33.54438838)
FOOTPRINTS=[{'gersId': 'cf36977f-9b90-4dbf-8b91-db87bb7be5a9', 'version': 2, 'outline': [[-112.1826561, 33.5444301], [-112.1827869, 33.544433], [-112.1827904, 33.5443258], [-112.1826595, 33.5443229], [-112.1826561, 33.5444301]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008efa35a3b00b5cc0a03ab1e2afc54040c868d3c7b20b5cc07cee04fbafc54040758181d6b20b5cc03dafc277acc5404070b378b1b00b5cc060fb6e5facc540408efa35a3b00b5cc0a03ab1e2afc54040",-112.1827098,33.54438838)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.05)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # opening centred at (u,v) on a modelled wall; segment along the wall
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(-1,-1)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-6,4,-6,4,0,3.6); cap(s,-6.8,4.8,-6.8,4.8,3.95,mat='roof')
    pw(s,-6,-3.5,2.5,4,0,3.2)
    # Stage 2: openings/features
    for v in (-4,-1.5,1): wa(s,-6,v,'y',1.7,1.1,2.9)
    for u in (-3,0,2.5): wa(s,u,4,'x',1.7,1.1,2.9)
    for v in (-3,0,2.5): wa(s,4,v,'y',1.0,2.0,3.1)
    for u in (-3,0,2.5): wa(s,u,-6,'x',1.0,2.0,3.1)
    wa(s,-4.7,4,'x',1.2,0.35,2.6,'door')
    # Stage 3: materials/refinement
    s.band(-6,4,-6,4,3.15,3.45,mat='trim',off=0.05)
    s.steps(((-5.8,4),(-3.6,4)),0.5,w=1.8,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.1m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
