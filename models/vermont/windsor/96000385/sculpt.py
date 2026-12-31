#!/usr/bin/env python3
"""Buckman, Twing, House (96000385), Windsor, Windsor County, VT.
Evidence: 1.5-story 3x4-bay brick-veneered stone-trimmed main block slate gable, Greco-Gothic influence, perpendicular highway (Section 7).
Evidence: 2.5-story 4x2-bay clapboard rear east wing asphalt gable one story below main, one-story shed garage north.
Evidence: Twin three-bay shed porches square columns eaves facades, no front porch. Photos viewed.
Match: confident-ish (nearest 3.2m, score 36.8). Chosen 3ec73bfd-7ad0-4acf-a8d1-c1dcdf34e321 score 36.8 dist 3.2m.
Footprint problem: footprint merges main+wing+garage; sub-blocks modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="96000385"; NAME='Buckman, Twing, House'; GERS="3ec73bfd-7ad0-4acf-a8d1-c1dcdf34e321"
ANG=-12.1; EAVE=4.6; TOTAL=7.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="brick"
ANCHOR=(-72.39035474482759, 43.47077046206897)
FOOTPRINTS=[
 {'gersId': '3ec73bfd-7ad0-4acf-a8d1-c1dcdf34e321', 'version': 1, 'outline': [[-72.3903213, 43.4707634], [-72.3903646, 43.4707725], [-72.390346, 43.4708084], [-72.3903521, 43.470822], [-72.3905251, 43.4708491], [-72.3905251, 43.4708536], [-72.3905436, 43.4708446], [-72.3905623, 43.4707861], [-72.3904573, 43.470768], [-72.3904511, 43.4707635], [-72.3904511, 43.4707455], [-72.3904573, 43.470732], [-72.390445, 43.4707275], [-72.3903029, 43.4707004], [-72.3902905, 43.4707049], [-72.390289, 43.4707092], [-72.3902888, 43.4707096], [-72.3902815, 43.4707297], [-72.390281, 43.4707312], [-72.3902741, 43.4707502], [-72.3902731, 43.4707528], [-72.3902666, 43.4707707], [-72.3902653, 43.4707743], [-72.3902595, 43.4707904], [-72.3902628, 43.4707977], [-72.3902656, 43.4708039], [-72.3902796, 43.4708059], [-72.3902965, 43.4708084], [-72.3903089, 43.4707679], [-72.3903213, 43.4707634]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001e000000a99b3006fb1852c0af939ff941bc454008a1cdbbfb1852c097adf54542bc4540f607ca6dfb1852c04f571c7343bc454032db5f87fb1852c0601e32e543bc45401931fd5cfe1852c0efec86c844bc45401931fd5cfe1852c0189a46ee44bc4540606a95aafe1852c0c53fc7a244bc45403c6304f9fe1852c0a8740bb842bc4540017f9d40fd1852c06d00362042bc4540fc4b9c26fd1852c0435376fa41bc4540fc4b9c26fd1852c09d9e776341bc4540017f9d40fd1852c0209738f240bc4540c078060dfd1852c0f7e978cc40bc45402cc203b9fa1852c0681b24e93fbc4540215c0185fa1852c092c8e30e40bc454044bfb67efa1852c092f6f53240bc4540afffdf7dfa1852c0e5f4503640bc4540f7ae415ffa1852c0c160edde40bc454003d0285dfa1852c07a9a82eb40bc454074fe3740fa1852c0f0cae48a41bc45408c40063cfa1852c00e40b4a041bc454027eec220fa1852c02035dc3642bc4540df104f1bfa1852c00e260f5542bc4540035dfb02fa1852c0a8a21ddc42bc45401bb6d210fa1852c019445a1943bc45403f30911cfa1852c025aa5c4d43bc4540f1924957fa1852c0c6a1235e43bc454092cf2b9efa1852c04f571c7343bc45409d352ed2fa1852c0d8405f1f42bc4540a99b3006fb1852c0af939ff941bc4540",-72.39035474482759,43.47077046206897)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-16.8,-7.0,-2.0,6.1,0,4.6)
    s.roof_gable(-16.8,-7.0,-2.0,6.1,4.6,7.6,axis='v')
    s.walls(-8.0,7.1,-6.7,5.1,0,5.2,mat='trim')
    s.roof_gable(-8.0,7.1,-6.7,5.1,5.2,7.5,axis='u',gable='trim')
    # openings / identity features
    W(((-16.8,-2.0),(-7.0,-2.0)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-7.0,6.1),(-16.8,6.1)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-16.8,6.1),(-16.8,-2.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-7.0,-2.0),(-7.0,6.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-16.8,-2.0),(-7.0,-2.0)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((-7.0,6.1),(-16.8,6.1)),[0.167, 0.5, 0.833],1.05,3.6,4.4)
    W(((-16.8,6.1),(-16.8,-2.0)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.4)
    W(((-7.0,-2.0),(-7.0,6.1)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.4)
    W(((-8.0,-6.7),(7.1,-6.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1)
    W(((7.1,5.1),(-8.0,5.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1)
    W(((-8.0,5.1),(-8.0,-6.7)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((7.1,-6.7),(7.1,5.1)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((-8.0,-6.7),(7.1,-6.7)),[0.125, 0.375, 0.625, 0.875],0.95,3.7,5.0)
    W(((7.1,5.1),(-8.0,5.1)),[0.125, 0.375, 0.625, 0.875],0.95,3.7,5.0)
    W(((-8.0,5.1),(-8.0,-6.7)),[0.167, 0.5, 0.833],0.95,3.7,5.0)
    W(((7.1,-6.7),(7.1,5.1)),[0.167, 0.5, 0.833],0.95,3.7,5.0)
    s.win(((-16.8,6.1),(-16.8,-2.0)),0.5,1.25,0.25,2.85,'door')
    s.box(-16.8,-7.0,-3.6,-2.0,2.9,3.2,mat='roof')
    for u in (-16,-12,-8): s.column(u,-3.4,0,2.9,r=0.12)
    s.chimney(-11.9,2.05,6.9,8.7,w=0.75,mat='wall')
    # materials / refinement
    s.band(-16.8,-7.0,-2.0,6.1,4.2,4.6,mat='trim',off=0.09)

    # stage-5 fix: lowered trim wing (above), twin shed porches, Gothic gable
    s.rail(((-16.5,-3.45),(-7.3,-3.45)),0.15,1.02,n=16)
    s.box(-16.8,-7.0,6.1,7.7,2.9,3.2,mat='roof')
    for u in (-16.0,-12.0,-8.0): s.box(u-0.15,u+0.15,7.35,7.65,0,2.9,mat='trim')
    s.rail(((-16.5,7.55),(-7.3,7.55)),0.15,1.02,n=16)
    s.win(((-16.84,6.1),(-16.84,-2.0)),0.5,1.05,4.7,6.9,'gothic')
    s.brackets(((-16.9,5.6),(-16.9,-1.5)),4.6,n=10)
    s.cone(-16.8,2.05,0.2,7.55,8.6,mat='accent',seg=8)
    for u in (-15.2,-11.9,-8.6):
        for h0 in (0.85,2.95): s.box(u-0.68,u+0.68,-2.18,-2.0,h0,h0+0.18,mat='trim')
    s.band(-16.8,-7.0,-2.0,6.1,0,0.55,mat='trim',off=0.1)
    s.walls(1.0,7.1,5.1,9.3,0,2.8,mat='trim')
    s.roof_shed_v(1.0,7.1,5.1,9.3,2.8,3.6)
    s.box(2.2,5.9,9.28,9.44,0.15,2.5,mat='accent')
    for i in range(4): s.box(2.2,5.9,9.42,9.5,0.55+i*0.55,0.68+i*0.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 4.6m/ridge 7.6m, wing ridge 9.6m; Overture height 7.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
