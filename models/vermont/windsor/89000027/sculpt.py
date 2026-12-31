#!/usr/bin/env python3
"""Sumner, David, House (89000027), Hartland, Windsor County, VT.
Evidence: Two-story brick hip-roof Federal residence, fanlight entrance, Palladian window, fieldstone/granite foundation, asphalt hip once slate (Section 7).
Evidence: Three exterior brick chimney stacks secondary facades; fanlight curved muntins rosettes, sidelights, paneled pilasters.
Evidence: 1.5-story 5x2-bay brick rear ell Neo-Greek Revival c.1972, porte-cochere Doric, one-story brick hip wing east. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 10.2m, 483m2 merged main+ell+wing. Chosen 8bcbf456-4d5d-4ddd-a672-4c9bbcd8fd96 score 29.8 dist 10.2m.
Footprint problem: assumptive match (score 29.8); merged footprint sub-blocks, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 89.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="89000027"; NAME='Sumner, David, House'; GERS="8bcbf456-4d5d-4ddd-a672-4c9bbcd8fd96"
ANG=89.9; EAVE=6.8; TOTAL=10.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.39866071904763, 43.54045511428571)
FOOTPRINTS=[
 {'gersId': '8bcbf456-4d5d-4ddd-a672-4c9bbcd8fd96', 'version': 1, 'outline': [[-72.3985445, 43.5403758], [-72.3985409, 43.5403758], [-72.3985407, 43.5405266], [-72.3985406, 43.5405829], [-72.3985441, 43.5405829], [-72.39872, 43.540583], [-72.39872, 43.5405809], [-72.3987201, 43.540529], [-72.3987224, 43.540529], [-72.3987634, 43.540529], [-72.3987634, 43.540527], [-72.3987635, 43.540473], [-72.3987635, 43.5404705], [-72.3987225, 43.5404705], [-72.3987202, 43.5404705], [-72.3987205, 43.5402815], [-72.398673, 43.5402814], [-72.3986731, 43.5402758], [-72.3985751, 43.5402748], [-72.3985717, 43.5404616], [-72.3985719, 43.5403759], [-72.3985445, 43.5403758]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000002000000160000000b60cac0811952c06146c2082bc5454094e7b0b1811952c06146c2082bc54540ff27dab0811952c01dcfc2f92fc5454035c86eb0811952c06f230ad231c54540e1e01cbf811952c06f230ad231c54540b610e4a0841952c004e3e0d231c54540b610e4a0841952c0cf2b43c131c5454081704fa1841952c011c5e40d30c54540b00bf5aa841952c011c5e40d30c54540e075ec56851952c011c5e40d30c54540e075ec56851952c070cd1dfd2fc54540aad55757851952c07daf21382ec54540aad55757851952c0f4f928232ec545407b6b60ab841952c0f4f928232ec545404bd0baa1841952c0f4f928232ec54540aaeffca2841952c02191b6f127c545401633c2db831952c08cd1dff027c54540e0922ddc831952c0fee8e5c127c54540ffdf2241821952c02d6d82b927c545401d27e032821952c0365f80d82dc54540b1e6b633821952c0f60599092bc545400b60cac0811952c06146c2082bc5454006000000409b66cb831952c0dccbc7ff2ec54540b1f787d2831952c0c69569ea2bc545401c38b1d1831952c0ee08a7052fc545401d27e032821952c05949d0042fc545401d27e032821952c0a10f3bf82ec54540409b66cb831952c0dccbc7ff2ec54540",-72.39866071904763,43.54045511428571)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-8.8,14.1,-9.7,4.8,0,6.8)
    s.roof_hip(-8.8,14.1,-9.7,4.8,6.8,10.2,4.6)
    s.walls(-19.9,1.7,-7.2,8.3,0,5.4)
    s.roof_gable(-19.9,1.7,-7.2,8.3,5.4,8.2,axis='u')
    # openings / identity features
    W(((-8.8,-9.7),(14.1,-9.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((14.1,4.8),(-8.8,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-8.8,4.8),(-8.8,-9.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((14.1,-9.7),(14.1,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-8.8,-9.7),(14.1,-9.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((14.1,4.8),(-8.8,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.4)
    W(((-8.8,4.8),(-8.8,-9.7)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((14.1,-9.7),(14.1,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((-19.9,-7.2),(1.7,-7.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((1.7,8.3),(-19.9,8.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-19.9,8.3),(-19.9,-7.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((1.7,-7.2),(1.7,8.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-19.9,-7.2),(1.7,-7.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.2)
    W(((1.7,8.3),(-19.9,8.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.2)
    W(((-19.9,8.3),(-19.9,-7.2)),[0.167, 0.5, 0.833],1.05,3.8,5.2)
    W(((1.7,-7.2),(1.7,8.3)),[0.167, 0.5, 0.833],1.05,3.8,5.2)
    s.win(((-8.8,-9.7),(14.1,-9.7)),0.5,1.25,0.25,2.85,'door')
    s.win(((-8.8,-9.7),(14.1,-9.7)),0.5,1.7,4.2,6.4,'arch')
    for u,v in ((14.45,-6.0),(14.45,1.0),(-9.15,-2.5)): s.box(u-0.45,u+0.45,v-0.5,v+0.5,0,9.6,mat='wall'); s.box(u-0.6,u+0.6,v-0.65,v+0.65,9.3,9.75,mat='trim')
    # materials / refinement
    s.band(-8.8,14.1,-9.7,4.8,6.3,6.8,mat='trim',off=0.1)

    # stage-5 fix: porte-cochere, entrance detail, balustrade, stacks
    for v in (-9.7,4.8): s.box(-1.4,1.7,v-0.2,v+0.2,0,5.4,mat='trim')
    s.box(-2.6,6.2,-12.9,-9.7,3.55,3.95,mat='trim')
    s.box(-2.6,6.2,-12.9,-9.7,3.95,4.18,mat='roof')
    for u in (-2.2,0.6,3.4,5.8):
        s.column(u,-12.55,0,3.55,r=0.21)
        s.box(u-0.3,u+0.3,-12.85,-12.25,3.15,3.55,mat='trim')
    for u in (0.55,4.85): s.box(u-0.15,u+0.15,-10.0,-9.66,0,3.35,mat='trim')
    s.win(((-8.8,-9.74),(14.1,-9.74)),0.5,1.45,2.9,3.8,'arch')
    for du in (-1.55,1.55):
        s.win(((-8.8,-9.74),(14.1,-9.74)),0.5+du/22.9,0.44,0.45,2.8)
        s.win(((-8.8,-9.74),(14.1,-9.74)),0.5+du/22.9,0.8,4.2,6.1)
    for seg in (((-7.6,-8.55),(12.9,-8.55)),((12.9,3.65),(-7.6,3.65)),
                ((-7.6,3.65),(-7.6,-8.55)),((12.9,-8.55),(12.9,3.65))):
        s.rail(seg,6.85,7.7,n=22)
    s.walls(14.1,19.6,-6.5,1.5,0,3.5)
    s.roof_hip(14.1,19.6,-6.5,1.5,3.5,5.6,1.9)
    for t in (0.3,0.7): s.win(((14.1,-6.52),(19.6,-6.52)),t,0.95,1.0,2.8)
    s.band(-8.8,14.1,-9.7,4.8,0,0.65,mat='roof',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/hip 10.2m; Overture height 8.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
