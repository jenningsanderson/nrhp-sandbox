#!/usr/bin/env python3
"""Budlong Farm (83000165), Warwick, Kent County, RI.
Evidence: Early Colonial farmhouse (1700-1720 et seq.) rectangular one-and-one-half-storey gambrel-roofed timber frame, clapboard, brick centre chimney, fieldstone foundation, early-20th-c. ells east and west (photo 1 south side).
Evidence: South side five bays, central entrance sheltered by large screened porch; present main entrance asymmetrical north door. Gambrel dormers with white trim in photo, dark shingled gambrel slopes, grey clapboard gable ends.
Evidence: Outbuildings west (barns/sheds) not modelled; farmhouse only.
Match: Chosen candidate 0 (4b375408) score 36.3 dist 3.7m area 136.9m2: 18.2m east-west farmhouse+ells plan, south main/east frontage + set-back west ell converges. Rejected outbuildings candidates 1-2 west/north and neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="83000165"; NAME="Budlong Farm"; GERS="4b375408-01de-4845-9043-8b827e0b416c"
ANG=9; EAVE=3.0; TOTAL=6.8
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.42, 0.36, 0.3]; ROOF=[0.24, 0.22, 0.21]; ACCENT=[0.48, 0.28, 0.21]; TEXTURE="clapboard"
ANCHOR=(-71.42664201666666, 41.69022808333333)
FOOTPRINTS=[
 {'gersId': '4b375408-01de-4845-9043-8b827e0b416c', 'version': 2, 'outline': [[-71.4265297, 41.6902846], [-71.4267459, 41.6902586], [-71.4267352, 41.6902091], [-71.4266669, 41.6902173], [-71.4266611, 41.6901906], [-71.4265133, 41.6902083], [-71.4265297, 41.6902846]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000074113a434cdb51c05af7ea3e5bd84440ef0c09ce4fdb51c03164d0645ad84440540328a14fdb51c067f393c558d844404972af824edb51c014515d0a59d844406dbe5b6a4edb51c0d980632a58d84440c7b370fe4bdb51c0c1f6ddbe58d8444074113a434cdb51c05af7ea3e5bd84440",-71.42664201666666,41.69022808333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-0.5,7.2,-3.8,4.7,0,3.0)
    # gambrel: steep lower slopes + shallow upper gable (roof quads, axis u)
    for sgn in (-1,1):
        v0=0.45+sgn*4.55; v1=0.45+sgn*2.9
        s.B.roof_quad("roof",(s.T(-0.8,v0),3.0),(s.T(7.5,v0),3.0),(s.T(7.5,v1),4.9),(s.T(-0.8,v1),4.9))
    s.roof_gable(-0.5,7.2,-2.45,3.35,4.9,6.8,axis="u",over=0.3)
    s.walls(7.2,10.2,-3.8,4.7,0,2.6); s.roof_gable(7.2,10.2,-3.8,4.7,2.6,4.2,axis="u")
    s.walls(-8.0,-0.5,-0.9,4.7,0,2.6); s.roof_gable(-8.0,-0.5,-0.9,4.7,2.6,4.3,axis="u")
    s.chimney(3.35,0.45,5.8,8.0,w=1.15,mat="accent")
    # stage-2 identity/openings
    for u in (0.6,1.9,4.8,6.1): s.win(((u-0.65,-3.8),(u+0.65,-3.8)),0.5,0.95,0.9,2.65)
    s.win(((2.7,-3.8),(4.0,-3.8)),0.5,1.1,0.15,2.65,"door")
    for u in (1.4,3.35,5.3): s.dormer(u,-3.55,"S",3.35,w=1.05,h=1.45,depth=1.7)  # stage-5: third dormer
    for u in (8.0,9.4): s.win(((u-0.6,-3.8),(u+0.6,-3.8)),0.5,0.95,0.9,2.6)
    for u in (-6.8,-5.2,-3.6,-2.0): s.win(((u-0.65,-0.9),(u+0.65,-0.9)),0.5,1.05,0.55,2.65)
    s.win(((2.0,4.7),(3.3,4.7)),0.5,1.05,0.15,2.6,"door")
    for u in (0.2,5.6): s.win(((u-0.65,4.7),(u+0.65,4.7)),0.5,0.9,0.9,2.65)
    # stage-5: gable windows raised clear of ell roofs; ell end windows added
    for v in (-1.8,1.2):
        s.win(((7.2,v-0.6),(7.2,v+0.6)),0.5,0.8,4.45,5.7); s.win(((-0.5,v-0.6),(-0.5,v+0.6)),0.5,0.8,4.45,5.7)
    for v in (-1.5,1.8):
        s.win(((10.2,v-0.65),(10.2,v+0.65)),0.5,0.9,0.9,2.5); s.win(((-8.0,v-0.65),(-8.0,v+0.65)),0.5,0.9,0.9,2.5)
    # stage-3 materials/refinement
    s.band(-0.5,7.2,-3.8,4.7,2.78,3.02,mat="trim",off=0.1); s.band(-0.5,10.2,-3.8,4.7,0,0.5,mat="roof",off=0.07); s.band(-8.0,-0.5,-0.9,4.7,0,0.5,mat="roof",off=0.07)
    # stage-5: large screened porch across south main block
    s.box(0.0,6.9,-5.65,-3.75,2.55,2.82,mat="roof"); s.box(0.0,6.9,-5.65,-3.75,0,0.32,mat="trim")
    for u in (0.25,1.9,3.55,5.2,6.65): s.column(u,-5.45,0.32,2.55,r=0.1)
    s.box(0.15,6.75,-5.52,-5.42,0.4,2.5,mat="trim")  # screen panel
    for u in (1.05,2.7,4.35,6.0): s.box(u,u+0.1,-5.56,-5.38,0.35,2.55,mat="accent")
    s.steps(((2.7,-3.8),(4.0,-3.8)),0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0m/total 6.8m from documented storeys/form and nomination photos; Overture height 3.111311912536621.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
