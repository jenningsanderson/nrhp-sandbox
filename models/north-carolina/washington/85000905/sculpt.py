#!/usr/bin/env python3
"""Perry-Spruill House (85000905), 326 Washington St., Plymouth.
Evidence: NPS PDFs not digitized. Substitute: NRHP summary + Plymouth walking
tour -- 1882-84, 1.5-story three-bay Carpenter Gothic frame cottage, high
hipped roof with intersecting cross gables, inverted fleur-de-lys sawnwork
(not modelled literally), full-width front porch, pointed Gothic windows,
weatherboard. Colour/chimneys inferred.
MATCH: point-in-footprint, score 90.0, dist 0.0 m, area 266.4 m2, margin 69.2;
footprint hexagon includes porch/rear, model inscribed. Frame u at 122.5 deg,
front at +v (west toward Washington St, inferred)."""
import sys
from pathlib import Path
REF="85000905"; NAME="Perry-Spruill House"; GERS="fcb75f0c-2b33-4994-bbe3-8a07fbbce635"
ANG=122.5; EAVE=4.3; TOTAL=8.6; W=13.2; D=11.0
WALL=[0.90,0.87,0.78,1]; ROOF=[0.30,0.31,0.34,1]; ACCENT=[0.25,0.30,0.28,1]; TEXTURE="wood"
ANCHOR=(-76.7487275,35.8640575)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-76.748834, 35.86395], [-76.748674, 35.864007], [-76.748708, 35.864071], [-76.748615, 35.864104], [-76.74864, 35.864151], [-76.748894, 35.864062], [-76.748834, 35.86395]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000810871e5ec2f53c08ab0e1e995ee414064575a46ea2f53c0ee4108c897ee41403a90f5d4ea2f53c00536e7e099ee4140e292e34ee92f53c0e02bbaf59aee41408e1ebfb7e92f53c021e7fd7f9cee4140ec8a19e1ed2f53c0b1db679599ee4140810871e5ec2f53c08ab0e1e995ee4140",*ANCHOR)
T,_th=uv_transform(ANG); W2,D2=W/2,D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.45)
    # intersecting front cross gables (peaked, lancet windows below)
    for cu in (-3.6,3.6):
        s.roof_gable(cu-2.1,cu+2.1,-1.5,D2+0.25,EAVE+0.9,TOTAL-0.5,axis='v',over=0.2)
def openings(s):
    for t in (0.2,0.8): s.win(F,t,1.05,1.0,3.45,'gothic')
    s.win(F,0.5,1.45,0.25,3.25,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,3.3,'gothic')
    for t in (0.3,0.7): s.win(Bk,t,1.0,1.0,3.3,'gothic')
    for t in (0.227,0.773): s.win(F,t,0.8,5.15,7.15,'gothic')  # cross-gable lancets
def refine(s):
    s.box(-W2-0.15,W2+0.15,D2,D2+2.1,0.3,0.5,mat='trim')       # full-width porch
    s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.25,3.95,3.35,over=0.12)
    for u in (-6.2,-3.1,0,3.1,6.2): s.column(u,D2+1.85,0.5,3.45,0.10)
    s.rail(((-W2,D2+1.95),(-1.1,D2+1.95)),0.5,1.3,n=9)
    s.rail(((1.1,D2+1.95),(W2,D2+1.95)),0.5,1.3,n=9)
    s.band(-W2,W2,-D2,D2,4.0,4.3,mat='trim',off=0.08)
    s.chimney(0,-2.2,6.4,9.1,0.7,mat='accent')
    s.steps(((-W2,D2+2.1),(W2,D2+2.1)),0.5,w=2.0,top=0.5,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.3m/total 8.6m inferred 1.5-story high hip; Overture height 5.42m between eave and ridge.",
 photo_credit="NPS PDFs not digitized; web NRHP summary")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
