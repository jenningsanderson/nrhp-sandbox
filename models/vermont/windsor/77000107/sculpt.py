#!/usr/bin/env python3
"""Stellafane Observatory (77000107), North Springfield, Windsor County, VT.
Evidence: Stellafane Pink Clubhouse: main section 1924 rectangular 20x24ft, one-story 11x13ft ell southwest 1926 (Section 7).
Evidence: Gable end exposed vertical ribs, wide bargeboards incised motto, flag mast through gable peak with ox-yoke symbol.
Evidence: 1930-31 observatory: one-story 8x10ft wood section + circular reinforced concrete telescope structure, vertical flush boards, wood shingle gable. Photos viewed.
Match: confident-ish (named Pink Clubhouse, 11.7m, polygon, score 73.2). Chosen 1a8dc86d-7fb9-4f03-8f02-c452b823edf0 score 73.2 dist 11.7m.
Footprint problem: footprint merges clubhouse+ell; observatory cylinder modelled at corner per description, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -3.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="77000107"; NAME='Stellafane Observatory'; GERS="1a8dc86d-7fb9-4f03-8f02-c452b823edf0"
ANG=-3.0; EAVE=3.4; TOTAL=7.1
WALL=[0.88, 0.62, 0.62]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.5190511, 43.278015833333335)
FOOTPRINTS=[
 {'gersId': '1a8dc86d-7fb9-4f03-8f02-c452b823edf0', 'version': 1, 'outline': [[-72.5189768, 43.2780515], [-72.5190565, 43.2780546], [-72.5190593, 43.278017], [-72.5191143, 43.2780191], [-72.5191172, 43.277979], [-72.5189825, 43.2779738], [-72.5189768, 43.2780515]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000007fd877ea362152c0478d093197a34540ae11c138382152c04dc00a4b97a34540d18b7f44382152c0b35da10f96a34540b3582f2b392152c0e9143f2196a34540a1325937392152c0c6fcdcd094a34540912c6002372152c08a123ea594a345407fd877ea362152c0478d093197a34540",-72.5190511,43.278015833333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-0.7,5.8,-4.3,4.3,0,3.4)
    s.roof_gable(-0.7,5.8,-4.3,4.3,3.4,7.1,axis='v')
    s.walls(-5.1,-0.7,-4.3,0.1,0,2.8)
    s.roof_gable(-5.1,-0.7,-4.3,0.1,2.8,4.4,axis='u')
    # stage-2 identity/openings
    W(((-0.7,-4.3),(5.8,-4.3)),[0.25, 0.75],1.05,1.0,2.8)
    W(((5.8,4.3),(-0.7,4.3)),[0.25, 0.75],1.05,1.0,2.8)
    W(((-0.7,4.3),(-0.7,-4.3)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((5.8,-4.3),(5.8,4.3)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-5.1,-4.3),(-0.7,-4.3)),[0.25, 0.75],1.05,1.0,2.5)
    W(((-0.7,0.1),(-5.1,0.1)),[0.25, 0.75],1.05,1.0,2.5)
    W(((-5.1,0.1),(-5.1,-4.3)),[0.5],1.05,1.0,2.5)
    W(((-0.7,-4.3),(-0.7,0.1)),[0.5],1.05,1.0,2.5)
    s.win(((-0.7,-4.3),(5.8,-4.3)),0.5,1.25,0.25,2.85,'door')
    s.box(-1.2,3.2,-5.3,-4.3,2.7,3.0,mat='roof')
    for u in (-1,1,3): s.column(u,-5.1,0,2.7,r=0.09)
    # stage-3 materials/refinement
    s.band(-0.7,5.8,-4.3,4.3,3.0,3.4,mat='trim',off=0.07)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: steep gable; separate circular observatory; mast/ox-yoke/bargeboard
    s.walls(5.8,8.6,-1.6,1.6,0,2.8)  # wood observatory section
    s.roof_gable(5.8,8.6,-1.6,1.6,2.8,4.3,axis='u')
    W(((5.8,-1.6),(8.6,-1.6)),[0.5],1.0,0.9,2.4)
    s.cyl(10.6,0,2.25,0,3.3,mat='trim',seg=18)  # circular concrete telescope structure
    s.cyl(10.6,0,2.4,3.3,3.7,mat='roof',seg=18)
    s.cone(10.6,0,2.4,3.7,5.6,mat='roof',seg=18)  # dome
    s.win(((8.35,-0.8),(8.35,0.8)),0.5,0.9,0.15,2.3,'door')
    s.cyl(2.55,0,0.06,6.4,11.2,mat='trim',seg=8)  # flag mast through gable peak
    s.box(1.75,3.35,-0.09,0.09,10.55,10.75,mat='trim')  # ox-yoke crossbar
    for u in (1.9,3.2): s.box(u-0.07,u+0.07,-0.07,0.07,9.95,10.6,mat='trim')
    s.box(-0.85,5.95,-4.52,-4.3,3.15,3.5,mat='trim')  # wide bargeboard/motto band
    tri('trim',(-0.7,-4.45,3.5),(5.8,-4.45,3.5),(2.55,-4.45,7.05))
    s.rail(((-1.0,-5.1),(3.0,-5.1)),0,0.95,n=10)
    for u in (-1,1,3): s.column(u,-5.1,0,2.7,r=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 5.8m; Overture height 6.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
