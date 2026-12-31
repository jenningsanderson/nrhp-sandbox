#!/usr/bin/env python3
"""Jackson, Benjamin Aborn, House (08000903), Barrington, Bristol County, RI.
Evidence: 2.5-story flank-gable neo-Georgian brick house 1910-13 (Norman M. Isham), 9-bay asymmetrical north facade, L-plan with lower servants wing at right angle on east end.
Evidence: Steep 12/12 slate roof, four north dormers with broken ogee pediments, six similar south dormers; offset lower gabled entrance bay, porte-cochere with balustrade/urns/flame finials; Palladian windows 2nd/3rd floor; 6/6 sash, marble sills/lintels; two chimneys on west end wall.
Evidence: South facade: two elliptical 2-story projecting bays flanking center entry, 5-bay porch clustered Ionic columns + balustrade + Palladian window, one-story loggia SE corner. Photos pp.1,3,5 viewed (north, porte-cochere detail, south).
Match: Chosen 069ee931 score 35.9 dist 4.1m area 165m2 L/notched outline converging with L-plan; margin over 97bdc040 (32.1, 7.9m, 120m2 rectangular west neighbour/split ML fragment) is small, identity flagged assumptive. Rejected 714c3eef etc. as distant neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="08000903"; NAME="Jackson, Benjamin Aborn, House"; GERS="069ee931-a28f-43d3-b63d-14d64fb18521"
ANG=-4; EAVE=7.4; TOTAL=11.2
WALL=[0.42, 0.24, 0.19]; ROOF=[0.24, 0.26, 0.3]; ACCENT=[0.13, 0.13, 0.15]; TEXTURE="brick"
ANCHOR=(-71.3323748, 41.72701269)
FOOTPRINTS=[
 {'gersId': '069ee931-a28f-43d3-b63d-14d64fb18521', 'version': 4, 'outline': [[-71.332349, 41.7270689], [-71.3325043, 41.7270574], [-71.3324957, 41.726992], [-71.3324134, 41.7269981], [-71.3324084, 41.7269604], [-71.332334, 41.7269659], [-71.3323357, 41.7269786], [-71.3322746, 41.7269831], [-71.3322852, 41.7270635], [-71.3323477, 41.727059], [-71.332349, 41.7270689]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ee76bd3445d551c027b8fd9710dd4440e1911dc047d551c04ba8853710dd4440e1630b9c47d551c0113ae8120edd44402370da4246d551c088e013460edd44409bbae12d46d551c059bed3090ddd44405456d3f544d551c053e7f6370ddd4440c5b2f4fc44d551c029f27fa20ddd4440a812affc43d551c0529f3fc80ddd444078bc242944d551c0c24eb16a10dd4440a799492f45d551c098a1f14410dd4440ee76bd3445d551c027b8fd9710dd4440",-71.3323748,41.72701269)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-11,3.5,-3,5.2,0,7.4); s.roof_gable(-11,3.5,-3,5.2,7.4,11.2,axis="u")
    s.walls(3.5,8.5,-2.7,6.0,0,6.0); s.roof_gable(3.5,8.5,-2.7,6.0,6.0,8.7,axis="v")
    # stage-5: north entrance cross-gable projecting through roof (ph-01/ph-03)
    s.walls(-3.0,0.6,2.6,5.55,0,7.4); s.roof_gable(-3.0,0.6,2.6,5.55,7.4,10.7,axis="v",over=0.18)
    s.cyl(-6.2,-3.1,1.7,0,7.0); s.cyl(0.6,-3.1,1.7,0,7.0)
    s.box(-4.6,2.6,-5.9,-3.4,0,0.5,mat="trim")
    # stage-2 identity/openings
    for u in (-10.0,-8.5,-7.0,-5.5,-4.0):  # stage-5: 9-bay north facade, 5 sash west of entrance bay
        s.win(((-11,5.2),(3.5,5.2)),(u+11)/14.5,0.9,1.1,3.1); s.win(((-11,5.2),(3.5,5.2)),(u+11)/14.5,0.9,4.3,6.5)
    for u in (1.0,2.0,3.0):  # 3 sash east of entrance bay = 9 positions total
        s.win(((-11,5.2),(3.5,5.2)),(u+11)/14.5,0.72,1.1,3.1); s.win(((-11,5.2),(3.5,5.2)),(u+11)/14.5,0.72,4.3,6.5)
    # Palladian window in cross-gable front, over porte-cochere (ph-03)
    s.win(((-3.0,5.55),(0.6,5.55)),0.5,1.15,5.0,8.7,"arch")
    for u in (-2.45,0.05): s.win(((-3.0,5.55),(0.6,5.55)),(u+3.0)/3.6,0.55,5.0,7.5)
    s.win(((-3.0,5.55),(0.6,5.55)),0.5,1.7,0.1,3.2,"door")
    for u in (-9.4,-6.9,-4.5,2.2): s.dormer(u,4.55,"N",7.55,w=1.15,h=1.6,depth=1.5)
    for u in (-9.9,-8.0,-6.1,-4.2,-0.4,1.9): s.dormer(u,-2.35,"S",7.55,w=1.1,h=1.55,depth=1.5)
    s.dormer(6.0,5.35,"N",6.15,w=1.05,h=1.4,depth=1.4)
    for v in (-1.6,3.6): s.chimney(-10.7,v,7.0,12.3,w=1.0,mat="wall")
    s.chimney(6.0,0.5,7.6,10.0,w=0.9,mat="wall"); s.chimney(-1.0,1.1,10.4,12.6,w=1.0,mat="wall")
    s.chimney(-6.6,1.1,10.4,12.6,w=1.0,mat="wall"); s.chimney(2.9,1.1,10.4,12.6,w=1.0,mat="wall")  # stage-5: 6 chimneys total
    for u in (-9.4,-2.8,2.6):
        s.win(((-11,-3),(3.5,-3)),(u+11)/14.5,1.05,1.1,3.2); s.win(((-11,-3),(3.5,-3)),(u+11)/14.5,1.05,4.3,6.6)
    s.win(((-11,-3),(3.5,-3)),(-2.8+11)/14.5,1.7,0.1,3.2,"door")
    for cx in (-6.2,0.6):  # stage-5: windows on both elliptical south bays
        s.win(((cx-1.0,-4.72),(cx+1.0,-4.72)),0.5,0.95,1.1,3.2); s.win(((cx-1.0,-4.72),(cx+1.0,-4.72)),0.5,0.95,4.3,6.6)
    # stage-5: SE one-storey loggia with arched openings + balustrade (ph-05)
    s.walls(4.4,8.3,-5.0,-2.7,0,3.3)
    for u in (5.2,6.35,7.5): s.win(((4.4,-5.0),(8.3,-5.0)),(u-4.4)/3.9,0.85,0.5,2.9,"arch")
    s.box(4.25,8.45,-5.15,-2.6,3.3,3.6,mat="trim"); s.rail(((4.4,-5.0),(8.3,-5.0)),3.6,4.4,n=11)
    for v in (-1.2,1.4,4.0):
        s.win(((8.5,-2.7),(8.5,6.0)),(v+2.7)/8.7,1.0,1.1,3.0); s.win(((8.5,-2.7),(8.5,6.0)),(v+2.7)/8.7,1.0,3.9,5.5)
    for x in (-4.3,-1.0,2.3): s.column(x,-5.6,0.5,3.9,r=0.17)
    s.box(-4.8,2.8,-6.0,-3.3,3.9,4.25,mat="trim"); s.rail(((-4.6,-5.85),(2.6,-5.85)),4.25,5.05,n=13)
    for x in (-2.6,0.2):
        s.column(x,7.3,0,3.6,r=0.19)
    s.box(-3.1,0.7,5.0,7.7,3.6,4.0,mat="trim"); s.rail(((-3.0,7.55),(0.6,7.55)),4.0,4.85,n=9)
    # stage-3 materials/refinement
    s.band(-11,3.5,-3,5.2,7.05,7.42,mat="trim",off=0.1); s.band(3.5,8.5,-2.7,6.0,5.7,6.02,mat="trim",off=0.09)
    s.band(-11,3.5,-3,5.2,0,0.55,mat="accent",off=0.07)
    for x in (-3.0,0.6,-4.6,2.6): s.box(x-0.16,x+0.16,7.35,7.65,4.85,5.45,mat="trim")
    for u in (-10.0,-8.5,-7.0,-5.5,-4.0):
        for dx in (-0.66,0.66): s.box(u+dx-0.18,u+dx+0.18,5.2,5.3,4.3,6.5,mat="accent")
    for x in (-3.0,0.6,-4.6,2.6): s.cone(x,7.5,0.14,5.45,5.9,mat="trim",seg=8)  # stage-5 urn/flame finials
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 11.2m from 2.5 stories + steep 12/12 slate roof in photos; Overture height 6.04m is ML roof under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="trim": _m["pbrMetallicRoughness"]["baseColorFactor"]=[0.96,0.95,0.92,1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()
