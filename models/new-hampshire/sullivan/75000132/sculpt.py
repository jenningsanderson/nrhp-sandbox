#!/usr/bin/env python3
"""Acworth Congregational Church (75000132), N end of town common, Acworth.
Evidence: Wood-frame two-storey white clapboard, dark green shutters, 58ft wide x69ft long incl 5.5ft enclosed projecting south porch, granite steps, medium gable ridge perpendicular to facade forming double pediment with porch, four-stage tower rising through porch/main roof (square Palladian stage, balustraded belfry arched openings corner urns, upper stages/spire), quasi-Ionic pilasters, ovoid porch-pediment window, standing-seam tin roof. Photo confirms tall tiered steeple, shuttered sash, arched side windows.
MATCH: confident point-in-footprint score90 area433.6m2 but identity_held merged outline: church is west lobe x-14..3,y-14..10, east lobe to x17.4 is adjoining building merged in; model placed in west lobe, Town Hall candidate rejected by name/dist74m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="75000132"; NAME="Acworth Congregational Church"; GERS="657302d8-dccd-4c71-b415-789f8c74fd3d"
ANG=0; EAVE=7.6; TOTAL=24.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.14, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.29330622,43.21916375)
FOOTPRINTS=[{'gersId': '657302d8-dccd-4c71-b415-789f8c74fd3d', 'version': 2, 'outline': [[-72.2934082, 43.2190375], [-72.2933192, 43.2190427], [-72.2933231, 43.2190789], [-72.2932695, 43.219082], [-72.2932775, 43.2191554], [-72.2932663, 43.219156], [-72.2932637, 43.219132], [-72.2930917, 43.219142], [-72.2931023, 43.219239], [-72.2932361, 43.2192313], [-72.2932373, 43.2192427], [-72.293277, 43.2192404], [-72.2932705, 43.2191805], [-72.2933597, 43.2191754], [-72.293367, 43.219243], [-72.2933513, 43.2192439], [-72.2933527, 43.2192567], [-72.2934792, 43.2192494], [-72.2934599, 43.2190717], [-72.2934122, 43.2190745], [-72.2934082, 43.2190375]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000035d82f33c71252c07e8cb96b099c45407dd2e4bdc51252c0ba765897099c4540536a40cec51252c0305f03c70a9c454083da6fedc41252c0369204e10a9c4540c5c9fd0ec51252c0f3debd480d9c454036e103e0c41252c0705cc64d0d9c4540a7261cd5c41252c0e8c072840c9c4540a98eb003c21252c00b9755d80c9c454079382630c21252c0fe800706109c45406ce05861c41252c039e16fc50f9c4540e95d6166c41252c081311125109c4540d1eae40cc51252c021fbc511109c45406c98a1f1c41252c0e1b54b1b0e9c4540b85dc367c61252c03a8b83f00d9c454071ae6186c61252c03f709527109c45404def8744c61252c07b2c222f109c45405f2c674ac61252c0e6f6819a109c45409983fb5cc81252c07555455d109c4540ff4b080cc81252c0547d9d8a0a9c4540d6cff643c71252c09b711aa20a9c454035d82f33c71252c07e8cb96b099c4540",-72.29330622,43.21916375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13,3,-8,10,0,EAVE)
    s.roof_gable(-13,3,-8,10,EAVE,11.2,axis='v',over=0.35)
    s.walls(-13,3,-12.5,-8,0,5.6)
    s.roof_gable(-13,3,-12.5,-7.4,5.6,8.0,axis='v',over=0.3)
    s.walls(-7.2,-2.8,-11,-6.6,5.4,11.5,mat='trim')
    s.walls(-6.9,-3.1,-10.7,-6.9,11.5,15.8,mat='trim')
    s.walls(-6.4,-3.6,-10.2,-7.4,15.8,19.0,mat='trim')
    s.cone(-5,-8.8,1.7,19.0,TOTAL,mat='roof',seg=8)
    s.band(-13,3,-12.5,10,0,0.7,mat='accent',off=0.08)
    F=((-13,-12.5),(3,-12.5))
    s.win(F,0.5,1.8,0.4,3.4,'door')
    for t in (0.18,0.82):
        s.win(F,t,1.1,1.2,3.8); s.win(F,t,1.1,4.2,5.4)
    for seg in (((-13,-8),(-13,10)),((3,10),(3,-8))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.05,1.1,3.6); s.win(seg,t,1.05,4.4,6.9,'arch')
    s.win(((-7.2,-11),(-2.8,-11)),0.5,1.5,7.0,10.2,'arch')
    for seg in (((-6.9,-10.7),(-3.1,-10.7)),((-6.9,-10.7),(-6.9,-6.9)),((-3.1,-6.9),(-3.1,-10.7))):
        s.win(seg,0.5,1.2,12.3,15.0,'arch')
    for z in (11.2,15.5,18.7): s.band(-7.2,-2.8,-11,-6.6,z,z+0.35,mat='trim',off=0.16)
    s.box(-5.7,-4.3,-12.65,-12.45,6.2,7.3,mat='accent')
    s.chimney(1.5,6,9.8,12.0,0.7)
    s.steps(F,0.5,w=5.0,top=0.4,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 24.5m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
