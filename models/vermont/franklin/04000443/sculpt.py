#!/usr/bin/env python3
"""Richford Primary School (04000443), Richford, Franklin County, VT.
Evidence: 1903 vernacular Italianate brick school, square plan, eaves-front gable, 2.5 stories, standing-seam roof, central chimney (Section 7).
Evidence: Front left-bay entrance with hip porch, segmental lintel hoods, sawtooth frieze, raised rubblestone foundation.
Evidence: 2002 two-story clapboard east wing with side gable and full shed porch; Section 7 primary, photos mostly context.
Match: confident: point-in footprint with east wing bump. Chosen 5ec8e97e-3928-442c-aaf9-726082138614 score 90.0 dist 0.0m.
Footprint problem: merged main + 2002 wing in one footprint; modelled as two masses
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -25.2 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.50 HELD): white clapboard 2002 east wing with full shed porch, segmental lintel hoods, sawtooth frieze, rubblestone foundation, larger chimney."""
import sys
from pathlib import Path
REF="04000443"; NAME='Richford Primary School'; GERS="5ec8e97e-3928-442c-aaf9-726082138614"
ANG=-25.2; EAVE=7.0; TOTAL=11.4
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-72.6752474, 44.9962454875)
FOOTPRINTS=[
 {'gersId': '5ec8e97e-3928-442c-aaf9-726082138614', 'version': 2, 'outline': [[-72.6751654, 44.996299], [-72.6753719, 44.9963682], [-72.6754614, 44.9962347], [-72.6752549, 44.9961654], [-72.6752346, 44.9961957], [-72.6751789, 44.996177], [-72.6751282, 44.9962526], [-72.6751839, 44.9962713], [-72.6751654, 44.996299]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000219f0e8352b52c0cd04c3b9867f4640cbc80f4b392b52c01fe340fe887f464077ad73c23a2b52c0f8d15f9e847f4640aefd5360372b52c011340b59827f46402b082f0b372b52c03af53757837f4640c19c8f21362b52c082035aba827f4640dfe6e84c352b52c009c78734857f464049528836362b52c0c1b865d1857f46400219f0e8352b52c0cd04c3b9867f4640",-72.6752474,44.9962454875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-14.7,3.3,-8.3,8.1,0,7.0)
    s.roof_gable(-14.7,3.3,-8.3,8.1,7.0,10.4,axis='u')
    s.walls(3.3,8.2,-4.5,4.7,0,5.8,mat='trim')  # 2002 clapboard east wing
    s.roof_gable(3.3,8.2,-4.5,4.7,5.8,8.4,axis='u',gable='trim')
    W(((-14.7,-8.3),(3.3,-8.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'arch')
    W(((3.3,8.1),(-14.7,8.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'arch')
    W(((-14.7,8.1),(-14.7,-8.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'arch')
    W(((3.3,-8.3),(3.3,8.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'arch')
    W(((-14.7,-8.3),(3.3,-8.3)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'arch')
    W(((3.3,8.1),(-14.7,8.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'arch')
    W(((-14.7,8.1),(-14.7,-8.3)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'arch')
    W(((3.3,-8.3),(3.3,8.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4,'arch')
    W(((3.3,-4.5),(8.2,-4.5)),[0.25, 0.75],1.05,1.0,2.9,'arch')
    W(((8.2,4.7),(3.3,4.7)),[0.25, 0.75],1.05,1.0,2.9,'arch')
    W(((3.3,4.7),(3.3,-4.5)),[0.167, 0.5, 0.833],1.05,1.0,2.9,'arch')
    W(((8.2,-4.5),(8.2,4.7)),[0.167, 0.5, 0.833],1.05,1.0,2.9,'arch')
    W(((3.3,-4.5),(8.2,-4.5)),[0.25, 0.75],1.05,3.9,5.5,'arch')
    W(((8.2,4.7),(3.3,4.7)),[0.25, 0.75],1.05,3.9,5.5,'arch')
    W(((3.3,4.7),(3.3,-4.5)),[0.167, 0.5, 0.833],1.05,3.9,5.5,'arch')
    W(((8.2,-4.5),(8.2,4.7)),[0.167, 0.5, 0.833],1.05,3.9,5.5,'arch')
    s.win(((-14.7,-8.3),(3.3,-8.3)),0.18,1.25,0.25,2.85,'door')
    s.box(-13.8,-10.6,-9.7,-8.3,0,0.4,mat='trim'); s.roof_hip(-13.8,-10.6,-9.7,-8.3,3.4,4.6,1.0)  # entrance hip porch
    for u in (-13.5,-10.9): s.column(u,-9.45,0.4,3.4,r=0.12)
    # wing full shed porch: deck, sloped roof, columns, rail
    s.box(3.3,8.2,-6.3,-4.5,0,0.4,mat='trim')
    s.roof_shed_v(3.3,8.2,-6.3,-4.5,2.75,3.35)
    for u in (3.7,5.0,6.3,7.8): s.column(u,-6.05,0.4,2.8,r=0.11)
    s.rail(((3.5,-6.15),(8.0,-6.15)),0.4,1.25,n=13)
    s.chimney(-5.7,0,9.2,11.4,w=1.15,mat='wall')  # central chimney
    s.band(-14.7,3.3,-8.3,8.1,6.55,7.0,mat='trim',off=0.09)  # frieze band
    s.band(-14.7,3.3,-8.3,8.1,0,0.8,mat='roof',off=0.06)  # raised rubblestone foundation
    for u in (-12.45,-7.95,-3.45,1.05):  # segmental lintel hoods, front windows
        s.box(u-0.75,u+0.75,-8.52,-8.28,3.08,3.34,mat='trim'); s.box(u-0.75,u+0.75,-8.52,-8.28,6.48,6.74,mat='trim')
    for i in range(18):  # sawtooth frieze dentils under eave
        u=-14.2+i*0.98; s.box(u-0.2,u+0.2,-8.48,-8.3,6.28,6.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m; Overture height 6.8m is eave scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
