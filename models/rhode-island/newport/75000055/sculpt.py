#!/usr/bin/env python3
"""Malbone, Francis, House (75000055), Newport, Newport County, RI.
Evidence: c.1758 Francis Malbone house, one of Newport's largest pre-Revolutionary houses, Thames Street front (west); nearly square plan beneath hipped roof with low monitor (Rhode Island feature); sandstone foundation, timber frame within brick exterior, creamy yellow painted brick; five bays front/rear (west/east), four bays sides; three belt-courses (below first windows/sills, above them, second-storey sills), second belt stopped at doorway; main doorway pediment on half-round fluted Ionic columns; eaves cornice wooden mouldings on modillions; windows simply recessed (former console cornices gone).
Match: Chosen top candidate score 37.3 at 2.7 m, area 616 m2: merged Thames Street row footprint (38 m long). Documented nearly-square house inset modelled at west/Thames end only (14x14 m); eastern merged mass excluded, footprint_problem too-big. Next candidates are also merged rows, none is the square house alone.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, math, sys
from pathlib import Path
REF="75000055"; NAME='Malbone, Francis, House'; GERS="56977885-b84f-4d07-90e5-6068f363edaa"
ANG=-4; EAVE=7.6; TOTAL=10.8
WALL=[0.9, 0.82, 0.58]; ROOF=[0.34, 0.35, 0.38]; ACCENT=[0.18, 0.22, 0.28]; TRIM=[0.96, 0.93, 0.86]; TEXTURE="brick"
ANCHOR=(-71.31424035, 41.48291445)
FOOTPRINTS=[
 {'gersId': '56977885-b84f-4d07-90e5-6068f363edaa', 'version': 3, 'outline': [[-71.3140175, 41.4830008], [-71.3144782, 41.4829742], [-71.3144632, 41.4828281], [-71.3140025, 41.4828547], [-71.3140175, 41.4830008]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000ca37dbdc18d451c08ef85ff8d2bd444084132c6920d451c0e8e73c19d2bd4440eaf2412a20d451c07f8ba94fcdbd44402f17f19d18d451c0259ccc2ecebd4440ca37dbdc18d451c08ef85ff8d2bd4440",-71.31424035,41.48291445)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.0])
def build():
    s=UVSculptor(PTS,T,_th)
    # documented nearly-square house inset at Thames (west) end of merged footprint
    s.walls(-19,-5,-7,7,0,7.6)
    s.roof_hip(-19,-5,-7,7,7.6,10.0,4.6)
    s.walls(-15.5,-8.5,-2.6,2.6,9.55,10.45,mat="wall")   # low monitor
    s.roof_hip(-15.5,-8.5,-2.6,2.6,10.45,11.15,1.8)
    # SECTION2 openings/features: 5 bays west/east, 4 bays sides
    for v in (-5.6,-2.8,2.8,5.6):
        s.win(((-19,7),(-19,-7)),(7-v)/14,1.05,1.25,3.9)
        s.win(((-19,7),(-19,-7)),(7-v)/14,1.05,4.7,7.0)
        s.win(((-5,-7),(-5,7)),(v+7)/14,1.05,1.25,3.9)
        s.win(((-5,-7),(-5,7)),(v+7)/14,1.05,4.7,7.0)
    s.win(((-19,7),(-19,-7)),0.5,1.05,4.7,7.0)
    s.win(((-19,7),(-19,-7)),0.5,1.6,0.35,3.6,"door")
    for u in (-16.8,-13.9,-10.1,-7.2):
        s.win(((-19,7),(-5,7)),(u+19)/14,1.05,1.25,3.9); s.win(((-19,7),(-5,7)),(u+19)/14,1.05,4.7,7.0)
        s.win(((-5,-7),(-19,-7)),(-5-u)/14,1.05,1.25,3.9); s.win(((-5,-7),(-19,-7)),(-5-u)/14,1.05,4.7,7.0)
    for v in (-1.4,0,1.4):
        s.win(((-15.5,2.6),(-15.5,-2.6)),(2.6-v)/5.2,0.8,9.75,10.3)
        s.win(((-8.5,-2.6),(-8.5,2.6)),(v+2.6)/5.2,0.8,9.75,10.3)
    # pedimented doorway on Ionic half-columns
    s.box(-20.1,-18.9,-1.25,1.25,3.75,4.0,mat="trim")
    s.pyramid(-19.5,0,0.65,1.35,4.0,4.75,mat="trim")
    s.column(-19.75,-1.0,0.35,3.75,r=0.15); s.column(-19.75,1.0,0.35,3.75,r=0.15)
    s.steps(((-19,7),(-19,-7)),0.5,w=2.4,top=0.4,n=3)
    s.chimney(-12,-4.5,9.0,11.2,w=0.85,mat="accent"); s.chimney(-12,4.5,9.0,11.2,w=0.85,mat="accent")
    # SECTION3 materials/refinement: three belt-courses, modillion cornice, sandstone base
    for h0,h1 in ((1.05,1.28),(4.05,4.3),(4.5,4.72)):
        s.band(-19,-5,-7,7,h0,h1,mat="trim",off=0.09)
    s.band(-19,-5,-7,7,7.3,7.65,mat="trim",off=0.17)
    s.band(-19,-5,-7,7,0,0.75,mat="trim",off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6 m / monitor top 10.8 m from documented two storeys plus hipped roof and low monitor; Overture height 7.2 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
