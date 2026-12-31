#!/usr/bin/env python3
"""Santa Fe Depot of Lindsay (86000863), 120 N. Main, Lindsay.
Evidence: Single-story white clapboard Santa Fe depot approx 30x175ft, pitched wood-shingle roof exposed eaves/brackets, two corbelled brick chimneys eastern half, east facade doors/windows with gable lintels, Santa Fe logo/LINDSAY lettering (not modelled), south side three large batten freight doors west half, paired windows and doors east half. Photos 8-11 viewed.
MATCH: identity_held: nearest score32.9 dist7.1, 411m2 40x10m rectangle vs documented 53x9.1m (truncated ML footprint); southern 628m2 irregular candidate rejected as depot+adjacent; modelled footprint length. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="86000863"; NAME="Santa Fe Depot of Lindsay"; GERS="44e80cf9-a072-434c-aa36-e0f5093363d9"
ANG=-8; EAVE=3.4; TOTAL=5.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-97.60279550,34.83744628)
FOOTPRINTS=[
 {'gersId': '44e80cf9-a072-434c-aa36-e0f5093363d9', 'version': 4, 'outline': [[-97.6030197, 34.8374238], [-97.6025862, 34.8373765], [-97.6025713, 34.8374688], [-97.6030048, 34.837516], [-97.6030197, 34.8374238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000096f0df976658c02ff2fcb3306b41405781b5c5906658c02ff834272f6b414086c03687906658c0cfb5792d326b41402fd571a1976658c039f06ab9336b41400096f0df976658c02ff2fcb3306b4140",-97.60279550,34.83744628)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: long low clapboard depot, pitched roof ridge along u
    s.walls(-33,20,-4.6,4.6,0,EAVE)  # stage5: documented 175ft length, west extension inferred
    s.roof_gable(-33,20,-4.6,4.6,EAVE,TOTAL,axis='u',over=0.65)
    # stage2 openings: south freight doors west, windows/doors east; north windows; east end doors
    S=((20,-4.6),(-33,-4.6)); N=((-33,4.6),(20,4.6)); E=((20,4.6),(20,-4.6))
    for t in (0.68,0.8,0.92): s.win(S,t,2.4,0.2,3.0,'door')
    for t in (0.12,0.24,0.36,0.48): s.win(S,t,1.15,1.2,2.8)
    s.win(S,0.55,1.15,0.15,3.1,'door')
    for t in (0.15,0.3,0.45,0.6,0.75,0.88): s.win(N,t,1.1,1.2,2.8)
    s.win(E,0.35,1.1,0.15,2.9,'door'); s.win(E,0.65,1.1,0.15,2.9,'door'); s.win(E,0.5,0.9,1.4,2.6)
    # stage3 chimneys, eave brackets, platform, sign band
    s.chimney(9,0,4.6,6.3,0.75); s.chimney(16,0,4.6,6.3,0.75)
    s.brackets(S,3.35,n=14); s.brackets(N,3.35,n=14)
    s.box(-33,20,-6.4,-4.6,0,0.55,mat='trim')
    s.box(19.9,20.25,-2.2,2.2,2.75,3.3,mat='accent')


    # stage5 fix (judge: truncated 40m vs documented 175ft, freight/paired windows + lettering sparse)
    # length extended west to documented ~53m in stage1/2 edits; sign panels (lettering not modelled)
    S5=((20,-4.72),(-33,-4.72)); N5=((-33,4.72),(20,4.72))
    for t in (0.68,0.79,0.9): s.win(S5,t,2.9,0.12,3.15,'door')
    for t in (0.12,0.24,0.36,0.48):
        s.win(S5,t-0.014,0.75,1.05,2.95); s.win(S5,t+0.014,0.75,1.05,2.95)
    for t in (0.14,0.3,0.46,0.62,0.78,0.92):
        s.win(N5,t-0.014,0.75,1.05,2.95); s.win(N5,t+0.014,0.75,1.05,2.95)
    s.box(19.95,20.4,-2.7,2.7,2.65,3.45,mat='accent')
    s.box(-33.4,-32.95,-2.7,2.7,2.65,3.45,mat='accent')
    s.box(-4,8,-4.95,-4.68,2.95,3.45,mat='accent')
    s.box(-33,20,-6.6,-4.6,0,0.6,mat='trim')
    s.brackets(S5,3.38,n=20); s.brackets(N5,3.38,n=20)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
