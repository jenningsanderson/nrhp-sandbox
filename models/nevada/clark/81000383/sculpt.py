#!/usr/bin/env python3
"""Tule Springs Ranch (9200 Tule Springs Rd., Las Vegas).
Evidence: Tule Springs Ranch (1940s Goumond guest/working ranch). NPS Text + Photos 1-3 viewed: buildings characteristically concrete masonry block with wood-framed gable roofs, painted adobe-like texture, vertical masonry courses over windows, tin-roofed faceted cupolas with louvered openings, wood gable insets, outlooker beams; guest house photo shows long block, deep porch on round columns, low gable roof. Complex has many buildings; modelled ONLY the matched footprint building (27x11 m long ranch block), other ranch buildings not modelled.
MATCH: ACCEPT top: score 64.2, 5.8 m, polygon-overlap 1.00, 270.5 m2, margin 34.2 over next. Complex flag: identity of this specific ranch building within complex unverified beyond footprint/point convergence.
Frame u at 1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000383"; NAME='Tule Springs Ranch'; GERS="9a77cc8e-bc60-44f2-9c66-0f4b12412c8f"
ANG=1; EAVE=3.4; TOTAL=6.0
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.32, 0.27, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-115.2678381, 36.3205515)
FOOTPRINTS=[
 {'gersId': '9a77cc8e-bc60-44f2-9c66-0f4b12412c8f', 'version': 4, 'outline': [[-115.2679866, 36.320504], [-115.2676877, 36.3205082], [-115.2676896, 36.320599], [-115.2679885, 36.3205948], [-115.2679866, 36.320504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000ab144b126d15cc05c1e6b4606294240a74297cb21d15cc0c78ca66906294240ad5e8fd321d15cc0ae1056630929424010cd3cb926d15cc043a21a40092942400ab144b126d15cc05c1e6b4606294240",-115.2678381,36.3205515)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-13.5,13.5,-5.1,5.1,0,0.4,mat='trim')
    s.walls(-13.2,13.2,-3.4,4.8,0.4,3.4)
    s.roof_gable(-13.2,13.2,-3.4,4.8,3.4,5.0,axis='u',over=0.55)
    s.walls(-13.2,13.2,-5.0,-3.4,0.4,2.85,sides='EW')  # deep front porch, open front
    s.roof_shed_v(-13.2,13.2,-5.0,-3.4,2.85,3.35,over=0.3)
    W((-13.2,-3.4),(13.2,-3.4),[0.1,0.24,0.38,0.62,0.76,0.9],1.15,1.05,2.75)
    W((-13.2,-3.4),(13.2,-3.4),[0.5],1.2,0.4,2.7,'door')
    W((-13.2,4.8),(13.2,4.8),[0.14,0.32,0.5,0.68,0.86],1.15,1.05,2.75)
    W((13.2,-3.4),(13.2,4.8),[0.5],1.1,1.05,2.75)
    W((-13.2,4.8),(-13.2,-3.4),[0.5],1.1,1.05,2.75)
    for u in (-12.4,-8.3,-4.1,0.0,4.1,8.3,12.4): s.column(u,-4.85,0.4,2.85,0.14)
    s.cyl(0,0.7,0.85,4.8,5.45,seg=8); s.cone(0,0.7,1.08,5.45,6.0,seg=8)  # faceted cupola
    s.brackets(((-13.4,-3.6),(13.4,-3.6)),3.35,n=14)  # outlooker beams
    s.chimney(9.5,0.7,4.4,5.7,0.8)

    # Stage-5 fix: open deep porch on round columns, louvered faceted cupola,
    # outlooker beams, masonry courses. Complex-partial: only this matched
    # ranch building is modelled; its identity in the complex is unverified.
    for u in (-12.4,-8.3,-4.1,0.0,4.1,8.3,12.4):
        s.column(u,-4.85,0.4,2.85,0.19)
    s.box(-13.3,13.3,-5.08,-4.62,2.58,2.88,mat='trim')  # porch beam
    for (u,v) in [(0,-0.22),(0,1.62),(-0.92,0.7),(0.92,0.7)]:
        s.box(u-0.3,u+0.3,v-0.08,v+0.08,4.95,5.32,mat='accent')  # cupola louvers
    for u in (-12.0,-8.0,-4.0,0.0,4.0,8.0,12.0):
        s.box(u-0.09,u+0.09,-4.15,-3.3,3.18,3.4,mat='accent')  # outlooker beams
        s.box(u-0.09,u+0.09,4.05,4.9,3.18,3.4,mat='accent')
    s.band(-13.2,13.2,-3.4,4.8,2.82,2.98,mat='trim',off=0.06)  # masonry course over windows
    s.band(-13.2,13.2,-3.4,4.8,0.95,1.08,mat='accent',off=0.05)
    for u in (-13.32,13.32):
        s.box(u-0.09,u+0.09,-0.9,2.3,3.55,4.55,mat='accent')  # wood gable inset
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m, gable ridge 5.0 m, cupola 6.0 m (stage-5, raised louvered cupola); Overture height 3.81 m consistent with eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
