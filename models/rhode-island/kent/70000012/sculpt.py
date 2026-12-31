#!/usr/bin/env python3
"""Armory of the Kentish Guards (70000012), East Greenwich, Kent County, RI.
Evidence: 1842 Greek Revival temple-form armory, timber frame clapboard sides, matched-board front, gable roof, painted white, about 61x30ft extended at rear 1890s (Section 7).
Evidence: West entrance front on Peirce St: shallow temple portico, Doric columns distyle in antis between panelled corner piers, plain pediment over dentilled architrave, frieze lettered KENTISH GUARDS 1774 in photo.
Evidence: Very large centre double door, dark green matched boards, diamond-headed nails diaper pattern, strap hinges; flanking large windows with similar shutters; north/south sides four very tall narrow windows each; east extension normal windows three levels.
Match: REASSIGNED by name+size: rejected nearest a9871c3d score 35.2 dist 4.8m area 47.2m2 and neighbours 5022400c/First Baptist Church 1e288f37/Dr Peter Turner House 2b570319 at NRHP point (Armory/Peirce corner, point ~148m north of building). Chosen 11c535cb named 'Armory of the Kentish Guards' in Overture, 21.3x8.9m/184.8m2 matching documented 61x30ft (18.6x9.1m)+portico, west temple front. Identity: confident by name/size, NRHP point erroneous.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="70000012"; NAME="Armory of the Kentish Guards"; GERS="11c535cb-dd40-4bdf-89b7-5e1061c83b34"
ANG=1; EAVE=6.4; TOTAL=9.4
WALL=[0.93, 0.92, 0.88]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.18, 0.28, 0.22]; TEXTURE="clapboard"
ANCHOR=(-71.45085, 41.661090775)
FOOTPRINTS=[
 {'gersId': '11c535cb-dd40-4bdf-89b7-5e1061c83b34', 'version': 2, 'outline': [[-71.4507233, 41.6611324], [-71.4509788, 41.6611286], [-71.4509767, 41.6610491], [-71.4507212, 41.661053], [-71.4507233, 41.6611324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e5428aa6d8dc51c0ba298afc9fd444401e4c2fd6dcdc51c0a2b9a9dc9fd44440837060cddcdc51c06ec6c4419dd444404a67bb9dd8dc51c01bf67b629dd44440e5428aa6d8dc51c0ba298afc9fd44440",-71.45085,41.661090775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u east long axis, west temple front at u=-10.6)
    s.walls(-10.6,10.6,-4.45,4.45,0,6.4); s.roof_gable(-10.6,10.6,-4.45,4.45,6.4,9.4,axis="u")
    s.walls(6.5,10.6,-4.45,4.45,0,6.4)
    # stage-2 identity/openings
    s.win(((-10.6,-4.45),(-10.6,4.45)),0.5,1.9,0.1,3.9,"door")
    for v in (-2.9,2.9): s.win(((-10.6,-4.45),(-10.6,4.45)),(v+4.45)/8.9,1.25,1.1,4.3)
    for u in (-7.5,-3.5,0.5,4.5):
        s.win(((-10.6,4.45),(10.6,4.45)),(u+10.6)/21.2,1.05,1.3,5.3); s.win(((-10.6,-4.45),(10.6,-4.45)),(u+10.6)/21.2,1.05,1.3,5.3)
    for v in (-2.6,0,2.6):
        s.win(((10.6,-4.45),(10.6,4.45)),(v+4.45)/8.9,1.0,0.7,2.5); s.win(((10.6,-4.45),(10.6,4.45)),(v+4.45)/8.9,1.0,3.3,5.3)
    # portico: corner piers + Doric columns distyle in antis, pediment
    for v in (-4.15,4.15): s.box(-11.5,-10.55,v-0.42,v+0.42,0,6.4,mat="wall")
    for v in (-1.85,1.85): s.column(-11.25,v,0.35,6.0,r=0.34)
    s.box(-11.65,-10.45,-4.75,4.75,6.0,6.85,mat="trim")
    s.roof_gable(-11.65,-10.45,-4.75,4.75,6.85,9.4,axis="u",over=0.15)
    s.box(-11.72,-11.58,-2.6,2.6,6.25,6.65,mat="accent")
    s.steps(((-10.6,-4.45),(-10.6,4.45)),0.5,w=2.4,top=0.35,n=2)
    # stage-3 materials/refinement
    s.band(-10.6,10.6,-4.45,4.45,0,0.7,mat="accent",off=0.07)
    s.band(-10.6,10.6,-4.45,4.45,6.05,6.4,mat="trim",off=0.12)
    s.brackets(((-11.6,-4.6),(-11.6,4.6)),6.0,n=15)
    for v in (-3.85,-1.95,1.95,3.85): s.box(-10.78,-10.58,v-0.42,v+0.42,1.1,4.3,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/pediment ridge 9.4m from temple-form drill hall in photo; Overture ML height 4.21m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
