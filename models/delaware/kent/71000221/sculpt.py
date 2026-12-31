#!/usr/bin/env python3
"""Matthew Lowber House (E of Main St. (U.S. 113A), Magnolia). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Two-story-and-attic three-bay brick house, one room deep, c.1774 date in glazed headers on SE gable, Flemish bond now painted; two-story two-bay frame wing added at north gable end mid-19th c., doorway recut near new axis, box cornice extended with serpentine sawnwork bargeboard, ribbed tinned roof, segmental cellar arches, 9/9 and 6/9 sash, louvered upper shutters; moved intact 1980 to new site (Text Sec.7 + relocation addendum). Photos pp.1,3: weathered painted facade, 3 chimneys, small door hoods, attic gable windows. MATCH: Top candidate chosen by point-in-footprint score 90 dist 0, BUT footprint 292.2m2 / 26m stepped ML outline is far larger than photographed 5-bay house: modelled house sits in SW portion, east lobe left unfilled (merged footprint) apart from documented small rear lean-to at frame end; footprint flagged oversize/merged, anchor unverified. Frame u at 50 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="71000221"; NAME="Matthew Lowber House"; GERS="e9d1ab92-6a70-4fa4-841d-2e3c23c9bb4a"
ANG=50; EAVE=5.9; TOTAL=9.6
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.48008613, 39.072510199999996)
FOOTPRINTS=[
 {'gersId': 'e9d1ab92-6a70-4fa4-841d-2e3c23c9bb4a', 'version': 4, 'outline': [[-75.4799954, 39.072558], [-75.4801357, 39.0726505], [-75.4802217, 39.0725719], [-75.4801609, 39.0725318], [-75.4801695, 39.072524], [-75.4800759, 39.0724623], [-75.4800992, 39.0724411], [-75.480019, 39.0723883], [-75.4799449, 39.072456], [-75.4800391, 39.0725181], [-75.4799954, 39.072558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c04ea03eb8de52c016889e94498943401849168bbade52c0dfc4909c4c8943401715ccf3bbde52c0e68d38094a8943405994c8f4bade52c0c375d6b84889434059c2da18bbde52c06a1668774889434042864490b9de52c0b258d471468943407db5fef1b9de52c071b1fdbf458943405a9d9ca1b8de52c0788e1205448943407358d06ab7de52c01233fb3c4689434048d3eaf5b8de52c01defe94548894340c04ea03eb8de52c016889e9449894340",-75.48008613,39.072510199999996)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-6.4,0.6,-9,-1,0,5.9); s.walls(-6.4,0.6,-1,5,0,5.9,mat='trim')
    s.roof_gable(-6.4,0.6,-9,5,5.9,8.8,axis='v',over=0.35)
    s.walls(0.6,2.2,2.5,5,0,2.2,mat='trim'); s.roof_shed_u(0.6,2.2,2.5,5,2.85,2.2,over=0.15)  # small rear lean-to at frame (north) end only, photos; east footprint lobe otherwise unfilled
def openings(s):
    seg=((-6.4,-9),(-6.4,5))
    for t in (0.12,0.32,0.88): s.win(seg,t,0.9,1.1,2.9)
    for t in (0.12,0.32,0.5,0.68,0.88): s.win(seg,t,0.9,3.9,5.4)
    s.win(seg,0.5,1.1,0.25,2.8,'door'); s.win(seg,0.68,1.05,0.25,2.8,'door')  # second (frame-wing) door, photo p.1
    seg=((0.6,5),(0.6,-9))
    for t in (0.15,0.4,0.65,0.88): s.win(seg,t,0.85,1.1,2.9); s.win(seg,t,0.85,3.9,5.4)
    for v in (-9,5):
        seg=((-6.4,v),(0.6,v)); s.win(seg,0.5,0.85,1.2,2.9); s.win(seg,0.38,0.45,6.7,7.2); s.win(seg,0.62,0.45,6.7,7.2)  # small paired attic lights
    s.win(((2.2,2.5),(2.2,5)),0.5,0.85,0.9,2.0)  # lean-to rear window
def refine(s):
    s.band(-6.4,0.6,-9,5,5.55,5.9,off=0.12)  # box cornice / bargeboard line
    for v in (-8.4,-1.2,4.4): s.chimney(-2.9,v,6.5,9.6,w=0.8)
    s.roof_shed_u(-7.3,-6.3,-3.2,-0.8,3.15,2.75,over=0.12)  # door hood, Photo p.1
    s.roof_shed_u(-7.3,-6.3,-0.38,1.42,3.15,2.75,over=0.12)  # second door hood over frame-wing door (v=0.52)
    for v in (-7.32,-4.52,-2.0,0.52,3.32):  # louvered upper shutters, facade bays
        for dv in (-0.68,0.68): s.box(-6.52,-6.4,v+dv-0.2,v+dv+0.2,3.9,5.4,mat='accent')
    for v in (-6.3,-3.4,0.0,3.0): s.box(-6.52,-6.4,v-0.45,v+0.45,0.12,0.62,mat='accent')  # segmental cellar openings, facade base
    s.steps(((-6.4,-9),(-6.4,5)),0.5,w=1.7,top=0.35,n=2)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9/ridge 8.8m (2 stories+attic, photo), chimneys 9.6; Overture height 3.16m not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
