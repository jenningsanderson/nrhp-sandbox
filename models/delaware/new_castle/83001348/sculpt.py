#!/usr/bin/env python3
"""Allen, Charles, House (855 Canoe Rd., Christina).
Evidence: Text pp.1-2: 'two story, three bay, single pile, gable-roofed dwelling'; east endwall 'two story, one bay frame addition with a shed-roofed facade porch'; rear 'one story, flat-roofed, stuccoed addition'; 'seven course common bond over rubble stone foundation...raised basement'; 'rebuilt interior chimney rises between the two attic windows on the east endwall'; facade/rear symmetrical 3-bay center door, rectangular transom, 6/6 second, 3/1 first; frame wing aluminum/asbestos siding, porch 'four square posts', jigsawn brackets. Photo p.1 facade+west gable+wing; p.2 caption page.
MATCH: Top candidate: exact Overture name 'Charles Allen House', score 46.9, dist 10.2 m, area 144.7 m2; footprint cleanly splits brick main (west), frame wing+porch (east/south), rear stucco addition (north).
Frame ANG=-5 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001348"; NAME='Allen, Charles, House'; GERS="42d88866-bb58-477c-aba1-0637dc92dec3"
ANG=-5; EAVE=6.4; TOTAL=9.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.677609175, 39.646162825)
FOOTPRINTS=[
 {'gersId': '42d88866-bb58-477c-aba1-0637dc92dec3', 'version': 2, 'outline': [[-75.677714, 39.6461962], [-75.6777174, 39.6461366], [-75.6776047, 39.6461304], [-75.677604, 39.6461053], [-75.6775352, 39.6461016], [-75.6775215, 39.6462192], [-75.6775853, 39.6462251], [-75.6775913, 39.6461882], [-75.677714, 39.6461962]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a5828aaa5feb52c055e69c8eb6d24340883bcdb85feb52c0d3dfa69ab4d243406b871ae05deb52c0c779a466b4d24340e2e82add5deb52c0daa21694b3d24340e27899bc5ceb52c057f20c75b3d243408f3523835ceb52c00d068d4fb7d2434006f0bb8e5deb52c05b2d0b81b7d243407763e6a75deb52c0d207814bb6d24340a5828aaa5feb52c055e69c8eb6d24340",-75.677609175,39.646162825)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5 material contrast (text p.1): brick facade/endwalls only;
    # stucco rear wall + both gables, pale frame east wing and stucco
    # rear addition in the pale 'trim' palette (baseColor set in main),
    # so they no longer share the brick wall texture.
    s.box(-9.4,1.4,-3.8,3.0,0,0.7,mat='roof')  # raised rubble-stone basement, dark stone
    s.walls(-9.2,1.2,-3.6,2.8,0.7,6.4,sides="SEW")  # brick main, single pile
    s.seg((-9.2,2.8),(1.2,2.8),0.7,6.4,mat='trim')  # stucco-covered rear wall
    s.roof_gable(-9.2,1.2,-3.6,2.8,6.4,9.4,axis="u",over=0.35,gable='trim')  # stuccoed gables
    s.walls(1.2,6.8,-3.4,2.8,0.4,5.3,mat='trim')  # lower 2-story pale frame east wing
    s.roof_gable(1.2,6.8,-3.4,2.8,5.3,7.2,axis="u",over=0.3,gable='trim')
    s.walls(1.4,6.8,2.8,6.9,0,3.1,mat='trim')  # 1-story flat-roofed stucco rear addition
    s.box(1.2,7.0,2.6,7.1,3.1,3.35,mat='roof')
def openings(s):
    for t in (0.2,0.8): s.win(((-9.2,-3.6),(1.2,-3.6)),t,1.0,1.3,3.3); s.win(((-9.2,-3.6),(1.2,-3.6)),t,0.95,4.1,5.9)
    s.win(((-9.2,-3.6),(1.2,-3.6)),0.5,1.15,0.7,3.2,"door"); s.win(((-9.2,-3.6),(1.2,-3.6)),0.5,0.95,4.1,5.9)
    for t in (0.2,0.5,0.8): s.win(((1.2,2.8),(-9.2,2.8)),t,0.95,1.4,3.3); s.win(((1.2,2.8),(-9.2,2.8)),t,0.95,4.1,5.9)
    s.win(((-9.2,2.8),(-9.2,-3.6)),0.78,0.95,1.4,3.3)  # single west endwall sash, northern end
    s.win(((1.2,-3.4),(6.8,-3.4)),0.35,0.95,1.0,2.9); s.win(((1.2,-3.4),(6.8,-3.4)),0.72,1.05,0.4,2.8,"door"); s.win(((1.2,-3.4),(6.8,-3.4)),0.5,0.95,3.7,5.0)
    s.win(((6.8,-3.4),(6.8,2.8)),0.5,0.9,3.7,5.0); s.win(((6.8,2.8),(6.8,6.9)),0.5,0.9,1.0,2.6)
    for t in (0.3,0.7): s.win(((1.4,6.9),(6.8,6.9)),t,0.95,1.0,2.6)
def refine(s):
    s.chimney(0.4,-0.4,8.4,9.8,0.85)  # rebuilt interior chimney at east end of main ridge (photo)
    s.box(1.0,7.0,-6.0,-3.2,3.15,3.4,mat='roof')  # shed porch roof, inside footprint south edge
    for u in (1.5,3.2,4.9,6.6): s.box(u-0.09,u+0.09,-5.99,-5.81,0.25,3.15,mat='trim')  # four square posts
    s.box(1.0,7.0,-6.2,-5.9,0,0.25,mat='trim')
    s.brackets(((1.2,-6.0),(6.8,-6.0)),3.15,n=6)
    s.steps(((-9.2,-3.6),(1.2,-3.6)),0.5,w=1.8,top=0.7,n=4)  # four concrete steps
    s.band(-9.2,1.2,-3.6,2.8,6.15,6.4,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story brick main block: eave 6.4 m, gable ridge 9.4 m from Photo p.1 proportions; Overture height 3.05 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light brick pattern + baseColorFactor=WALL so flat
    # renderers that ignore the wall texture still read brick main vs
    # pale frame/stucco 'trim' parts; trim -> pale siding/stucco tone
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=5)
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.90,0.87,0.79,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
