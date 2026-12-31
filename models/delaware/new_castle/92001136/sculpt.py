#!/usr/bin/env python3
"""Thomas, David W., House (326 Thomas Landing Rd., Appoquinimink Hundred).
Evidence: Built about 1820, 'two-story, three-bay, gable-roofed brick building with an interior brick chimney pile in either gable end. A contemporary kitchen wing abuts the eastern gable end. A twentieth-century laundry room was added against the eastern wall of the kitchen wing'; 32' x 19' hall-parlor, walls clad in modern aluminum siding with ornamental shutters over Flemish/common bond, north front 3-bay with central door, rear 3 sash each floor, two attic windows in each gable; two-story kitchen wing ~2 ft lower (2 sash front ground, 1 above; rear door+window), one-story laundry wing with south door (Sec.7 + cont. p.2). Photo p.1 looking southwest: white siding, dark shutters, stepped-down east wings, tall kitchen chimney. Icehouse contributing but separate, not modelled.
MATCH: Top candidate name 'David W. Thomas House', score 50.6, dist 5.6 m, 143.5 m2. Frame u=7.3deg: main u-9.87..-0.42 x v-1.52..4.85 (9.45x6.37 m vs text 9.75x5.79 m), kitchen u-0.42..5.03 extending rearward to v-4.6, laundry u5.03..10.19 x v-1.16..4.85; front (north, +v) flush. Identity confident.
Frame u at 7.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001136"; NAME="Thomas, David W., House"; GERS="b15cb091-be19-4744-9e05-d8cf38c99da9"
ANG=7.3; EAVE=6.0; TOTAL=9.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.28, 0.29, 0.31, 1]; ACCENT=[0.12, 0.13, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-75.62709934444445, 39.445887)
FOOTPRINTS=[
 {'gersId': 'b15cb091-be19-4744-9e05-d8cf38c99da9', 'version': 2, 'outline': [[-75.6272204, 39.4459192], [-75.6272109, 39.4458621], [-75.6271019, 39.4458729], [-75.6270973, 39.4458453], [-75.6270345, 39.4458515], [-75.6270396, 39.4458824], [-75.6269801, 39.4458883], [-75.626989, 39.4459421], [-75.6272204, 39.4459192]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000009458086124e852c049545ee113b9434076cc2f3924e852c05003610212b943409bf0017022e852c01ad6f95c12b943403cbab65c22e852c0a449737511b94340adbd4f5521e852c0b0af75a911b9434001d3b36a21e852c056eeaaac12b943408a2f247120e852c0a31529de12b94340e97c789620e852c06db477a114b943409458086124e852c049545ee113b94340",-75.62709934444445,39.445887)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.87,-0.42,-1.52,4.85,0,6.0)  # main block
    s.roof_gable(-9.87,-0.42,-1.52,4.85,6.0,8.4,axis="u",over=0.35)
    s.walls(-0.42,5.03,-4.6,4.85,0,5.4)  # two-story kitchen wing, ~2 ft lower
    s.roof_gable(-0.42,5.03,-4.6,4.85,5.4,7.6,axis="u",over=0.3)
    s.walls(5.03,10.19,-1.16,4.85,0,2.9)  # one-story laundry wing
    s.roof_gable(5.03,10.19,-1.16,4.85,2.9,4.7,axis="u",over=0.3)
    s.chimney(-9.3,1.66,6.0,9.3,w=0.9); s.chimney(-1.0,1.66,6.0,9.3,w=0.9)
    s.chimney(4.5,0.12,5.4,8.5,w=0.85)  # kitchen east chimney

def openings(s):
    F=((-9.87,4.85),(-0.42,4.85)); R=((-0.42,-1.52),(-9.87,-1.52))
    for t in (0.18,0.82): s.win(F,t,0.95,1.0,2.9)
    for t in (0.18,0.5,0.82): s.win(F,t,0.95,3.9,5.65); s.win(R,t,0.95,1.0,2.9); s.win(R,t,0.95,3.9,5.65)
    s.win(F,0.5,1.1,0.15,2.75,"door")
    Wg=((-9.87,4.85),(-9.87,-1.52))
    for t in (0.3,0.7): s.win(Wg,t,0.7,6.6,7.5)  # two attic windows, west gable
    Kf=((-0.42,4.85),(5.03,4.85)); Kr=((5.03,-4.6),(-0.42,-4.6))
    for t in (0.28,0.72): s.win(Kf,t,0.9,0.95,2.7)
    s.win(Kf,0.5,0.9,3.7,5.1)  # kitchen front: 2 ground, 1 above (text)
    s.win(Kr,0.3,1.0,0.15,2.5,"door"); s.win(Kr,0.72,0.9,0.95,2.7)
    s.win(((5.03,4.85),(10.19,4.85)),0.5,0.95,0.95,2.5)
    s.win(((10.19,-1.16),(5.03,-1.16)),0.5,1.0,0.15,2.4,"door")  # laundry south door
    s.win(((10.19,4.85),(10.19,-1.16)),0.5,0.9,0.95,2.5)

def refine(s):
    # ornamental dark shutters flanking main front windows (Photo p.1)
    for u in (-8.17,-2.12):
        for h0,h1 in ((1.0,2.9),(3.9,5.65)):
            s.box(u-0.85,u-0.52,4.85,4.94,h0,h1,mat='accent'); s.box(u+0.52,u+0.85,4.85,4.94,h0,h1,mat='accent')
    s.roof_shed_v(-6.1,-4.2,4.85,5.85,3.25,2.95,over=0.12)  # small entry hood
    s.steps(((-9.87,4.85),(-0.42,4.85)),0.5,w=1.7,top=0.45,n=3)  # brick steps
    s.band(-9.87,-0.42,-1.52,4.85,5.72,6.0,mat='trim',off=0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0 m, ridge 8.4 m, chimney tops 9.3 m; kitchen eave 5.4 m (~2 ft lower per text), laundry eave 2.9 m, from Photo p.1. Overture height 3.94 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
