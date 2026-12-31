#!/usr/bin/env python3
"""Windmill Cottage (73000051), East Greenwich, Kent County, RI.
Evidence: c.1800 house 2.5 storeys gable-roofed, low stone foundation, timber frame clapboarded, five-room centre-chimney plan; early SE kitchen ell, slight gabled western projection, c.1870 rear extension embracing windmill.
Evidence: North entrance front: four irregular openings/floor, door between two eastern and one western windows, fluted Ionic pilasters/entablature, untrimmed windows with slim board hoods on first floor, dark shutters in photo.
Evidence: Windmill c.1790 moved 1870 to SW corner: four storeys, octagonal tapering, painted shingles, bee-hive/bonnet shingled roof, moulded-pediment windows, frieze board with curved brackets below projecting cornice. Photo from north viewed.
Match: Chosen ff9481e0 score 64.4 dist 0.6m area 282.1m2 name-sim 1.00 'Windmill Cottage' (>=34); outline octagon+house+ell matches composite form. Identity: certain.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000051"; NAME="Windmill Cottage"; GERS="ff9481e0-640d-40c9-b955-1992b02b566e"
ANG=3; EAVE=6.3; TOTAL=13.8
WALL=[0.93, 0.91, 0.86]; ROOF=[0.3, 0.28, 0.26]; ACCENT=[0.13, 0.13, 0.14]; TEXTURE="clapboard"
ANCHOR=(-71.45591243125, 41.6636051375)
FOOTPRINTS=[
 {'gersId': 'ff9481e0-640d-40c9-b955-1992b02b566e', 'version': 2, 'outline': [[-71.4559672, 41.6636394], [-71.4559898, 41.6636383], [-71.4560111, 41.6636202], [-71.4560087, 41.6635966], [-71.4559851, 41.6635798], [-71.4559284, 41.6635824], [-71.4559177, 41.6634497], [-71.4558212, 41.6634541], [-71.4558297, 41.6635584], [-71.4558062, 41.6635595], [-71.455812, 41.6636312], [-71.4558359, 41.6636301], [-71.4558418, 41.6637021], [-71.4559382, 41.6636977], [-71.4559362, 41.6636721], [-71.4559697, 41.6636706], [-71.4559672, 41.6636394]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000001e030d912edd51c025abc722f2d44440d093d7ef2edd51c0c06f8d19f2d444403b472e492fdd51c084fbb781f1d44440414c1d3f2fdd51c04f5ebfbbf0d44440a7fd20dc2edd51c0a3a4d12ef0d4444054d44fee2ddd51c0c119a144f0d44440b9ca6ec12ddd51c0400576ebebd44440b4b4ae2c2cdd51c0d5f25e10ecd44440e98255502cdd51c0387e4d7befd444401994c4ed2bdd51c09db98784efd44440f54718062cdd51c0784dfeddf1d44440efb5566a2cdd51c01312c4d4f1d4444096c915832cdd51c0ade4be30f4d44440d17f6a172edd51c018f7d50bf4d444400004070f2edd51c042621635f3d44440e25d899b2edd51c08a288128f3d444401e030d912edd51c025abc722f2d44440",-71.45591243125,41.6636051375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-1.6,6.4,-5.5,10.4,0,6.3); s.roof_gable(-1.6,6.4,2.4,10.4,6.3,9.2,axis="u")
    s.roof_gable(-1.6,6.4,-5.5,2.4,5.6,7.8,axis="u")
    s.walls(6.4,8.6,-5.5,2.4,0,5.0); s.roof_gable(6.4,8.6,-5.5,2.4,5.0,6.6,axis="v")
    s.walls(-1.3,6.7,-17.1,-5.5,0,4.6); s.roof_gable(-1.3,6.7,-17.1,-5.5,4.6,6.8,axis="v")
    s.cyl(-4.4,0.7,3.7,0,4.0,seg=8); s.cyl(-4.4,0.7,3.35,4.0,8.0,seg=8); s.cyl(-4.4,0.7,3.0,8.0,11.5,seg=8)
    s.cone(-4.4,0.7,3.45,11.5,13.0,seg=8); s.cone(-4.4,0.7,2.2,12.8,13.8,seg=8)
    # stage-2 identity/openings
    for u in (-0.2,2.0,5.2):
        s.win(((-1.6,10.4),(6.4,10.4)),(u+1.6)/8.0,1.0,1.0,3.1); s.win(((-1.6,10.4),(6.4,10.4)),(u+1.6)/8.0,1.0,3.9,5.9)
        for du in (-0.85,0.85): s.box(u+du-0.24,u+du+0.24,10.38,10.52,1.0,3.1,mat="accent")
    s.win(((-1.6,10.4),(6.4,10.4)),(3.6+1.6)/8.0,1.15,0.1,3.0,"door")
    s.box(2.85,4.35,10.35,10.6,3.0,3.35,mat="trim")
    for v in (-2.0,1.5,6.0):
        s.win(((8.6,-5.5),(8.6,2.4)),(v+5.5)/7.9,0.9,1.0,3.0)
    for u in (0.5,3.0,5.5):
        s.win(((6.7,-17.1),(-1.3,-17.1)),(6.7-u)/8.0,0.9,1.0,3.0); s.win(((6.7,-17.1),(-1.3,-17.1)),(6.7-u)/8.0,0.9,3.4,4.4)
    for h0 in (1.2,4.2,7.2,9.6):
        s.win(((-7.6,3.2),(-1.2,3.2)),0.5,0.95,h0,h0+1.8)
        s.win(((-8.1,-1.5),(-8.1,2.9)),0.5,0.95,h0,h0+1.8)
    s.chimney(1.2,6.4,7.5,10.2,w=1.0,mat="wall")
    # stage-3 materials/refinement
    s.band(-1.6,6.4,-5.5,10.4,6.05,6.32,mat="trim",off=0.08)
    s.band(-1.6,6.4,-5.5,10.4,0,0.4,mat="accent",off=0.06)
    s.cyl(-4.4,0.7,3.25,11.15,11.55,mat="trim",seg=8)
    s.brackets(((-7.4,3.4),(-1.4,3.4)),11.15,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'House eave 6.3m ridge 9.2m (2.5 storeys); windmill 11.5m to cornice, bonnet total 13.8m (4 storeys, photo); Overture height 5.37m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()
