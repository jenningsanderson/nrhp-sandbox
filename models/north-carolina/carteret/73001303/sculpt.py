#!/usr/bin/env python3
"""Henry, Jacob, House (73001303), 229 Front St., Beaufort.
Evidence: ca.1794 Federal frame house, two stories + finished attic, high ballast-stone foundation, beaded weatherboards, wooden-shake gable roof continuous in five planes extending over two-story shed-roof front (southwest) porch, Doric columns first level / Tuscan above with turned balusters, undercut modillion cornice; four bays wide x four deep (originally two deep + rear shed, later enclosed + one-story rear shed); exterior end chimney stuccoed brick NW, later interior end chimney SE; front fenestration altered, second-level porch door; attic dormers (later account). NPS PDFs not digitized; NARA nomination PDF Section 7 read.
MATCH: score 29.1 (<34), nearest 10.9 m, area 712.5 m2 irregular ML polygon — far larger than a 4x4-bay house, evidently merged with adjacent Front St buildings (Maritime Museum block); Front Street Grill (870 m2, 43 m, south side) and 570/327 m2 rectangles rejected by side/size. No single-house footprint exists in candidates; house modelled at documented 4x4-bay scale centred on footprint anchor, identity/footprint held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 152.2deg, W=13.0m D=12.0m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="73001303"; NAME='Henry, Jacob, House'; GERS="827230e2-3725-4bd1-bee4-64d9e2ab1b4d"
ANG=152.2; EAVE=6.6; TOTAL=9.8; W=13.0; D=12.0
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.55, 0.5, 0.45, 1]; TEXTURE="wood"
ANCHOR=(-76.66726637,34.71815275)
FOOTPRINTS=[
 {'gersId': '827230e2-3725-4bd1-bee4-64d9e2ab1b4d', 'version': 4, 'outline': [[-76.667149, 34.718148], [-76.667316, 34.718221], [-76.667298, 34.718249], [-76.667419, 34.718302], [-76.667531, 34.718129], [-76.667163, 34.717968], [-76.667088, 34.718085], [-76.667167, 34.71812], [-76.667149, 34.718148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c823b891b22a53c00ad80e46ec5b41403e062b4eb52a53c074266daaee5b4140ebabab02b52a53c03eb14e95ef5b4140a86e2efeb62a53c06153e751f15b41403c84f1d3b82a53c093a7aca6eb5b41407b8670ccb22a53c08ac91b60e65b414076e3dd91b12a53c0c45f9335ea5b41401c7e37ddb22a53c0404d2d5beb5b4140c823b891b22a53c00ad80e46ec5b4140",-76.66726637,34.71815275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing at documented 4x4-bay scale (u NW-SE ridge axis, front SW at +v); footprint polygon is merged, see README
    s.walls(-6.5,6.5,-6,6,0.9,6.6); s.roof_gable(-6.5,6.5,-6,6,6.6,9.8,axis='u',over=0.45)
    s.walls(-5.5,5.5,-8.6,-6,0.9,3.4); s.roof_shed_v(-5.5,5.5,-8.6,-6,3.4,4.1,over=0.25)  # rear shed
    # Stage 2: openings
    F=((-6.5,6),(6.5,6)); Bk=((6.5,-6),(-6.5,-6)); Lf=((-6.5,-6),(-6.5,6)); Rt=((6.5,6),(6.5,-6))
    for t in (0.14,0.38,0.62,0.86):
        s.win(F,t,1.05,1.5,3.9); s.win(Bk,t,1.05,1.5,3.9); s.win(Bk,t,1.05,4.5,6.3)
    for t in (0.14,0.38,0.86): s.win(F,t,1.05,4.5,6.3)
    s.win(F,0.62,1.15,4.0,6.3,'door'); s.win(F,0.38,1.25,0.95,3.6,'door')
    for seg in (Lf,Rt):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,0.95,1.5,3.9); s.win(seg,t,0.95,4.5,6.3)
    # Stage 3: refinement — two-tier front porch, continuous shed roof plane
    s.box(-6.5,6.5,6,8.7,3.85,4.08,mat='trim'); s.roof_shed_v(-6.5,6.5,6,8.9,7.15,6.35,over=0.2)
    s.box(-6.5,6.5,6,8.7,0.65,0.92,mat='trim')
    for u in (-6.1,-3.7,-1.25,1.25,3.7,6.1):
        s.column(u,8.45,0.92,3.85,0.16,mat='trim'); s.column(u,8.45,4.08,6.5,0.14,mat='trim')
    s.rail(((-6.5,8.6),(6.5,8.6)),0.92,1.8,n=19); s.rail(((-6.5,8.6),(6.5,8.6)),4.08,4.95,n=19)
    for u in (-3.6,0,3.6): s.dormer(u,3.4,'N',7.35,w=1.1,h=1.25,depth=1.4)
    s.chimney(-7.0,0,0.9,10.4,1.15,mat='accent'); s.chimney(6.0,0,6.6,10.2,0.95,mat='accent')
    s.band(-6.5,6.5,-6,6,0,0.95,mat='accent',off=0.1)  # ballast-stone foundation
    s.steps(F,0.38,w=2.2,top=0.85,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m inferred from documented storey count and form; Overture height 5.4403181076049805 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
