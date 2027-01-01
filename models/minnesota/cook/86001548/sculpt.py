#!/usr/bin/env python3
"""Bally Blacksmith Shop (86001548), Broadway and First Sts., Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Bally Blacksmith Shop, wood-frame wood-sided 1-storey gable roof about 23x46ft, SW false front, double-hung sash flanking central oversized strap-hinged double doors (team+wagon), small gabled dormer rear NW, brick chimney rear SE + metal stovepipe front, BILL BALLY BLACKSMITHING & WELDING REPAIRING sign. Photo looking SE viewed.
MATCH: REJECT nearest 1198m2 merged/wrong; chosen name-matched Bally Blacksmith & Metal Shop 134m2 7.5x17.6 at 64.3m (point offset), identity by name+size. GERS 52da582d-28b9-4efa-b4e5-e8f6fae9f3d8 score 21.9 dist 64.3m area 134m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=7.5m at 269deg, v=17.6m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001548"; NAME='Bally Blacksmith Shop'; GERS="52da582d-28b9-4efa-b4e5-e8f6fae9f3d8"
ANG=269; EAVE=3.8; TOTAL=6.0; W=7.55; D=17.63
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.25, 0.23, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-90.33285520,47.75070835)
FOOTPRINTS=[{'gersId': '52da582d-28b9-4efa-b4e5-e8f6fae9f3d8', 'version': 2, 'outline': [[-90.3329721, 47.7507438], [-90.3329738, 47.7506756], [-90.3327383, 47.7506729], [-90.3327366, 47.7507411], [-90.3329721, 47.7507438]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0fe356a4f9556c05f56725f18e04740315b57714f9556c0ddf3572316e047401b2895954b9556c02abfb10c16e04740aacb738e4b9556c0ac21cc4818e04740c0fe356a4f9556c05f56725f18e04740",-90.33285520,47.75070835)
T,_th=uv_transform(ANG)
A=-3.77; B=3.77; C=-8.82; E=8.82; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_gable(A,B,C,E,EAVE,TOTAL,axis='v',over=0.3); s.box(A-0.15,B+0.15,E-0.4,E+0.15,0,5.5,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.18,0.9,1.3,2.9); s.win(F,0.82,0.9,1.3,2.9); s.win(F,0.5,2.7,0.1,3.2,'door'); [s.win(Lf,t,0.85,1.4,2.9) for t in (0.3,0.6)]; [s.win(Rt,t,0.85,1.4,2.9) for t in (0.3,0.6)]
    # Stage 3: materials/refinement
    s.box(A+0.7,B-0.7,E+0.16,E+0.26,3.9,5.15,mat='trim'); s.dormer(A+0.1,C+D*0.65,'W',4.3,w=1.1,h=1.2,depth=1.3); s.chimney(B-0.8,C+2.5,4.6,6.7,0.7,mat='accent'); s.column(B-0.8,E-2.5,4.4,6.4,0.14,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
