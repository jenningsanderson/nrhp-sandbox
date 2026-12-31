#!/usr/bin/env python3
"""Rundlet-May House (76000133), 364 Middle St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1806-07 three-story almost-square white clapboard house, shallow hip asphalt roof white balustrade, boxed cornice/frieze repeated on window/portico entablatures, regular 6/6 sash 1st/2nd and 3/3 3rd, black shutters/muntins, 5-bay facade central entrance vestibule over fanlight/sidelights, open portico two fluted Tuscan columns granite floor/steps, four white-painted brick end chimneys, cut-stone foundation; attached scullery/carriage shed/stable north (not in chosen footprint). Photo: SE facade + NE elevation, balustrade, tall chimneys, carriage arches right.
MATCH: confident: top 8fdeb48d named 'Rundlet-May House Museum' score46.9 dist13.8 area201.0, square 15.2x13.4m main house; REJECTED Masonic Temple 700.8m2 across Middle St (text) and unnamed neighbor. Carriage/stable excluded - footprint is house only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 50deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000133"; NAME="Rundlet-May House"; GERS="8fdeb48d-4d69-484b-9765-6f92e032ce3d"
ANG=50; EAVE=9.4; TOTAL=11.2
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.12, 0.12, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-70.762930800,43.071326700)
FOOTPRINTS=[
 {'gersId': '8fdeb48d-4d69-484b-9765-6f92e032ce3d', 'version': 3, 'outline': [[-70.7629348, 43.0714178], [-70.7630542, 43.071313], [-70.7629268, 43.0712356], [-70.7628074, 43.0713404], [-70.7629348, 43.0714178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bdbe7becd3b051c017aded3724894540d48448e1d5b051c0cc63cdc8208945407ccfedcad3b051c0cd27863f1e894540650921d6d1b051c01871a6ae21894540bdbe7becd3b051c017aded3724894540",-70.762930800,43.071326700)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,7.6,-6.7,6.7,0,9.4); s.roof_hip(-7.6,7.6,-6.7,6.7,9.4,11.2,5.5,over=0.35)
    F=((-7.6,-6.7),(7.6,-6.7)); Bk=((7.6,6.7),(-7.6,6.7)); Lf=((-7.6,6.7),(-7.6,-6.7)); Rt=((7.6,-6.7),(7.6,6.7))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.0,3.2); s.win(F,t,0.95,4.2,6.5); s.win(F,t,0.85,7.4,9.0)
    s.win(F,0.5,1.2,0.7,3.3,'door'); s.win(F,0.5,0.95,4.2,6.5); s.win(F,0.5,0.85,7.4,9.0)
    for seg in (Lf,Rt,Bk):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,0.9,1.0,3.2); s.win(seg,t,0.9,4.2,6.5); s.win(seg,t,0.8,7.4,9.0)
    s.band(-7.6,7.6,-6.7,6.7,9.0,9.4,mat='trim',off=0.12); s.band(-7.6,7.6,-6.7,6.7,0,0.7,mat='accent',off=0.06)
    for u,v in ((-6.8,-4),(6.8,-4),(-6.8,4.5),(6.8,4.5)): s.chimney(u,v,9.2,12.4,w=1.0,mat='trim')
    s.box(-1.9,1.9,-8.4,-6.7,3.55,3.85,mat='trim'); s.column(-1.6,-8.1,0.7,3.55,0.12); s.column(1.6,-8.1,0.7,3.55,0.12)
    s.rail(((-5.5,-3.5),(5.5,-3.5)),11.1,11.9,n=14); s.rail(((-5.5,3.5),(5.5,3.5)),11.1,11.9,n=14)
    s.steps(F,0.5,w=2.0,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 11.2m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
