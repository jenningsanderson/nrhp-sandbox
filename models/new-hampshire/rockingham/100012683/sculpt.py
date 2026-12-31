#!/usr/bin/env python3
"""Boardman, Langley, House (100012683), 152 Middle Street, Portsmouth, NH.
Evidence: Not-digitized at NPS (2026 listing); Mapillary search Commonwealth360 + web Buildings of New England/NH Preservation: c.1804-06 high-style Federal, 3-story 5x3-bay rectangular, hipped roof, 4 tall brick chimneys, flushboard facade, double paneled door fanlight+sidelights under elliptical flat-roof porch denticulated cornice columns scrolled capitals, Palladian window above entrance in elliptical surround, Ionic portico.
MATCH: Confident: 82a9a249 score105.9 point-in-footprint area241 name 'Langley Boardman House', floors3, roof hipped in Overture; margin clear.
Identity: confident. Frame u at -30deg from east, explicit dimensions rooted in Overture footprint 82a9a249-b075-49fb-8979-2ec1d3d728b6 v3 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100012683"; NAME="Boardman, Langley, House"; GERS="82a9a249-b075-49fb-8979-2ec1d3d728b6"
ANG=-30; EAVE=10.4; TOTAL=13.2
WALL=[0.93, 0.9, 0.82, 1]; ROOF=[0.47, 0.53, 0.6, 1]; ACCENT=[0.45, 0.25, 0.18, 1]; TEXTURE="flushboard"
ANCHOR=(-70.761293672,43.073885189)
FOOTPRINTS=[{'gersId': '82a9a249-b075-49fb-8979-2ec1d3d728b6', 'version': 3, 'outline': [[-70.761279, 43.0738437], [-70.7612074, 43.0738131], [-70.7611618, 43.0738702], [-70.7611162, 43.0739273], [-70.7612533, 43.0739857], [-70.761263, 43.0739736], [-70.7612718, 43.0739787], [-70.7612837, 43.0739786], [-70.7612926, 43.0739728], [-70.7613804, 43.0738704], [-70.7613843, 43.0738596], [-70.7613819, 43.0738485], [-70.7613737, 43.073839], [-70.761361, 43.0738327], [-70.7613441, 43.0738307], [-70.7613278, 43.0738344], [-70.7613154, 43.0738429], [-70.7612887, 43.0738315], [-70.761279, 43.0738437]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000006c088ecbb8b051c00042dab573894540491e3e9fb7b051c0194229b572894540ba7dfbdfb6b051c012932694748945402cddb820b6b051c00be423737689454037dec25fb8b051c093ef085d78894540e9297288b8b051c03a6288f7778945407e175badb8b051c0e08c502278894540969e44dfb8b051c04bcd792178894540f5eb9804b9b051c09365d2f0778945402f74db74bab051c03b12d49574894540060c3785bab051c0713f3b3b748945400c11267bbab051c0e82d1ede738945403562c158bab051c0ad156d8e73894540cadc7c23bab051c00cf09359738945402aa09adcb9b051c06cf8cc487389454048a23c98b9b051c0efa8d667738945403c3c3a64b9b051c05a4524af738945401e543df4b8b051c012f5824f738945406c088ecbb8b051c00042dab573894540",-70.761293672,43.073885189)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,8,-6,6,0,10.4)
    s.roof_hip(-8,8,-6,6,10.4,13.2,4.0,over=0.4)
    s.walls(8,12.5,-2,4,0,6.5)
    s.roof_hip(8,12.5,-2,4,6.5,8.4,1.8,over=0.3)
    s.cyl(0,-6.6,2.0,3.6,4.0,mat='trim',seg=16)
    # Openings/features
    F=((-8,-6),(8,-6))
    s.win(F,0.5,1.7,0.2,3.3,'door')
    for t in (0.1,0.3,0.7,0.9):
        for h0,h1 in ((1.1,3.4),(4.5,6.8),(7.9,9.9)): s.win(F,t,1.05,h0,h1)
    s.win(F,0.5,1.9,4.5,7.0,'arch')
    s.win(F,0.5,1.0,7.9,9.9)
    for seg in (((8,-6),(8,6)),((-8,6),(-8,-6)),((8,6),(-8,6))):
        for t in (0.22,0.5,0.78):
            for h0,h1 in ((1.1,3.4),(4.5,6.8),(7.9,9.9)): s.win(seg,t,1.0,h0,h1)
    # Materials/refinement
    s.band(-8,8,-6,6,9.95,10.4,mat='trim',off=0.12)
    for u in (-1.7,1.7): s.column(u,-7.6,0.3,3.6,0.14)
    s.column(0,-8.3,0.3,3.6,0.14)
    for u,v in ((-5,-3),(5,-3),(-5,3),(5,3)): s.chimney(u,v,11.2,14.2,w=0.95,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 13.2m from nomination/web form + photo proportion; Overture height 7.589707851409912 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
