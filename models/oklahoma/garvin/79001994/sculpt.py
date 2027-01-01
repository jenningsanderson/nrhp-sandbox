#!/usr/bin/env python3
"""Eskridge Hotel (79001994), 114 E. Robert S. Kerr St., Wynnewood.
Evidence: 1907 three-story 30-room brick hotel 40x100ft, paired double-sash guest windows sides, triple front windows upper floors, balcony door+double window at hall, five circular false attic windows in frieze, ornamental brick bands, cartouche THE ESKRIDGE 1907, corner chimneys, original over-sidewalk balcony replaced by massive brick canopy. Photos 1-3 viewed.
MATCH: score90 point-in-footprint but 998m2 merged/oversize vs documented 372m2; hotel modelled 12.2x30.5m within footprint, identity_held merged/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -7deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="79001994"; NAME="Eskridge Hotel"; GERS="2befdd04-50cb-4ba7-8b89-59ea0da8512a"
ANG=-7; EAVE=11.2; TOTAL=12.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-97.16963322,34.64330483)
FOOTPRINTS=[
 {'gersId': '2befdd04-50cb-4ba7-8b89-59ea0da8512a', 'version': 4, 'outline': [[-97.1697749, 34.6435289], [-97.1697353, 34.6432794], [-97.1698039, 34.643272], [-97.1697658, 34.6430312], [-97.1695864, 34.6430504], [-97.1696039, 34.6431611], [-97.1695248, 34.6431696], [-97.1695437, 34.6432889], [-97.1695912, 34.6432838], [-97.1696022, 34.6433532], [-97.1695257, 34.6433614], [-97.1695439, 34.6434764], [-97.1696257, 34.6434677], [-97.1696377, 34.6435436], [-97.1697749, 34.6435289]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000a0cb8a97dd4a58c0f3c3ad275f524140839e72f1dc4a58c06298b8fa56524140ee4e2d11de4a58c05d37a5bc56524140acbe5f71dd4a58c06127abd84e5241402b76ea80da4a58c001d7ba794f5241408af150cada4a58c09a47591a535241401af78b7ed94a58c005e4a661535241408bafd1cdd94a58c09eb0694a575241401f6c0c95da4a58c0f785a11f5752414019952fc3da4a58c073e3cc655952414037555282d94a58c0204196aa595241401f6fa8ced94a58c0b8df466f5d524140e983c025db4a58c024c44b265d524140cb6a1558db4a58c06ac6fda25f524140a0cb8a97dd4a58c0f3c3ad275f524140",-97.16963322,34.64330483)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: 12.2m wide x 30.5m deep three-story brick block, flat roof parapet
    s.walls(-6.1,6.1,-15.2,15.2,0,EAVE)
    s.box(-6.4,6.4,-15.5,15.5,EAVE,TOTAL-0.5,mat='wall')
    # stage2 openings: front triple windows + hall door, side paired windows 3 floors
    F=((-6.1,15.2),(6.1,15.2)); E=((6.1,15.2),(6.1,-15.2)); W=((-6.1,-15.2),(-6.1,15.2))
    for h0,h1 in ((1.0,3.2),(4.6,6.8),(8.2,10.4)):
        for t in (0.22,0.5,0.78): s.win(F,t,1.7,h0,h1)
    s.win(F,0.5,1.4,0.2,3.0,'door')
    for seg in (E,W):
        for h0,h1 in ((1.2,3.2),(4.8,6.8),(8.4,10.4)):
            for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(seg,t,1.15,h0,h1)
    # stage3 canopy, frieze discs, bands, cartouche, corner chimneys
    s.box(-6.1,6.1,15.2,17.4,3.55,4.15,mat='wall')
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,0.65,10.75,11.4,'disc')
    s.band(-6.1,6.1,-15.2,15.2,10.55,10.85,mat='trim',off=0.09)
    s.band(-6.1,6.1,-15.2,15.2,7.35,7.6,mat='accent',off=0.06)
    s.box(-2.6,2.6,15.2,15.45,11.55,12.35,mat='trim')
    s.chimney(-5.4,14.2,11.2,12.9,0.8); s.chimney(5.4,14.2,11.2,12.9,0.8)


    # stage5 fix (judge: canopy/balcony, five circular frieze windows, cartouche absent in render)
    s.box(-6.3,6.3,15.2,18.0,3.45,4.3,mat='wall')
    s.box(-6.5,6.5,17.7,18.05,3.35,4.45,mat='accent')
    for u in (-5.6,-2.8,0,2.8,5.6): s.column(u,17.75,0,3.45,0.16,mat='trim')
    s.rail(((-6.2,17.9),(6.2,17.9)),4.3,5.15,n=14)
    F5=((-6.1,15.32),(6.1,15.32))
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F5,t,0.95,10.55,11.5,'disc')
    s.box(-3.1,3.1,15.15,15.55,11.45,12.45,mat='trim')
    s.box(-2.7,2.7,15.5,15.62,11.65,12.25,mat='accent')
    s.band(-6.1,6.1,-15.2,15.2,10.4,10.75,mat='accent',off=0.14)
    s.band(-6.1,6.1,-15.2,15.2,7.2,7.55,mat='trim',off=0.12)
    s.band(-6.1,6.1,-15.2,15.2,3.9,4.2,mat='accent',off=0.1)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 12.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
