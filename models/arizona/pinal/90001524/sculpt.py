#!/usr/bin/env python3
"""Coolidge Woman's Club (90001524), 240 W. Pinkley Ave., Coolidge.
Evidence read/viewed: 1928 Spanish Colonial Revival clubhouse by C. Louis Kelley, Section 7 + photos: rectangular 67x34 ft adobe, rock foundation, pebble-dash stucco, low-pitch gable roof wood shingles, south main facade with French-door windows with iron balconies flanking iron-grilled front door, wrought-iron lantern, 'COOLIDGE WOMAN'S CLUB' lettering in front gable; west facade 2 small + 3 larger windows, east 2 small + side door + 3 larger. Footprint includes later addition massing.
MATCH: chosen GERS score 36.8 dist 3.2m area 330m2 margin 9.8 over next candidate; awaiting judge; footprint 330m2 vs 67x34ft (212m2) original - addition included.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.7deg, modelled extent 21.8x17.1m, front +u.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank 330 m2 outline to documented 67x34 ft clubhouse, low-pitch gable (total 6.8->5.9 m), front gable lettering band, French doors with iron balconies, lantern, documented 2-small+3-large side windows. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90001524"; NAME="Coolidge Woman's Club"; GERS="09099fb4-4e69-4090-9fa9-13ee6031d2dc"
ANG=-89.65; EAVE=4.2; TOTAL=5.9; W=20.4; D=10.4
WALL=[0.88, 0.8, 0.68, 1]; ROOF=[0.45, 0.36, 0.3, 1]; ACCENT=[0.16, 0.19, 0.21, 1]; TEXTURE="stucco"
ANCHOR=(-111.5190633,32.9789661)
FOOTPRINTS=[
 {'gersId': '09099fb4-4e69-4090-9fa9-13ee6031d2dc', 'version': 4, 'outline': [[-111.5190138, 32.9789081], [-111.5189747, 32.9789083], [-111.5189759, 32.9790758], [-111.5190499, 32.9790754], [-111.5190498, 32.9790586], [-111.5191597, 32.9790581], [-111.5191586, 32.9789096], [-111.5191184, 32.9789098], [-111.5191182, 32.9788783], [-111.5190136, 32.9788788], [-111.5190138, 32.9789081]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000d4ba88537e15bc00ea551dc4c7d4040e4fca8e136e15bc03824ffdd4c7d4040617ab1e636e15bc00ba7165b527d40407e5f121d38e15bc0b8a8bb57527d4040b4ffa61c38e15bc00cefcdca517d4040ad399be939e15bc024319cc6517d4040fa1bfee439e15bc0c7dee6e84c7d40401eb0613c39e15bc0f05d94ea4c7d404089f08a3b39e15bc0cda156e24b7d4040788bd18437e15bc0b55f88e64b7d40400d4ba88537e15bc00ea551dc4c7d4040",-111.5190633,32.9789661)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 67x34 ft (20.4x10.4 m) clubhouse centred on
    # anchor, low-pitch gable, south front gable end at +u legible.
    s.box(-10.4,10.4,-5.4,5.4,0,0.45,mat='trim')  # rock foundation
    s.walls(-10.2,10.2,-5.2,5.2,0.3,EAVE)
    s.roof_gable(-10.2,10.2,-5.2,5.2,EAVE,TOTAL,axis='u',over=0.45)  # low-pitch gable
    # south front (+u gable end): French doors + iron balconies flanking door
    s.win(((10.2,-5.2),(10.2,5.2)),0.5,1.35,0.45,3.15,'door')  # iron-grilled front door
    for t in (0.2,0.8): s.win(((10.2,-5.2),(10.2,5.2)),t,1.5,0.75,3.35)  # French-door windows
    for v in (-3.12,3.12):
        s.box(10.2,10.85,v-0.95,v+0.95,0.72,0.88,mat='accent')  # balcony slab
        s.rail(((10.8,v-0.9),(10.8,v+0.9)),0.88,1.75,n=6)  # iron balcony rail
    s.box(10.05,10.42,-2.6,2.6,4.55,5.25,mat='trim')  # COOLIDGE WOMAN'S CLUB gable lettering band
    for v in range(-2,3): s.box(10.38,10.5,v-0.22,v+0.22,4.75,5.08,mat='accent')  # letter strokes
    s.column(10.75,0,3.3,3.95,0.07,mat='accent'); s.box(10.55,10.95,-0.2,0.2,3.15,3.55,mat='accent')  # wrought-iron lantern
    # documented side counts: 2 small + 3 larger windows on each long side
    for seg in (((-10.2,-5.2),(10.2,-5.2)),((-10.2,5.2),(10.2,5.2))):
        for t in (0.1,0.9): s.win(seg,t,0.85,1.7,2.9)
        for t in (0.32,0.5,0.68): s.win(seg,t,1.35,1.0,3.3)
    s.win(((-10.2,-5.2),(-10.2,5.2)),0.5,1.2,0.45,3.0,'door')  # rear/side door
    for t in (0.22,0.78): s.win(((-10.2,-5.2),(-10.2,5.2)),t,1.2,1.1,3.1)
    s.steps(((10.2,-5.2),(10.2,5.2)),0.5,w=2.2,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.8m from nomination form, photo proportion and Overture height 3.7105884552001953.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
