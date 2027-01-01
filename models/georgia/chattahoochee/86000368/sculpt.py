#!/usr/bin/env python3
"""Chatahoochee County Jail (86000368), Mt. Olive and Boyd Sts., Cusseta, Georgia.
Evidence: 1902 Chattahoochee County Jail: two-story square brick fireproof structure, original metal roof, Romanesque arched window/door openings, extended second story of central bay, iron bars on windows, steel plate doors, no jailer residence/kitchen. Photo 1 of 7 viewed (front, photographer facing northeast): tall square brick block, stepped parapet, central projecting bay upper floor, tall narrow arched windows, brick chimney, corbelled cornice.
MATCH: Chosen 3cd1ed61 score 18.8, dist 21.2m, area 58.6m2, height 6.33m. Nearest cc5447d4 (25.4, 14.6m) explicitly REJECTED: Overture height 4.1m is one-story, incompatible with documented/photo two-story jail; chosen candidate height/square plan converge. identity_held: assumptive <=25m match, no name/address evidence.
Frame: u at 79.2deg, explicit dimensions/features from evidence; no generator."""
import sys
from pathlib import Path
REF="86000368"; NAME="Chatahoochee County Jail"; GERS="3cd1ed61-8146-4c9a-8731-0ffb0f190fb4"
ANG=79.2; EAVE=7.3; TOTAL=8.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.16, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-84.77570740,32.30668147)
FOOTPRINTS=[{'gersId': '3cd1ed61-8146-4c9a-8731-0ffb0f190fb4', 'version': 4, 'outline': [[-84.7756607, 32.3067103], [-84.7757384, 32.3067227], [-84.7757541, 32.3066527], [-84.7756764, 32.3066402], [-84.7756607, 32.3067103]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b8d2c66ca43155c055ec7948422740401690acb2a53155c06db87eb0422740403a4f86f4a53155c074dd4a6540274040db91a0aea43155c0c7516ffc3f274040b8d2c66ca43155c055ec794842274040",-84.77570740,32.30668147)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-3.95,3.95,-3.7,3.7,0,EAVE)
    # stage-5: low-pitch metal roof tucked behind parapet/cornice (photos)
    s.roof_hip(-3.95,3.95,-3.7,3.7,7.35,7.75,1.6,over=0.08)
    s.box(-1.3,1.3,-3.84,-3.7,3.7,EAVE,mat='wall')            # extended central bay, flush

    F=((-3.95,-3.7),(3.95,-3.7)); Bk=((3.95,3.7),(-3.95,3.7))
    s.win(F,0.5,1.1,0.1,3.0)  # dark steel plate (rect reads in render)                           # steel-plate front door, legible
    # narrow barred shallow-arch windows (rect + iron bars on front/sides)
    for t in (0.18,0.82): s.win(F,t,0.75,1.2,3.2); s.win(F,t,0.75,4.5,6.6)
    s.win(((-1.3,-3.86),(1.3,-3.86)),0.5,0.8,4.5,6.6)         # central bay window
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,0.75,1.2,3.2); s.win(Bk,t,0.75,4.5,6.6)
    for seg in (((-3.95,3.7),(-3.95,-3.7)),((3.95,-3.7),(3.95,3.7))):
        for t in (0.3,0.7): s.win(seg,t,0.75,1.2,3.2); s.win(seg,t,0.75,4.5,6.6)
    for cu in (-2.53,0.0,2.53):                               # iron bars, front windows
        for du in (-0.22,0,0.22):
            if cu: s.box(cu+du-0.03,cu+du+0.03,-3.82,-3.76,1.2,3.2,mat='accent')
            s.box(cu+du-0.03,cu+du+0.03,-3.96,-3.9,4.5,6.6,mat='accent') if cu==0 else s.box(cu+du-0.03,cu+du+0.03,-3.82,-3.76,4.5,6.6,mat='accent')

    s.band(-3.95,3.95,-3.7,3.7,6.9,7.15,mat='trim',off=0.1)    # corbelled cornice
    s.band(-3.95,3.95,-3.7,3.7,7.15,7.6,mat='wall',off=0.14)   # brick parapet hiding roof
    s.box(-1.4,1.4,-3.88,-3.6,7.6,8.05,mat='wall')             # stepped front parapet
    s.box(-0.65,0.65,-3.88,-3.6,8.05,8.35,mat='wall')
    s.chimney(-2.4,2.2,7.5,8.6,0.55)                           # modest chimney
    s.steps(((-0.9,-3.85),(0.9,-3.85)),0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 8.6m (stage-5 chimney top; roof 7.9m behind parapet) from nomination/photo proportion; Overture height 6.3275675773620605.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ga2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
