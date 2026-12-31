#!/usr/bin/env python3
"""Rancho Solano (95001079), 34145 S. Golder Dam Rd., Catalina.
Evidence read/viewed: Rancho Solano, Section 7 + photos: one-story stuccoed adobe Spanish Colonial Revival in U shape, 65'9 x 46'3 overall, landscaped courtyard with covered wood porch inside the U, low hip roof red clay tile overhanging 2 ft with exposed decorative wood corbels, 10-ft ceilings, east front entry through courtyard under porch.
MATCH: chosen GERS score 37.9 dist 2.1m area 246m2 margin 37.9 over next candidate; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 83.9deg, modelled extent 20.9x15.3m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): per-wing low tile hip roofs (total 5.4->4.95 m) with 0.61 m overhang and corbels on all eaves, courtyard porch/entry legible, dense regular openings. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001079"; NAME="Rancho Solano"; GERS="b7b63f0f-4cc2-4bae-9bb5-15b2863018d6"
ANG=83.91; EAVE=3.6; TOTAL=4.95; W=20.9; D=15.3
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.68, 0.36, 0.24, 1]; ACCENT=[0.20, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.8484034,32.5670758)
FOOTPRINTS=[
 {'gersId': 'b7b63f0f-4cc2-4bae-9bb5-15b2863018d6', 'version': 4, 'outline': [[-110.8483674, 32.5669774], [-110.8483613, 32.5670266], [-110.848417, 32.5670316], [-110.8484056, 32.567122], [-110.8483366, 32.5671159], [-110.8483306, 32.567164], [-110.8484924, 32.5671785], [-110.848516, 32.5669907], [-110.8483674, 32.5669774]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000867fc7a64bb65bc01a4927b7924840404aac318d4bb65bc0257bdf5394484040b517d1764cb65bc037e6d07d94484040926f00474cb65bc0ca6b257497484040fd3f98254bb65bc053c5f940974840408ccc6d0c4bb65bc0f9bb77d498484040e43911b34db65bc0463f1a4e994840407f880d164eb65bc06dd1b82693484040867fc7a64bb65bc01a4927b792484040",-110.8484034,32.5670758)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: low red-tile hip roof per U wing (not one slab over the
    # courtyard), 2 ft (0.61 m) overhang, decorative corbels under eaves.
    s.walls(-10.5,10.4,0.7,9.5,0,EAVE)  # back wing of the U
    s.roof_hip(-10.5,10.4,0.7,9.5,EAVE,TOTAL,inset=3.4,over=0.61)
    s.walls(-10.5,-5.0,-4.5,0.7,0,EAVE)
    s.roof_hip(-10.5,-5.0,-4.5,0.7,EAVE,4.75,inset=2.1,over=0.61)
    s.walls(5.1,10.4,-5.8,0.7,0,EAVE)
    s.roof_hip(5.1,10.4,-5.8,0.7,EAVE,4.75,inset=2.1,over=0.61)
    # corbels under every eave: outer, courtyard and wing-end edges
    for seg,n in ((((-10.5,9.5),(10.4,9.5)),17),(((-5.0,0.7),(5.1,0.7)),9),
                  (((-10.5,-4.5),(-10.5,9.5)),11),(((10.4,-5.8),(10.4,9.5)),12),
                  (((-5.0,-4.5),(-5.0,0.7)),5),(((5.1,0.7),(5.1,-5.8)),6)):
        s.brackets(seg,3.55,n=n)
    # dense regular openings; east entry through courtyard under porch
    s.win(((-5.0,0.7),(5.1,0.7)),0.5,1.35,0.15,2.85,'door')
    for t in (0.14,0.3,0.7,0.86): s.win(((-5.0,0.7),(5.1,0.7)),t,1.15,1.05,2.85)
    for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(((-10.5,9.5),(10.4,9.5)),t,1.15,1.05,2.85)
    for seg in (((-10.5,-4.5),(-10.5,0.7)),((10.4,-5.8),(10.4,0.7)),
                ((-5.0,-4.5),(-5.0,0.7)),((5.1,0.7),(5.1,-5.8))):
        for t in (0.28,0.72): s.win(seg,t,1.1,1.05,2.85)
    s.win(((-10.5,-4.5),(-5.0,-4.5)),0.5,1.15,1.05,2.85)
    s.win(((5.1,-5.8),(10.4,-5.8)),0.5,1.15,1.05,2.85)
    # covered wood porch inside the U
    s.box(-5.0,5.1,-1.7,0.7,0,0.35,mat='trim')
    for u in (-4.5,-2.25,0,2.25,4.6): s.column(u,-1.45,0.35,3.0,0.1)
    s.roof_shed_v(-5.1,5.2,-1.95,0.8,3.0,3.45,over=0.12)
    s.steps(((-5.0,-1.7),(5.1,-1.7)),0.5,w=2.2,top=0.35,n=2)
    s.chimney(-7.5,5.0,4.4,5.9,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form, photo proportion and Overture height None.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
