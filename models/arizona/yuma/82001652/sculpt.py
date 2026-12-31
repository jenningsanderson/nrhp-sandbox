#!/usr/bin/env python3
"""Pauley Apartments (82001652), 490 W. 1st St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. 1926 pair of nearly identical two-story frame Prairie-influenced apartment buildings, each L-plan about 40x30ft, copper-clad intersecting major/minor hipped roofs, eyebrow ventilator on front roof plane, vertical windows banded horizontally, recessed front porch under roof/second-story massing with flat and arched openings, molding between stories, balustrade segment. Photo: both buildings from street corner.
MATCH: score>=34 nearest is north building; pair's second footprint 877bd900 immediately south modelled as second mass (FOOTPRINTS lists both), primary GERS is north building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.9m at 89.5deg, v depth 10.1m, front facade at +v (front W). Modelled main mass u -6.4..6.6, v -5.5..4.0; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Both buildings remodelled as L-plans: rear block + front wings with recessed porch (arch entry on recess back wall, columns, beam) under full-width second story; intersecting minor hip added and eyebrow ventilator widened on the front roof plane.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001652"; NAME="Pauley Apartments"; GERS="65705180-e413-4fc9-89f7-0e478f4bfb38"
ANG=89.50; EAVE=5.6; TOTAL=7.4; W=13.90; D=10.08
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.55, 0.42, 0.3, 1]; ACCENT=[0.35, 0.28, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-114.62559542,32.72498572)
U0,U1,V0,V1=-6.42,6.64,-5.45,4.02  # modelled main mass
FOOTPRINTS=[
 {'gersId': '65705180-e413-4fc9-89f7-0e478f4bfb38', 'version': 2, 'outline': [[-114.6255346, 32.7249234], [-114.6255333, 32.7250491], [-114.6256409, 32.7250499], [-114.6256415, 32.7249841], [-114.6256108, 32.7249838], [-114.6256114, 32.724924], [-114.6255346, 32.7249234]]},
 {'gersId': '877bd900-a98d-4f3e-99d9-476c30dfd7ca', 'version': 2, 'outline': [[-114.6254977, 32.7249038], [-114.6256395, 32.724902], [-114.625638, 32.7248178], [-114.6255611, 32.7248188], [-114.6255614, 32.7248353], [-114.6254966, 32.7248361], [-114.6254977, 32.7249038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000d6146c208a85cc0758d3b4aca5c4040c683d2bc08a85cc0433fae68ce5c40408f2221800aa85cc0ea3b646fce5c40404e61a5820aa85cc05ccf6b47cc5c40409081e1010aa85cc09d90e744cc5c40404ec065040aa85cc0f20a444fca5c40400d6146c208a85cc0758d3b4aca5c4040",-114.62559542,32.72498572)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Each building: L-plan = rear block + front side wings, recessed porch
    # under the full-width second story; intersecting major/minor hips.
    def apt(a0,a1,b0,b1):
        rec0,rec1=a0+(a1-a0)*0.34,a0+(a1-a0)*0.66  # porch recess
        s.walls(a0,a1,b0,b1-2.3,0,5.6)             # rear/main block
        s.walls(a0,rec0,b1-2.3,b1,0,5.6)           # front wing L
        s.walls(rec1,a1,b1-2.3,b1,0,5.6)           # front wing R
        s.walls(rec0,rec1,b1-2.3,b1,2.95,5.6)      # 2nd story over recess
        s.roof_hip(a0,a1,b0,b1,5.6,7.4,inset=min(a1-a0,b1-b0)*0.42,over=0.32)
        s.roof_hip(rec0-1.6,rec1+1.6,b1-4.6,b1,5.55,6.7,inset=1.7,over=0.25)  # minor intersecting hip
        for t in (0.16,0.84):  # ground windows on front wings
            s.win(((a0,b1),(a1,b1)),t,1.1,0.9,2.6,'rect')
        for t in (0.16,0.38,0.62,0.84):  # banded upper windows
            s.win(((a0,b1),(a1,b1)),t,1.15,3.5,5.2,'rect')
        s.win(((rec0,b1-2.3),(rec1,b1-2.3)),0.5,1.2,0.15,2.7,'arch')  # recessed entry
        s.win(((rec0,b1-2.3),(rec1,b1-2.3)),0.18,0.8,0.9,2.6,'rect')
        s.column(rec0+0.25,b1-0.25,0,2.95,0.11); s.column(rec1-0.25,b1-0.25,0,2.95,0.11)
        s.box(rec0,rec1,b1-0.35,b1,2.72,2.95,mat='trim')  # porch beam
        for t in (0.3,0.7):
            s.win(((a0,b0),(a0,b1)),t,1.0,3.6,5.2,'rect')
            s.win(((a1,b1),(a1,b0)),t,1.0,3.6,5.2,'rect')
            s.win(((a1,b0),(a0,b0)),t,1.0,3.6,5.2,'rect')
        s.band(a0,a1,b0,b1,2.95,3.2,mat='trim',off=0.07)  # story molding
        s.box((a0+a1)/2-1.7,(a0+a1)/2+1.7,b1-2.5,b1-1.5,6.05,6.32,mat='roof')  # eyebrow ventilator
        s.box((a0+a1)/2-1.7,(a0+a1)/2+1.7,b1-1.62,b1-1.5,5.9,6.32,mat='trim')
    apt(-6.42,5.77,-5.45,3.69)    # north building, documented ~40x30 ft
    apt(-18.30,-9.27,-9.10,3.75)  # south building, footprint-rooted
    s.rail(((U0+1.0,3.74),(U0+3.4,3.74)),3.2,4.0,n=7)  # balustrade segment
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.4m from nomination form, story count and photo proportion; Overture height 5.229555130004883 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
