#!/usr/bin/env python3
"""Carmen IOOF Home (84002944), N of Carmen, Carmen.
Evidence: Two-story flat-roof red-brick cruciform IOOF Home, nave/transept, Renaissance Revival rusticated buff quoins and window surrounds rectangular first floor round-arch second, six windows each story east/west nave, south nave entrance with white concrete portico four supports and stoop, transept south windows, stringcourse watertable, stucco roof cap, chimneys. Photos 1-2 viewed.
MATCH: score90 point-in-footprint 1196m2 cruciform outline; confident, footprint smaller than 170x175ft nomination extents, modelled to footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="84002944"; NAME="Carmen IOOF Home"; GERS="fc970eb8-f954-48d3-897e-c09fe8932e1b"
ANG=0; EAVE=8.2; TOTAL=9.0
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.82, 0.72, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-98.46237831,36.59518812)
FOOTPRINTS=[
 {'gersId': 'fc970eb8-f954-48d3-897e-c09fe8932e1b', 'version': 4, 'outline': [[-98.4621563, 36.5953046], [-98.4622528, 36.595306], [-98.4622501, 36.5954244], [-98.4625021, 36.5954282], [-98.4625049, 36.5953077], [-98.4625961, 36.595309], [-98.4625989, 36.5951907], [-98.462497, 36.5951891], [-98.4625004, 36.5950449], [-98.4624306, 36.5950438], [-98.4624317, 36.5949986], [-98.4623245, 36.594997], [-98.4623233, 36.5950444], [-98.4622644, 36.5950435], [-98.4622609, 36.5951898], [-98.462159, 36.5951883], [-98.4621563, 36.5953046]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000fc8804f8939d58c04514eef0324c4240019fc48c959d58c0698eacfc324c4240a8847181959d58c0c69ee2dd364c4240347568a2999d58c0de0ec3fd364c424058ef26ae999d58c04b47ef0a334c42407530ac2c9b9d58c0da01d715334c424099aa6a389b9d58c012b177352f4c4240e15f048d999d58c0c4b70b282f4c4240c318479b999d58c06793686e2a4c4240dcea8376989d58c002582e652a4c42408e08217b989d58c0381504ea284c4240eee87fb9969d58c0eb1b98dc284c4240716b77b4969d58c07fd5366a2a4c4240b9066cbd959d58c04419aa622a4c42400deebdae959d58c0d6f4ea2d2f4c424055a35703949d58c01dbb55212f4c4240fc8804f8939d58c04514eef0324c4240",-98.46237831,36.59518812)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: cruciform nave + transept, flat roofs
    s.walls(-7,7,-21,24,0,EAVE); s.box(-7.4,7.4,-21.4,24.4,EAVE,TOTAL,mat='wall')
    s.walls(-19,19,7,22,0,EAVE); s.box(-19.4,19.4,6.6,22.4,EAVE,TOTAL,mat='wall')
    # stage2 openings: nave six per story sides, transept windows, south entry
    for seg in (((7,-21),(7,7)),((-7,7),(-7,-21))):
        for h0,h1,k in ((1.1,3.4,'rect'),(4.9,7.5,'arch')):
            for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(seg,t,1.25,h0,h1,k)
    for seg in (((-19,7),(-7,7)),((7,7),(19,7)),((-19,22),(19,22))):
        for h0,h1,k in ((1.1,3.4,'rect'),(4.9,7.5,'arch')):
            for t in (0.25,0.5,0.75): s.win(seg,t,1.25,h0,h1,k)
    F=((-7,-21),(7,-21)); s.win(F,0.5,2.2,0.2,3.4,'door')
    for t in (0.18,0.82):
        s.win(F,t,1.25,1.1,3.4); s.win(F,t,1.25,4.9,7.5,'arch')
    # stage3 portico, quoins/bands, chimneys, stoop
    s.box(-5,5,-24.5,-21,7.7,8.15,mat='trim')
    for u in (-4.4,-1.5,1.5,4.4): s.column(u,-24.1,0.7,7.7,0.32,mat='trim')
    s.band(-7,7,-21,24,0.9,1.15,mat='trim',off=0.09); s.band(-19,19,7,22,0.9,1.15,mat='trim',off=0.09)
    for u,v in ((-7,-21),(7,-21),(-19,7),(19,7),(-19,22),(19,22)):
        s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,EAVE,mat='accent')
    s.chimney(-12,20,8.6,10.3,0.85); s.chimney(12,20,8.6,10.3,0.85)
    s.steps(((-5,-24.5),(5,-24.5)),0.5,w=4.5,top=0.7,n=4)


    # stage5 fix (judge: cruciform compressed vs nomination, quoins/surrounds thin; footprint-rooted scale kept)
    for u,v in ((-7,-21),(7,-21),(-19,7),(19,7),(-19,22),(19,22),(-7,22),(7,22)):
        for i in range(7):
            hh=0.35+i*1.12; ww=0.62 if i%2==0 else 0.45
            s.box(u-ww,u+ww,v-ww,v+ww,hh,hh+0.78,mat='accent')
    for seg in (((7.12,-21),(7.12,7)),((-7.12,7),(-7.12,-21))):
        for t in (0.12,0.28,0.44,0.6,0.76,0.9):
            s.win(seg,t,1.55,0.95,3.55,'rect',mat='trim'); s.win(seg,t,1.2,1.1,3.4)
            s.win(seg,t,1.55,4.75,7.65,'arch',mat='trim'); s.win(seg,t,1.2,4.9,7.5,'arch')
    s.roof_gable(-5.4,5.4,-24.8,-20.8,8.05,9.35,axis='v',over=0.2)
    for u in (-4.4,-1.5,1.5,4.4): s.column(u,-24.15,0.7,8.05,0.4,mat='trim')
    s.band(-7,7,-21,24,3.95,4.3,mat='accent',off=0.14)
    s.band(-19,19,7,22,3.95,4.3,mat='accent',off=0.14)
    s.band(-7,7,-21,24,0.75,1.2,mat='trim',off=0.15)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
