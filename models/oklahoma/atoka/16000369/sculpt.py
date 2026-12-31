#!/usr/bin/env python3
"""Dunbar School (16000369), NE. corner of OK 3 and S. Dunbar St., Atoka.
Evidence: Section 7 read; Photos PDF not digitized, Text-embedded photos viewed (south facade, entry). Dunbar School rectangular 54ft facade x 77ft sides, one storey crawl space, eave 13ft, pitched roof 23ft, gable ends facade/back, natural sandstone random veneer, all window openings infilled painted block with cast-stone sills, south facade thirds with 3x6ft windows flanking wood canopy on thin metal columns over concrete porch/2 steps, pair metal doors inset 4.5ft under 11ft arch with infilled transom, attic vents below gable peaks, west/east banks of windows (24ft openings) infilled plus 3x6ft rear windows, north blank with centred door/4 steps.
MATCH: score 90 point-in-footprint area 427m2; outline 18.6x23.6m vs documented 16.5x23.5m (facade incl canopy/porch). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -9.0..9.0m, v -11.8..11.8m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000369"; NAME='Dunbar School'; GERS="019e0b0e-9143-4e31-93ae-bd8106443d83"
ANG=0; EAVE=4.0; TOTAL=7.0
U0=-9.0; U1=9.0; V0=-11.8; V1=11.8
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-96.12611320,34.37510903)
FOOTPRINTS=[{'gersId': '019e0b0e-9143-4e31-93ae-bd8106443d83', 'version': 2, 'outline': [[-96.1262107, 34.3752159], [-96.1262145, 34.3750046], [-96.1260157, 34.3750021], [-96.1260119, 34.3752135], [-96.1262107, 34.3752159]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f0390bd6130858c038b8191307304140fc71fbe5130858c0be6c962600304140159227a4100858c036b79d1100304140095a3794100858c044c2f7fe06304140f0390bd6130858c038b8191307304140",-96.12611320,34.37510903)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-3.0,3.0,-14.6,-11.8,0,3.2)  # entry canopy volume S
    s.roof_gable(-3.3,3.3,-14.9,-11.5,3.2,4.6,axis='v',over=0.25)
    # Stage 2: openings/features
    """ + "
    ".join(winlines) + f"""
    # Stage 3: materials/refinement
    s.win(Bk,0.5,2.4,0.3,3.4,'arch')  # arched entry opening
    s.win(Bk,0.5,0.8,5.6,6.3); s.win(F,0.5,0.8,5.6,6.3)  # attic vents
    for u in (-2.7,2.7): s.column(u,-14.4,0,3.2,0.09,mat='accent')  # canopy columns
    s.steps(Bk,0.5,w=3.0,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 7.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
