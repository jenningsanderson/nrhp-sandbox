#!/usr/bin/env python3
"""Northwood Congregational Church (79000208), US 4, Northwood.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
Greek Revival clapboard church: full-width tetrastyle Greek Doric portico, wooden columns, full entablature continuing along sides, pediment flush-boarded tympanum, antae/pilasters behind columns and at rear corners, two panel doors flanking two-part vestibule window, small gallery windows above doors, three tall side windows each side with center mullion/transom and purple stained glass, three-part tower over portico (two box stages, belfry with paired Doric pilasters and louvered openings, full entablature/cornice, flat cap in photo).
MATCH: Chosen cfb0bf7a score45.8 dist19.2m area780.3m2 exact name Northwood Congregational Church. Footprint merges church (19.4x14m, front NE end) with later parish-hall wing extending NE on SE side; hall modelled lower and flagged, church is the NRHP building. Rejected 1643d968 (34.8m, small neighbour).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 64deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000208"; NAME="Northwood Congregational Church"; GERS="cfb0bf7a-70ea-44ec-a22e-c086d54503ce"
ANG=64; EAVE=6.5; TOTAL=15.0
WALL=[0.95, 0.94, 0.91, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.55, 0.5, 0.45, 1]; TEXTURE="clapboard"
ANCHOR=(-71.2090352,43.2172810)
FOOTPRINTS=[{'gersId': 'cfb0bf7a-70ea-44ec-a22e-c086d54503ce', 'version': 2, 'outline': [[-71.2091949, 43.2173844], [-71.2093001, 43.2172267], [-71.2091687, 43.2171801], [-71.2091119, 43.2172653], [-71.2090878, 43.2172567], [-71.2091423, 43.2171751], [-71.2089896, 43.217121], [-71.2088837, 43.2172796], [-71.2088529, 43.2172687], [-71.2087537, 43.2174173], [-71.2089174, 43.2174753], [-71.2090195, 43.2173223], [-71.2091949, 43.2173844]]}]
UVPTS=[(4.59, 16.65), (-14.82, 16.68), (-14.78, 4.84), (-4.29, 4.83), (-4.29, 2.66), (-14.33, 2.67), (-14.28, -11.08), (5.24, -11.12), (5.26, -13.89), (23.55, -13.92), (23.49, 0.82), (4.66, 0.85)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005c7f017363cd51c08e548440d39b45402b233f2c65cd51c0b428a215ce9b454033761d0563cd51c0c76bb98ecc9b454015ede01662cd51c01f076f59cf9b454087bfcbb161cd51c01fab4a11cf9b454074ad629662cd51c0b500c864cc9b4540104dea1560cd51c02d23f59eca9b4540b80abd595ecd51c0420b64d1cf9b45402fcb8dd85dcd51c0e378f475cf9b4540d19a7a385ccd51c0d58a8054d49b45402f2416e75ecd51c009980a3bd69b45407b2e539360cd51c083989537d19b45405c7f017363cd51c08e548440d39b4540",-71.2090352,43.2172810)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    s.walls(-14.8,1.5,2.7,16.7,0,6.5)  # church body, front NE at u=4.6
    s.roof_gable(-14.8,1.5,2.7,16.7,6.5,10.6,axis='u',over=0.4)
    s.roof_gable(1.5,4.6,2.7,16.7,6.5,10.6,axis='u',over=0.4)  # portico pediment
    s.box(4.35,4.75,2.6,16.8,5.9,6.55,mat='trim')  # portico entablature
    for v in (4.3,8.0,11.4,15.1): s.column(4.45,v,0.5,5.9,0.3)  # Doric tetrastyle
    s.walls(0.2,4.2,7.7,11.7,8.0,11.0)  # tower box stages
    s.walls(0.45,3.95,7.95,11.45,11.0,13.9)  # belfry stage
    s.box(0.1,4.3,7.6,11.8,13.9,14.45,mat='trim')  # belfry entablature/cornice
    s.box(0.35,4.05,7.85,11.55,14.45,14.75,mat='roof')  # flat belfry cap (photo), no pyramid
    s.walls(1.5,5.0,0.9,2.7,0,3.0,mat='accent')  # low connector church->hall, closes the gap
    s.roof_gable(1.5,5.0,0.9,2.7,3.0,3.9,axis='u',over=0.2)
    s.walls(4.7,23.5,-13.9,0.9,0,3.2,mat='accent')  # later parish hall suppressed: lower, muted, church dominates
    s.roof_gable(4.7,23.5,-13.9,0.9,3.2,5.2,axis='u',over=0.35)
    for t in (0.18,0.5,0.82):
        s.win(((-14.8,16.7),(1.5,16.7)),t,1.35,1.7,5.4)
        s.win(((1.5,2.7),(-14.8,2.7)),t,1.35,1.7,5.4)
    F=((1.5,16.7),(1.5,2.7))
    for t in (0.3,0.7):
        s.win(F,t,1.25,0.5,3.3,'door'); s.win(F,t,0.85,4.1,5.5)
    s.win(F,0.5,1.15,1.5,3.6)
    for seg in (((3.95,11.45),(3.95,7.95)),((0.45,11.45),(3.95,11.45)),((0.45,7.95),(0.45,11.45)),((3.95,7.95),(0.45,7.95))):
        s.win(seg,0.5,1.25,11.5,13.5)
    for t in (0.2,0.4,0.6,0.8): s.win(((4.7,-13.9),(23.5,-13.9)),t,1.2,1.0,2.7)
    for u,v in ((0.6,8.1),(0.6,11.3),(3.8,8.1),(3.8,11.3)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,11.0,13.9,mat='trim')  # paired Doric pilasters at belfry corners
    s.band(-14.8,1.5,2.7,16.7,5.95,6.5,mat='trim',off=0.14)  # entablature along sides
    for v in (3.1,7.3,12.1,16.3): s.box(1.35,1.62,v-0.28,v+0.28,0.5,5.9,mat='trim')  # antae
    s.chimney(-13.6,9.7,8.6,11.2,0.75,mat='accent')
    s.box(1.5,5.0,4.5,14.9,0,0.5,mat='accent')  # portico platform/steps mass
    s.band(-14.8,1.5,2.7,16.7,0,0.6,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 15.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
