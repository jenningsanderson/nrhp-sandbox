#!/usr/bin/env python3
"""Chase, Salmon P., Birthplace (75000133), 8 mi. N of Claremont, Cornish Flat.
Evidence: Colonial 2.5-storey frame house: front N-S portion 5 bays wide 2 deep, pilastered center bay + corner pilasters, slate gable roof, two red brick interior chimneys behind gable, 6/6 sash ornamental cornices first storey, 12/12 under gable ends; middle E-W portion also 2.5 storeys tar-paper gable, exterior east + north chimneys, 2/2 sash; rear 1.5-storey section. Photo: main block right, lower middle, long low barn/wing left, covered entry porch.
MATCH: confident point-in-footprint score90 name 'Chase House Inn' 593.8m2 merged complex outline 53.8m long (house+middle+barn/wing); model three sections inside outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 8deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="75000133"; NAME="Chase, Salmon P., Birthplace"; GERS="5fe53ebe-1d0d-40e5-8915-21d0aa012c50"
ANG=8; EAVE=7.0; TOTAL=10.4
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.5, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.386522785,43.455107875)
FOOTPRINTS=[{'gersId': '5fe53ebe-1d0d-40e5-8915-21d0aa012c50', 'version': 2, 'outline': [[-72.3869184, 43.4550793], [-72.3868676, 43.4549543], [-72.3864936, 43.4550345], [-72.3865053, 43.4550632], [-72.3864178, 43.4550819], [-72.3864068, 43.4550549], [-72.3863097, 43.4550757], [-72.3863259, 43.4551157], [-72.3862521, 43.4551315], [-72.3862792, 43.4551982], [-72.3863637, 43.4551801], [-72.3863736, 43.4552045], [-72.3864417, 43.4551899], [-72.3864287, 43.4551581], [-72.3865491, 43.4551323], [-72.3865535, 43.455143], [-72.3866705, 43.4551179], [-72.3866584, 43.4550884], [-72.3868113, 43.4550556], [-72.3868288, 43.4550985], [-72.3869184, 43.4550793]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000001f8e6445c31852c0154bdb0940ba454073785270c21852c058d647f13bba45404007a74fbc1852c09e060c923eba4540c3ceb980bc1852c07acecc823fba4540e865b911bb1852c033c0aa1f40ba4540ee3c96e3ba1852c039b12c3d3fba45402ae8514cb91852c0275aa8eb3fba454042864490b91852c0b5b2333b41ba4540b960ba5ab81852c091f0bdbf41ba454001c864ccb81852c05a1943ef43ba454024f7cf2eba1852c01fa56d5743ba45406b025658ba1852c0fb3e1c2444ba4540e2d3f775bb1852c019fca2a943ba4540172f713fbb1852c03701e19e42ba454016b36f38bd1852c038ed73c641ba4540e129e44abd1852c06d00362042ba4540fdf49f35bf1852c07f29a84d41ba454051aedf02bf1852c0fd64315640ba45404ace2e84c11852c04bee0b433fba4540a94995cdc11852c0b5faeaaa40ba45401f8e6445c31852c0154bdb0940ba4540",-72.386522785,43.455107875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(7,19,-4.5,7.5,0,EAVE)
    s.roof_gable(7,19,-4.5,7.5,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-10,7,-3.5,5.5,0,6.8)  # stage5: middle also 2.5 storeys
    s.roof_gable(-10,7,-3.5,5.5,6.8,9.6,axis='u',over=0.35)
    s.walls(-28,-10,-6,1.5,0,3.8)  # stage5: barn/wing connected to middle, no detached gap
    s.roof_gable(-28,-10,-6,1.5,3.8,6.0,axis='u',over=0.3)
    F=((7,-4.5),(19,-4.5))
    s.win(F,0.5,1.25,0.3,3.0,'door')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.0,1.2,3.3); s.win(F,t,1.0,4.1,6.2)
    s.win(F,0.5,1.0,4.1,6.2)
    M=((-10,-3.5),(7,-3.5))
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(M,t,0.95,1.1,3.1); s.win(M,t,0.95,3.9,5.8)
    Bn=((-28,-6),(-10,-6)); s.win(Bn,0.5,1.6,0.2,2.8,'door')
    for t in (0.2,0.8): s.win(Bn,t,0.85,1.2,2.7)
    s.chimney(9.5,1.5,9.0,11.4,0.85); s.chimney(16.5,1.5,9.0,11.4,0.85)
    # stage6: extra middle interior stack (u=-9) removed; documented east+north exterior pair only
    s.chimney(0,5.8,6.4,9.8,0.8)  # stage5: middle north exterior chimney
    s.chimney(6.9,1,6.4,9.8,0.8)  # stage5: middle east exterior chimney
    for u in (7.25,11.35,14.65,18.75):  # stage5: pilastered centre + corner bays, front
        s.box(u-0.16,u+0.16,-4.68,-4.48,0,6.6,mat='trim')
    s.box(11.4,14.6,-6.3,-4.5,3.2,3.45,mat='roof')
    s.column(11.7,-6.0,0.3,3.2,0.1); s.column(14.3,-6.0,0.3,3.2,0.1)
    MR=((-10,5.5),(7,5.5))  # stage6: middle rear 2/2 rhythm (was blank)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(MR,t,0.95,1.1,3.1); s.win(MR,t,0.95,3.9,5.8)
    s.band(7,19,-4.5,7.5,6.6,7.0,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.4m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
