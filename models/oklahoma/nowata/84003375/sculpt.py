#!/usr/bin/env python3
"""Nowata County Courthouse (84003375), 229 N. Maple St., Nowata.
Evidence read/viewed: 1910 three-story stone and red-brick courthouse, hipped red-tiled roof, rusticated stone ground floor, raised main entrance up concrete stairs with stepped stone piers, central front projection ~5ft, recessed entrance framed by two monumental columns supporting third-floor balcony, broad stone frieze inscribed NOWATA COUNTY, tin projecting cornice, low parapet, entry portico pediment with carved stone wreath/eagle tympanum, small octagonal cupola. Photo 1 (front, facing NE) viewed.
MATCH: REJECTED nearest cand0 925290dc (score34.9,5.1m,247m2,22x14.5m) and cand1 (186m2) as too small for 3-story courthouse; chosen cand2 57f0c8d5 score15.2 dist24.8m area885m2: 32.5m N-S front x 26.8m deep main block west of Maple St with NRHP point in street east of east facade, size/address convergence; identity_held. West protrusion modelled as lower annex (undocumented in nomination). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003375"; NAME='Nowata County Courthouse'; GERS="57f0c8d5-2918-4046-9a33-fe12e8ced652"
ANG=0; EAVE=10.5; TOTAL=18.2
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-95.63843873,36.70262171)
FOOTPRINTS=[{'gersId': '57f0c8d5-2918-4046-9a33-fe12e8ced652', 'version': 2, 'outline': [[-95.6385567, 36.7026759], [-95.638562, 36.7025837], [-95.6384931, 36.7025812], [-95.6384992, 36.7024745], [-95.6382154, 36.7024641], [-95.6381988, 36.702755], [-95.6384897, 36.7027657], [-95.6384949, 36.7026736], [-95.6385567, 36.7026759]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000011c9eb1cdee857c0fc17ad48f1594240f99d2633dee857c0f1193f43ee59424030ce2912dde857c06864462eee5942406ba1bf2bdde857c011e335afea5942406eb36785d8e857c09a0ef857ea5942402c96c73fd8e857c0dd0c37e0f35942404d15e703dde857c01220f939f45942406b8ab619dde857c09ce16135f159424011c9eb1cdee857c0fc17ad48f1594240",-95.63843873,36.70262171)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.2,21.2,-17.0,15.5,0,10.5); s.roof_hip(-5.2,21.2,-17.0,15.5,10.5,13.4,7.0,over=0.45)  # main block, hipped red-tile roof
    s.walls(-10.8,-5.2,-4.4,5.9,0,6.5); s.roof_hip(-10.8,-5.2,-4.4,5.9,6.5,8.2,2.2,over=0.3)  # west annex protrusion in footprint
    E=((21.2,-17.0),(21.2,15.5))  # east front on Maple
    for t in (0.1,0.24,0.38,0.62,0.76,0.9): s.win(E,t,1.2,1.0,2.9); s.win(E,t,1.2,4.2,6.6); s.win(E,t,1.2,7.6,9.9)
    s.win(E,0.5,2.2,1.2,3.9,'door'); s.win(E,0.5,1.6,7.6,10.0,'door')  # recessed entry + balcony door
    for seg in (((21.2,15.5),(-5.2,15.5)),((-5.2,-17.0),(21.2,-17.0))):
        for t in (0.16,0.36,0.56,0.76,0.92): s.win(seg,t,1.2,4.2,6.6); s.win(seg,t,1.2,7.6,9.9); s.win(seg,t,1.1,1.0,2.9)
    s.walls(-5.2,21.2,-17.0,15.5,0,3.3,mat='trim')  # rusticated stone ground floor
    s.box(21.2,22.5,-3.6,3.6,0,10.5,mat='wall')  # central front projection
    s.column(22.9,-2.4,1.2,10.2,0.42,mat='trim'); s.column(22.9,2.4,1.2,10.2,0.42,mat='trim')  # monumental columns
    s.box(21.2,23.1,-3.4,3.4,6.9,7.15,mat='trim'); s.rail(((23.05,-3.3),(23.05,3.3)),7.15,8.0,n=11)  # third-floor balcony
    s.roof_gable(21.0,23.4,-4.2,4.2,10.5,12.3,axis='u',over=0.25)  # portico pediment (carved tympanum not modelled)
    s.box(21.2,21.34,-10.0,8.0,10.05,10.45,mat='trim')  # NOWATA COUNTY frieze band, lettering not modelled
    s.band(-5.2,21.2,-17.0,15.5,10.2,10.55,mat='trim',off=0.1)  # projecting cornice/parapet
    s.cyl(8.0,-0.7,2.3,13.0,15.6,mat='trim',seg=8); s.cone(8.0,-0.7,2.8,15.6,17.4,mat='roof',seg=8)  # octagonal cupola
    s.steps(E,0.5,w=4.2,top=1.2,n=5)
    # Stage 5 fix (judge largest discrepancy)
    s.column(23.35,-2.6,0.9,10.35,0.58,mat='trim'); s.column(23.35,2.6,0.9,10.35,0.58,mat='trim')
    for v in (-2.6,2.6): s.box(22.65,24.05,v-0.7,v+0.7,0.55,1.05,mat='trim'); s.box(22.65,24.05,v-0.72,v+0.72,9.85,10.4,mat='trim')
    s.box(21.2,23.85,-3.55,3.55,6.85,7.18,mat='trim'); s.rail(((23.8,-3.45),(23.8,3.45)),7.18,8.15,n=13)
    s.roof_gable(20.9,24.1,-4.5,4.5,10.35,12.65,axis='u',over=0.2,gable='trim')
    s.box(23.95,24.12,-3.2,3.2,10.55,11.15,mat='accent')  # wreath/eagle tympanum panel
    s.box(21.15,21.42,-11.0,9.0,9.95,10.5,mat='trim')
    s.cyl(8.0,-0.7,2.45,12.55,16.0,mat='trim',seg=8); s.cone(8.0,-0.7,3.0,16.0,18.2,mat='roof',seg=8)
    for v in (-1.9,-0.7,0.5): s.win(((10.45,v-0.45),(10.45,v+0.45)),0.5,0.65,13.6,15.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 17.4m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
