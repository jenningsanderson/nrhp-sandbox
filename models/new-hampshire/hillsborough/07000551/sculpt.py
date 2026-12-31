#!/usr/bin/env python3
"""Temple Town Hall (07000551), Main St., jct. of NH 45 and Gen. Miller Hwy., Temple.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1842 Temple Town Hall, rectangular wood-frame Greek Revival, gable end east facing common, originally 36x44 ft + c.1880s 20 ft west extension full width + lower/narrower 2005 west addition; clapboard, facade entablature on wide corner pilasters, central entrance with 15-light transom, tall 16/16 windows flanking and 3+1 on each side, square attic window in gable, 2-stage tower: clapboard lower stage, tall belfry with corner pilasters/entablature, tall openings with panels below, parapet with pyramidal corner spires and diamond outlines. Photo 1 viewed (east facade).
MATCH: confident: score 62, 3.0m, OSM name exact 'Temple Town Hall', footprint 28.5x11.7m = 36 ft width with extensions; library north candidate rejected by name.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -10.2deg from east.
Heights eave 5.6m/total 15.0m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="07000551"; NAME="Temple Town Hall"; GERS="683bef0c-da73-4129-95ef-1df82d2d1556"
ANG=-10.2; EAVE=5.6; TOTAL=15.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-71.85168815,42.8199707)
FOOTPRINTS=[
 {'gersId': '683bef0c-da73-4129-95ef-1df82d2d1556', 'version': 2, 'outline': [[-71.8518726, 42.8199414], [-71.8515296, 42.8198957], [-71.8515037, 42.82], [-71.8518467, 42.8200457], [-71.8518726, 42.8199414]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f156a71485f651c077d1fcd6f3684540dde401767ff651c0c5d0a057f268454012fb5f097ff651c0295c8fc2f5684540276d05a884f651c0db5ceb41f7684540f156a71485f651c077d1fcd6f3684540",-71.85168815,42.8199707)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.0,14.2,-5.9,5.9,0,5.6); s.roof_gable(-8.0,14.2,-5.9,5.9,5.6,8.8,axis='u',over=0.4)
    s.walls(-14.2,-8.0,-4.6,4.6,0,4.6); s.roof_gable(-14.2,-8.0,-4.6,4.6,4.6,7.0,axis='u',over=0.3)
    s.walls(9.5,13.0,-1.8,1.8,5.6,9.5)
    s.walls(9.8,12.7,-1.5,1.5,9.5,13.2)
    s.box(9.55,12.95,-1.75,1.75,13.2,13.95,mat='trim')
    for cu,cv in ((9.8,-1.5),(9.8,1.5),(12.7,-1.5),(12.7,1.5)): s.cone(cu,cv,0.38,13.9,15.0,seg=4)
    E=((14.2,-5.9),(14.2,5.9)); N=((14.2,5.9),(-14.2,5.9)); So=((-14.2,-5.9),(14.2,-5.9))
    s.win(E,0.5,1.4,0.1,3.4,'door'); s.win(E,0.2,1.15,1.0,4.3); s.win(E,0.8,1.15,1.0,4.3); s.win(E,0.5,1.0,6.1,7.1)
    for t in (0.18,0.38,0.58,0.8):
        s.win(N,t,1.15,1.0,4.3); s.win(So,t,1.15,1.0,4.3)
    BE=((12.7,-1.5),(12.7,1.5)); BN=((12.7,1.5),(9.8,1.5)); BS=((9.8,-1.5),(12.7,-1.5))
    for seg in (BE,BN,BS): s.win(seg,0.5,1.05,10.4,12.6)
    s.band(-8.0,14.2,-5.9,5.9,5.05,5.6,mat='trim',off=0.12)
    s.box(14.2,14.5,-5.9,-5.1,0,5.6,mat='trim'); s.box(14.2,14.5,5.1,5.9,0,5.6,mat='trim')
    s.box(14.2,14.42,-0.85,0.85,3.45,4.35,mat='accent')
    s.steps(E,0.5,w=2.0,top=0.35,n=2)
    s.band(9.8,12.7,-1.5,1.5,12.55,13.2,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 15.0m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
