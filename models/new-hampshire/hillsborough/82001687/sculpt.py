#!/usr/bin/env python3
"""Wilton Public and Gregg Free Library (82001687), Forest St., Wilton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). 1905-07 Neoclassical, rectangular 45x65ft, front projecting pedimented pavilion, basement half above grade granite base, Flemish bond brick, 4 monumental limestone Corinthian columns flanking arched entrance, limestone pilasters/entablature, copper cornice/pediment, round-headed front windows, curved bay projections east/west, 2 brick chimneys, slate hip roof copper skylight monitor. Photo: curved side bay, tall windows, entablature, basement windows.
MATCH: score 63.7, dist 1.3m, 352m2, exact name match. Identity: confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 28deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001687"; NAME="Wilton Public and Gregg Free Library"; GERS="4761dcbf-99da-4e3d-9d3b-388254a41857"
ANG=28; EAVE=8.2; TOTAL=12.4
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.35, 0.38, 0.4, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-71.73847018333333, 42.8453161)
FOOTPRINTS=[{'gersId': '4761dcbf-99da-4e3d-9d3b-388254a41857', 'version': 2, 'outline': [[-71.7383327, 42.8452644], [-71.7383654, 42.8453095], [-71.7383327, 42.8453222], [-71.7383853, 42.8453949], [-71.738418, 42.8453822], [-71.7384532, 42.8454309], [-71.7386065, 42.8453713], [-71.7385713, 42.8453226], [-71.7386125, 42.8453066], [-71.7385599, 42.8452339], [-71.7385187, 42.8452499], [-71.738486, 42.8452048], [-71.7383327, 42.8452644]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005004ccd740ef51c08d3cb59f316c4540df5ff36041ef51c0c2bf081a336c45405004ccd740ef51c098ca9184336c454038d66ab441ef51c044da6be6356c4540c631923d42ef51c06ecfe27b356c454019e835d142ef51c090436914376c45403c87325445ef51c00e3d7320356c4540e9d08ec044ef51c0ecc8ec87336c4540adfa5c6d45ef51c0e60bb501336c4540c528be9044ef51c03afcda9f306c454001ffefe343ef51c040b91226316c454072a3c85a43ef51c00b36bfab2f6c45405004ccd740ef51c08d3cb59f316c4540",-71.73847018333333,42.8453161)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7,7.2,-10.3,10.6,0,EAVE); s.roof_hip(-7,7.2,-10.3,10.6,EAVE,11.2,5.5)
    s.prism([(-10.7,-3),(-9.8,-4.6),(-6.9,-4.6),(-6.9,4.5),(-9.8,4.5),(-10.7,3)],0,7.4,cap='roof')  # west curved bay approx
    s.prism([(10.2,-3),(9.3,-4.7),(7.2,-4.7),(7.2,4.5),(9.3,4.5),(10.2,3)],0,7.4,cap='roof')  # east curved bay
    s.walls(-3.4,3.6,-12.2,-10.3,0,7.6); s.roof_gable(-3.4,3.6,-12.2,-10.3,7.6,9.6,axis="v")  # entrance pavilion (front -v)
#STAGE2
    s.win(((-3.4,-12.2),(3.6,-12.2)),.5,2.0,1.2,5.2,'arch')
    for u in (-5.2,5.4): s.win(((-7,-10.3),(7.2,-10.3)),(u+7)/14.2,1.5,2.2,6.2,'arch')
    for v in (-7,7.5):
        s.win(((-7,10.6),(-7,-10.3)),(10.6-v)/20.9,1.2,2.4,5.8); s.win(((7.2,-10.3),(7.2,10.6)),(v+10.3)/20.9,1.2,2.4,5.8)
    for t in (.3,.5,.7): s.win(((-10.7,-3),(-10.7,3)),t,1.3,2.2,6.0); s.win(((10.2,3),(10.2,-3)),t,1.3,2.2,6.0)
    for u in (-5,0,5): s.win(((-7,10.6),(7.2,10.6)),(u+7)/14.2,1.2,2.4,5.8)
    for u in (-5.2,5.4): s.win(((-7,-10.3),(7.2,-10.3)),(u+7)/14.2,1.1,.2,1.6)
#STAGE3
    for u in (-3.1,-2.2,2.4,3.3): s.column(u,-12.5,1.0,7.6,.28)
    s.band(-7,7.2,-10.3,10.6,0,1.4,mat='trim',off=.14); s.band(-7,7.2,-10.3,10.6,7.5,8.2,mat='trim',off=.18)
    s.walls(-2.2,2.4,-2.2,2.4,10.6,11.8); s.pyramid(.1,.1,2.7,2.7,11.8,12.4,mat='trim')  # skylight monitor
    s.chimney(-5.5,8.5,9.5,12.0,1.0); s.chimney(5.7,8.5,9.5,12.0,1.0)
    s.steps(((-3.4,-12.2),(3.6,-12.2)),.5,w=3.4,top=1.1,n=5)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 12.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
