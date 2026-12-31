#!/usr/bin/env python3
"""Luce Farm (100007219), Stockbridge, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: Wikipedia/Edible Vermont 2026-12-30.
Evidence: Farmhouse main block c.1839 (1820s in one source), oldest ell c.1790; white clapboard farmhouse with cluster of barns (corn crib, horse/dairy/hops barns red).
Evidence: Farmstead south side Music Mountain Road atop low rise; outbuildings separate, not modelled.
Match: weak polygon-assumptive: 20f37187 (134m2, 15.2x8.8m rect) southernmost farmhouse-sized footprint; larger northern candidates are barns, rejected. Chosen 20f37187-5690-4431-817f-7e548769c1b3 score 30.0 dist 315.0m.
Footprint problem: assumptive within farm polygon, substitute sources; ell not separable in footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 62.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100007219"; NAME='Luce Farm'; GERS="20f37187-5690-4431-817f-7e548769c1b3"
ANG=62.5; EAVE=4.8; TOTAL=7.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.73050094999999, 43.804633175)
FOOTPRINTS=[
 {'gersId': '20f37187-5690-4431-817f-7e548769c1b3', 'version': 4, 'outline': [[-72.7304085, 43.8046761], [-72.7305058, 43.8047124], [-72.7305934, 43.8045903], [-72.7304961, 43.8045539], [-72.7304085, 43.8046761]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001b0e4b03bf2e52c0b9af5ea0ffe645407422669bc02e52c0c457e0d000e745401aebd10ac22e52c0e496a0d0fce64540c1d6b672c02e52c0442f489ffbe645401b0e4b03bf2e52c0b9af5ea0ffe64540",-72.73050094999999,43.804633175)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.6,7.6,-4.4,4.4,0,4.8)
    s.roof_gable(-7.6,7.6,-4.4,4.4,4.8,7.6,axis='u')
    # stage-2 identity/openings
    W(((-7.6,-4.4),(7.6,-4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((7.6,4.4),(-7.6,4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-7.6,4.4),(-7.6,-4.4)),[0.25, 0.75],1.05,1.0,2.9)
    W(((7.6,-4.4),(7.6,4.4)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-7.6,-4.4),(7.6,-4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,3.35,4.6)
    W(((7.6,4.4),(-7.6,4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],0.95,3.35,4.6)
    W(((-7.6,4.4),(-7.6,-4.4)),[0.25, 0.75],1.05,3.6,4.6)
    W(((7.6,-4.4),(7.6,4.4)),[0.25, 0.75],1.05,3.6,4.6)
    s.win(((-7.6,-4.4),(7.6,-4.4)),0.5,1.25,0.25,2.85,'door')
    s.box(-1.8,1.8,-5.6,-4.4,2.9,3.15,mat='roof')
    for u in (-1.6,1.6): s.column(u,-5.4,0,2.9,r=0.1)
    s.chimney(-4,0,7.0,8.6,w=0.7,mat='roof')
    # stage-3 materials/refinement
    s.band(-7.6,7.6,-4.4,4.4,4.4,4.8,mat='trim',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: c.1790 ell, proper porch, entrance surround
    s.walls(-13.6,-7.6,-3.2,3.2,0,3.4)
    s.roof_gable(-13.6,-7.6,-3.2,3.2,3.4,5.7,axis='u')
    W(((-13.6,-3.2),(-7.6,-3.2)),[0.25,0.75],1.0,0.9,2.7)
    W(((-7.6,3.2),(-13.6,3.2)),[0.25,0.75],1.0,0.9,2.7)
    W(((-13.6,3.2),(-13.6,-3.2)),[0.5],1.0,0.9,2.7)
    s.band(-13.6,-7.6,-3.2,3.2,3.1,3.4,mat='trim',off=0.07)
    s.box(-2.1,2.1,-5.75,-4.4,0,0.2,mat='trim')  # porch deck
    for u in (-1.6,1.6):
        s.column(u,-5.4,0.2,2.9,r=0.16)
        s.box(u-0.23,u+0.23,-5.63,-5.17,2.55,2.9,mat='trim')
    s.rail(((-1.6,-5.4),(-1.6,-4.5)),0.2,1.0,n=4); s.rail(((1.6,-5.4),(1.6,-4.5)),0.2,1.0,n=4)
    for u in (-0.92,0.92): s.box(u-0.15,u+0.15,-4.66,-4.4,0,3.1,mat='trim')
    s.box(-1.25,1.25,-4.7,-4.4,3.1,3.32,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/ridge 7.6m inferred 1.5-2 story farmhouse; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
