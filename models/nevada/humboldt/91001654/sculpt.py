#!/usr/bin/env python3
"""Winnemucca Grammar School (522 Lay St., Winnemucca).
Evidence: Winnemucca Grammar School (1927), 522 Lay St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1990, Lay St facing S/SW/SE). Nearly square red-brick building, central two-story core within larger one-story mass, flat built-up roofs, white cast-stone ornament, symmetrical primary facade, canopied entry in protruding two-story three-bay central mass, recessed center bay large library windows above doorway, double horizontal cornice bands with rectilinear ornament, shallow crenelations, square-within-square plan classrooms around auditorium/gym core, sign panel over entry (lettering not modelled). Portable classrooms and replacement high-school structure NOT modelled.
MATCH: Chosen 274c444f (1,942 m2, 7.4 m, score 62.6, margin 4.8) over overlapping 4442d686 (1,515 m2, 12.2 m) - duplicate/overlapping footprint variants flagged, larger nearer chosen; rejected Portable 1/2/3 by name. Outline extents ~62x62 m frame, oversize/merged flagged; model square massing within extents. Anchor unverified.
Frame u at 45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001654"; NAME="Winnemucca Grammar School"; GERS="274c444f-4a4d-4b7a-9d4b-b70a987c4b6b"
ANG=45; EAVE=5.2; TOTAL=10.1
WALL=[0.56, 0.33, 0.26, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-117.73451697894737, 40.970173626315784)
FOOTPRINTS=[
 {'gersId': '274c444f-4a4d-4b7a-9d4b-b70a987c4b6b', 'version': 2, 'outline': [[-117.7343311, 40.970251], [-117.7343602, 40.9702717], [-117.7343892, 40.9702924], [-117.7344141, 40.9702725], [-117.7344499, 40.9702979], [-117.7344581, 40.9702914], [-117.7346171, 40.9704044], [-117.7347598, 40.9702899], [-117.7349111, 40.9701686], [-117.7349284, 40.9701548], [-117.734837, 40.9700898], [-117.7347541, 40.9700309], [-117.7345684, 40.9698988], [-117.7344946, 40.9698463], [-117.734326, 40.9699815], [-117.7341833, 40.9700959], [-117.7343462, 40.9702117], [-117.734338, 40.9702183], [-117.734356, 40.9702311], [-117.7343311, 40.970251]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000e3bbde47ff6e5dc0a5f44c2f317c4440fa9eecc1ff6e5dc0feddf1dc317c444047228f3b006f5dc057c7968a327c4440294effa3006f5dc0a5daa7e3317c44403b43273a016f5dc051f0b9b8327c444011f28b5c016f5dc0874b3382327c444045e570f7036f5dc07ff21c36367c444098daf74d066f5dc0ce119e75327c4440eafd90c8086f5dc0954d147c2e7c4440b4b92011096f5dc05a0751082e7c444002b9c491076f5dc072970ee72b7c444086860f36066f5dc002cef7f8297c444034ab2d2b036f5dc0ff36d5a4257c4440ac85a3f5016f5dc0c4526eec237c44408fa67a32ff6e5dc0ce1c925a287c44403db1f3dbfc6e5dc0e93d3a1a2c7c4440483c3487ff6e5dc029d9a0e52f7c4440718dcf64ff6e5dc0883dfe1c307c4440c5e74eb0ff6e5dc0f3075e88307c4440e3bbde47ff6e5dc0a5f44c2f317c4440",-117.73451697894737,40.970173626315784)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-24,24,-24,24,0,0.7,mat='trim')
    s.walls(-23,23,-23,23,0.7,5.2)  # one-story outer mass, nearly square
    s.box(-23.4,23.4,-23.4,23.4,5.2,5.6,mat='roof')
    s.walls(-11,11,-11,23,0.7,9.2)  # two-story central core to facade
    s.box(-11.4,11.4,-11.4,23.4,9.2,9.6,mat='roof')
    s.walls(-5.5,5.5,23,26.2,0.7,6.4,sides='NES')  # projecting three-bay entry
    s.walls(-5.5,5.5,23,24.2,6.4,9.2,sides='NES')  # library bay above entry
    W((-5.5,26.2),(5.5,26.2),[0.5],2.8,0.75,4.4,'door'); W((-5.5,26.2),(5.5,26.2),[0.16,0.84],1.6,1.5,4.4)
    W((-5.5,24.2),(5.5,24.2),[0.2,0.5,0.8],1.9,6.7,8.8)  # library windows in projecting bay
    W((-11,23),(11,23),[0.18,0.5,0.82],2.4,6.0,8.7)  # library windows
    W((-23,23),(23,23),[0.07,0.16,0.25,0.75,0.84,0.93],2.3,1.35,4.75)
    W((-23,23),(-23,-23),[0.12,0.27,0.42,0.58,0.73,0.88],2.3,1.35,4.75); W((23,-23),(23,23),[0.12,0.27,0.42,0.58,0.73,0.88],2.3,1.35,4.75)
    W((23,-23),(-23,-23),[0.12,0.27,0.42,0.58,0.73,0.88],2.3,1.35,4.75)
    W((-11,23),(-11,-11),[0.3,0.65],1.7,6.0,8.7); W((11,-11),(11,23),[0.3,0.65],1.7,6.0,8.7)
    s.band(-23,23,-23,23,4.55,5.2,mat='trim',off=0.1); s.band(-11,11,-11,23,8.55,9.2,mat='trim',off=0.1)  # double cornice bands
    for u in range(-22,23,4): s.box(u-0.7,u+0.7,22.9,23.35,5.6,6.05,mat='wall')  # crenelations front
    for u in range(-10,11,4): s.box(u-0.7,u+0.7,22.9,23.35,9.6,10.05,mat='wall')
    s.box(-7,7,26.2,29.2,4.6,4.95,mat='trim')  # entry canopy
    s.column(-6.2,28.6,0.7,4.6,0.18); s.column(6.2,28.6,0.7,4.6,0.18)
    s.box(-4.2,4.2,26.2,26.45,5.15,5.85,mat='trim')  # sign panel, lettering not modelled
    s.steps(((-5.5,26.2),(5.5,26.2)),0.5,w=3.6,top=0.7,n=4)
    # stage-5: cast-stone window surrounds read against brick (regular bays kept)
    s.band(-23,23,-23,23,1.15,1.4,mat='trim',off=0.07); s.band(-11,11,-11,23,5.85,6.1,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story eave 5.2, two-story core parapet 9.6 m from Photos 1-3 proportion; Overture height 5.1 m matches one-story mass.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
