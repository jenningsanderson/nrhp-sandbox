#!/usr/bin/env python3
"""Warwick City Hall (80000079), Warwick, Kent County, RI.
Evidence: Warwick Civic Center Historic District (4 buildings); modelled building is Warwick City Hall 1893-94, Colonial Revival, three storeys + high basement, cubical, projecting front end bays flanking six-storey square clock tower centre of facade (photo 1 centre, armory right).
Evidence: Tetrastyle Ionic portico, colossal columns on brick pedestals, broad steps, inscription frieze (lettering not modelled), overscaled doorway with sidelights/elliptical fanlight; classical dentil cornice, shallow mansard main roof + hip over projecting bays, five chimneys with dormer-like backs.
Evidence: Brick walls, granite sills/lintels/quoins/beltcourse; front bays paired windows each floor grouped in terra-cotta architrave; tower clock faces each side, balustrade with urns, octagonal belfry (8 Tuscan columns, Palladian arches), ribbed ogee octagonal dome + weathervane; west side 7 bays/east 6, large two-storey arched windows rear bays; 1930s one-storey vault block rear.
Match: REASSIGNED to candidate 2 (cbf4097a) name-sim 1.00 'Warwick City Hall' dist 23.0m area 940.6m2 h11.27m. Rejected candidate 0 point-in-footprint Apponaug Branch Library and candidate 1 Warwick Center for the Arts (other district buildings; district point falls in library). Rejected Annex north. District complex: only City Hall modelled, other contributing buildings flagged not modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 11 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000079"; NAME="Warwick City Hall"; GERS="cbf4097a-2dfb-45d1-b704-a382fb830ba3"
ANG=11; EAVE=12.6; TOTAL=27.0
WALL=[0.45, 0.24, 0.19]; ROOF=[0.24, 0.23, 0.22]; ACCENT=[0.82, 0.78, 0.7]; TEXTURE="brick"
ANCHOR=(-71.4586225, 41.699371825)
FOOTPRINTS=[
 {'gersId': 'cbf4097a-2dfb-45d1-b704-a382fb830ba3', 'version': 2, 'outline': [[-71.4587386, 41.6994951], [-71.4587167, 41.6994101], [-71.4587977, 41.6993985], [-71.4587243, 41.6991137], [-71.4584328, 41.6991555], [-71.4585062, 41.6994403], [-71.4585209, 41.6994382], [-71.4585428, 41.6995232], [-71.4587386, 41.6994951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006c1a25f95bdd51c02b1b310e89d9444042284a9d5bdd51c0fdfe284586d94440b93e07f15cdd51c08c2fdae385d944405a982abd5bdd51c0c0d7c68e7cd944407ada86f656dd51c0c6a86bed7dd94440d980632a58dd51c091007f4287d9444014820b6858dd51c05c49e13087d944403e74e6c358dd51c08a65e9f989d944406c1a25f95bdd51c02b1b310e89d94440",-71.4586225,41.699371825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-13.8,10.9,-26.5,5.6,0,12.6)
    # stage-5 shallow mansard: steep lower tier + shallow upper hip
    s.roof_hip(-13.8,10.9,-26.5,5.6,12.6,14.8,2.2); s.roof_hip(-11.6,8.7,-24.3,3.4,14.8,15.7,3.0)
    s.walls(-13.8,-8.6,-26.5,-20.5,0,12.6); s.walls(5.7,10.9,-26.5,-20.5,0,12.6)
    s.roof_hip(-13.8,-8.6,-26.5,-20.5,12.6,14.6,1.7); s.roof_hip(5.7,10.9,-26.5,-20.5,12.6,14.6,1.7)
    s.walls(-5.2,2.3,-26.8,-19.8,0,19.5)
    s.walls(-6.9,9.7,5.6,15.2,0,5.2); s.roof_hip(-6.9,9.7,5.6,15.2,5.2,7.0,2.4)
    for u,v in ((-12.5,-12),(-12.5,0),(9.6,-12),(9.6,0),(-1.5,4.2)): s.chimney(u,v,13.2,16.2,w=1.0,mat="wall")
    # stage-2 identity/openings
    for u0 in (-12.4,-10.2,7.3,9.5):
        for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.0,11.0)):  # stage-5 attic row removed
            s.win(((u0-0.55,-26.5),(u0+0.55,-26.5)),0.5,0.9,h0,h1)
    s.win(((-3.2,-26.8),(0.3,-26.8)),0.5,2.2,2.2,7.6,"door")
    s.win(((-3.4,-26.8),(0.5,-26.8)),0.5,2.6,7.7,9.3,"arch")
    for u in (-3.4,0.5): s.win(((u-0.55,-26.8),(u+0.55,-26.8)),0.5,0.85,13.2,17.2)
    # stage-5 floored paired bays: 7 west / 6 east, regular rhythm each floor
    for v in (-23.0,-18.7,-14.4,-10.1,-5.8,-1.5,2.8):
        for dv in (-0.62,0.62):
            for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.0,11.0)):
                s.win(((-13.8,v+dv-0.45),(-13.8,v+dv+0.45)),0.5,0.8,h0,h1)
    for v in (-21,-16,-11,-6,-1,3.5):
        for dv in (-0.62,0.62):
            for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.0,11.0)):
                s.win(((10.9,v+dv-0.45),(10.9,v+dv+0.45)),0.5,0.8,h0,h1)
    for u in (-11,-7,-3,1,5,9): s.win(((u-0.7,5.6),(u+0.7,5.6)),0.5,1.0,5.0,10.5)
    # portico + tower identity
    for u in (-4.9,-2.75,-0.15,2.0): s.column(u,-29.3,2.2,10.6,r=0.34)  # stage-5 tetrastyle
    s.box(-5.9,3.0,-30.0,-26.6,10.6,11.7,mat="trim")
    for u in (-4.9,-2.75,-0.15,2.0): s.box(u-0.55,u+0.55,-29.85,-28.75,0,2.2,mat="wall")
    s.steps(((-3.2,-29.9),(0.3,-29.9)),0.5,w=4.2,top=2.2,n=6)
    s.win(((-3.2,-26.8),(0.3,-26.8)),0.5,2.3,16.2,18.9,"disc")
    s.win(((2.3,-24.6),(2.3,-22.0)),0.5,2.3,16.2,18.9,"disc"); s.win(((-5.2,-24.6),(-5.2,-22.0)),0.5,2.3,16.2,18.9,"disc")
    # stage-3 materials/refinement
    s.band(-13.8,10.9,-26.5,5.6,0,2.2,mat="accent",off=0.09); s.band(-13.8,10.9,-26.5,5.6,3.7,3.95,mat="trim",off=0.1)  # stage-5 basement+beltcourse; s.band(-13.8,10.9,-26.5,5.6,12.25,12.62,mat="trim",off=0.13)
    s.band(-5.2,2.3,-26.8,-19.8,19.15,19.55,mat="trim",off=0.14); s.band(-5.2,2.3,-26.8,-19.8,15.7,16.0,mat="accent",off=0.1)
    for a,b in [((-5.5,-27.1),(2.6,-27.1)),((-5.5,-19.5),(2.6,-19.5)),((-5.5,-27.1),(-5.5,-19.5)),((2.6,-27.1),(2.6,-19.5))]:
        s.rail((a,b),19.55,20.25,n=11)
    for u,v in ((-5.5,-27.1),(2.6,-27.1),(-5.5,-19.5),(2.6,-19.5)): s.cyl(u,v,0.32,20.25,21.0,seg=8)
    # stage-5 open belfry: 8 columns around a smaller core, arches each face
    s.cyl(-1.45,-23.3,1.85,19.55,23.2,seg=8)
    import math as _m
    for _i in range(8):
        _a=_m.radians(22.5+45*_i); s.column(-1.45+2.95*_m.cos(_a),-23.3+2.95*_m.sin(_a),19.55,23.2,r=0.22)
    for seg in [((-3.9,-26.15),(-0.9,-26.15)),((-3.9,-20.45),(-0.9,-20.45)),((0.4,-25.5),(0.4,-21.1)),((-3.3,-25.5),(-3.3,-21.1))]:
        s.win(seg,0.5,1.7,20.1,22.8,"arch")
    s.win(((-3.2,-19.8),(0.3,-19.8)),0.5,2.3,16.2,18.9,"disc")  # rear clock face
    for u,v in ((-12.5,-12),(-12.5,0),(9.6,-12),(9.6,0),(-1.5,4.2)):
        s.roof_gable(u-0.75,u+0.75,v+0.45,v+1.35,14.6,15.5,axis="u",over=0.08)  # chimney dormer backs
    s.band(-4.9,2.0,-26.75,-19.85,23.2,23.65,mat="trim",off=0.1)
    s.cone(-1.45,-23.3,3.35,23.65,25.6,seg=8); s.cone(-1.45,-23.3,2.0,25.3,27.0,seg=8)
    s.cyl(-1.45,-23.3,0.09,27.0,27.9,seg=6)
    for u in (-13.8,10.9):
        for v in (-26.5,5.6): s.box(u-0.35,u+0.35,v-0.35,v+0.35,3.9,12.25,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.6m/total 27.0m from documented storeys/form and nomination photos; Overture height 11.271611213684082.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
