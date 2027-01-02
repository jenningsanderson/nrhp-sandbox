#!/usr/bin/env python3
"""Inkwell (78001960), E of Lake Landing on U.S. 264, Lake Landing.
Evidence: c.1855-57 Inkwell/Octagon House: eight-sided two-story frame house on brick piers, low-pitched tent roof rising all sides to central octagonal stuccoed-brick chimney, stuccoed exterior after restoration (weatherboard/shingle earlier), front entrance NW face, rear door SW, 6/6 sash centered N/E/S faces both levels + above entrance, bracketed cornice/frieze with dentils. NPS PDFs placeholders; NC HPO nomination extract (HY0002) read, no photos viewed.
MATCH: identity_held shape-convergence: score 17.4, dist 22.6m, area 126.6m2, but candidate outline is 8-vertex ~13x13m octagon - only octagon house, south of US264 NRHP point; no other candidate within 63m. Sculpted flagged, score below threshold. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 10.6deg, v depth 10.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001960"; NAME='Inkwell'; GERS="282c759e-5997-454e-b7af-bf26aeff39e0"
ANG=10.56; EAVE=6.2; TOTAL=8.8; W=13.48; D=10.68
U0=-7.01; U1=6.46; V0=-6.02; V1=4.66; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.2, 0.23, 0.27, 1]; TEXTURE="stucco"
ANCHOR=(-76.0527081375,35.48463415)
FOOTPRINTS=[{'gersId': '282c759e-5997-454e-b7af-bf26aeff39e0', 'version': 4, 'outline': [[-76.0526475, 35.4846863], [-76.0527704, 35.4846675], [-76.0527605, 35.4846242], [-76.0527838, 35.4846207], [-76.0527719, 35.484569], [-76.0526371, 35.4845896], [-76.0526527, 35.4846571], [-76.0526412, 35.4846588], [-76.0526475, 35.4846863]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d6ad9e935e0353c0dda85f330abe4140998c1997600353c090f7aa9509be41405281936d600353c0d2ec702a08be41408db04dcf600353c079bb140d08be41407529649d600353c0e5d3635b06be41409ac3ff675e0353c0a9fd310807be4140f3226ea95e0353c019236d3e09be4140051b32795e0353c0fbdbaf4c09be4140d6ad9e935e0353c0dda85f330abe4140",-76.0527081375,35.48463415)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    s.prism([(6.3*math.cos(math.radians(22.5+45*i)),6.3*math.sin(math.radians(22.5+45*i))) for i in range(8)],0.5,EAVE,mat='wall')
    s.cone(0,0,6.9,EAVE,TOTAL,mat='roof',seg=8)  # tent roof
    [s.box(x-0.55,x+0.55,y-0.55,y+0.55,1.5,3.4,mat='accent') for x,y in [(0,-5.85),(5.85,0),(0,5.85)]]  # S/E/N windows low approx
    [s.box(x-0.55,x+0.55,y-0.55,y+0.55,4.1,5.8,mat='accent') for x,y in [(0,-5.85),(5.85,0),(0,5.85)]]
    s.box(-4.7,-3.6,3.6,4.7,0.5,2.9,mat='accent')  # NW entrance approx
    s.box(-4.7,-3.6,-4.7,-3.6,0.5,2.9,mat='accent')  # SW rear door
    s.cyl(0,0,0.95,TOTAL-0.4,9.7,mat='trim',seg=8)  # central octagonal chimney
    s.cyl(0,0,6.45,5.75,6.2,mat='trim',seg=8)  # bracketed cornice band approx
    [s.box(x-0.4,x+0.4,y-0.4,y+0.4,0,0.6,mat='accent') for x,y in [(-4,4),(4,4),(-4,-4),(4,-4),(0,5.6),(0,-5.6)]]  # brick piers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m two stories on piers, tent roof apex 8.8m, chimney ~9.7m inferred; Overture height 5.09m near eave.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
