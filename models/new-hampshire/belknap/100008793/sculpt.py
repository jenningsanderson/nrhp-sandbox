#!/usr/bin/env python3
"""Gilman, Dudley, Homestead (100008793), 60 Mile Hill Rd., Belmont, NH.
Evidence: Not digitized at NPS (placeholder PNG). Web evidence (NH DHR via targetednews/linpub): built 1780s/c.1785 by Dudley Gilman, 2.5-story clapboarded farmhouse with ell, two rooms deep, center chimney, central stair hall, parlors either side front, long rear kitchen with cooking hearth; c.1800 barn separate contributing building (not modelled here). Fenestration inferred 5-bay Georgian/Federal farmhouse rhythm, flagged.
MATCH: Assumptive polygon-overlap: both candidates inside NRHP polygon (score30, dist274/307m to locator point). Chose 6e618755 342.4m2 L/long outline = house+ell; rejected 8986c3f1 186.5m2 plain rectangle as the c.1800 barn. identity_held.
Frame: u at -78 deg from east, explicit dimensions rooted in Overture footprint
6e618755-29ee-4e47-9f3c-bdc4d0b64c6a v4 area 342.4 m2 score 30.0 dist 274.1 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100008793"; NAME="Gilman, Dudley, Homestead"; GERS="6e618755-29ee-4e47-9f3c-bdc4d0b64c6a"
ANG=-78; EAVE=5.6; TOTAL=8.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"  # brick chimneys/door; glass uses roof mat
ANCHOR=(-71.472081650,43.507454640)
FOOTPRINTS=[{'gersId': '6e618755-29ee-4e47-9f3c-bdc4d0b64c6a', 'version': 4, 'outline': [[-71.472128, 43.5074865], [-71.4721046, 43.5074335], [-71.4721766, 43.5074168], [-71.4721248, 43.5072995], [-71.4719716, 43.5073351], [-71.4720023, 43.5074048], [-71.4719766, 43.5074108], [-71.4720786, 43.5076419], [-71.4721555, 43.507624], [-71.4720979, 43.5074935], [-71.472128, 43.5074865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a8e15b5837de51c0ac545051f5c04540a25236f636de51c089b2b794f3c04540efbb332438de51c072b8a008f3c045405be8ef4a37de51c07ae3a430efc0454003a95ec834de51c0734e475bf0c04540c188224935de51c0aeeaf6a3f2c045408c5e57dd34de51c090d14bd6f2c045400e09298936de51c0274ae768fac0454019c8b3cb37de51c01555bfd2f9c04540a8401cda36de51c05fb7088cf5c04540a8e15b5837de51c0ac545051f5c04540",-71.472081650,43.507454640)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: main house is the near-square east block (two rooms deep);
    # ell is the long narrow west strip -- ell no longer wider/longer in bulk.
    s.walls(3.0,15.5,-7.0,5.5,0,5.6)
    s.roof_gable(3.0,15.5,-7.0,5.5,5.6,8.6,axis='v',over=0.28)
    s.walls(-19.5,3.0,-1.0,5.0,0,3.8)
    s.roof_gable(-19.5,3.0,-1.0,5.0,3.8,6.0,axis='u',over=0.25)
    # 5-bay main front (south): 2 windows / door / 2 windows, both floors
    for u in (4.8,7.0,11.5,13.7):
        s.win(((3.0,-7.0),(15.5,-7.0)),(u-3.0)/12.5,0.9,0.9,2.6,mat='roof')
        s.win(((3.0,-7.0),(15.5,-7.0)),(u-3.0)/12.5,0.9,3.4,5.1,mat='roof')
    s.win(((3.0,-7.0),(15.5,-7.0)),0.5,1.15,0.15,2.45,'door')
    for u in (5.5,9.25,13.0): s.win(((15.5,5.5),(3.0,5.5)),(15.5-u)/12.5,0.9,0.9,2.6,mat='roof')
    for v in (-3.5,1.5):
        s.win(((15.5,-7.0),(15.5,5.5)),(v+7.0)/12.5,0.9,0.9,2.6,mat='roof')
        s.win(((15.5,-7.0),(15.5,5.5)),(v+7.0)/12.5,0.9,3.4,5.1,mat='roof')
    s.win(((15.5,-7.0),(15.5,5.5)),0.5,0.8,6.2,7.6,mat='roof')  # gable light
    # ell: lower, narrower, regular sash + side door (differentiated from main)
    for u in (-16.5,-12.0,-7.5,-3.0):
        s.win(((-19.5,-1.0),(3.0,-1.0)),(u+19.5)/22.5,0.85,0.85,2.4,mat='roof')
        s.win(((3.0,5.0),(-19.5,5.0)),(3.0-u)/22.5,0.85,0.85,2.4,mat='roof')
    s.win(((-19.5,-1.0),(3.0,-1.0)),(0.5+19.5)/22.5,0.95,0.15,2.3,'door')
    s.win(((-19.5,5.0),(-19.5,-1.0)),0.5,0.8,2.9,4.2,mat='roof')
    # brick center chimney (main) + smaller brick ell chimney
    s.chimney(9.25,-0.75,7.2,9.4,w=1.15,mat='accent')
    s.chimney(-9.0,2.0,5.0,6.7,w=0.8,mat='accent')
    s.band(3.0,15.5,-7.0,5.5,0,0.5,mat='trim',off=0.05)  # stone foundation, main
    s.band(-19.5,3.0,-1.0,5.0,0,0.4,mat='trim',off=0.05)
    # entry surround: pilasters + entablature over main door
    for u in (8.35,10.15): s.box(u-0.14,u+0.14,-7.22,-7.0,0.15,2.95,mat='trim')
    s.box(8.1,10.4,-7.25,-7.0,2.95,3.25,mat='trim')
    s.steps(((3.0,-7.0),(15.5,-7.0)),0.5,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form/photo proportion (Overture height 3.1076102256774902 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
