#!/usr/bin/env python3
"""Pontiac Mills (72000019), Warwick, Kent County, RI.
Evidence: 1863 centre mill: four storeys, long rectangular dark-red brick mass, massive projecting stair tower with belfry at centre of north elevation; dentilled brick cornice between 3rd/4th floors (remnant of truncated-gable roof), tower peaked roof removed.
Evidence: Later wings east-west along Pawtuxet River consistent fenestration/proportions, stucco-faced rubble scored as random ashlar with brick accents at openings; one-storey Lombard Romanesque connector/archway; clapboard gate house; 1866 company store two storeys brick, tall mansard, segmental dormers, paired modillion course.
Evidence: Photos viewed: company store from NE, west wing stucco detail, archway within complex. Complex of 38 buildings; matched footprint is the merged mill complex, modelled as its principal masses only, subsidiary buildings flagged not modelled.
Match: Chosen ea2c3f55 score 145.0 point-in-footprint dist 0 polygon-overlap 1.00 name-sim 1.00 'Pontiac Mills' area 6464.7m2. Identity: certain, footprint merged complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 18 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="72000019"; NAME="Pontiac Mills"; GERS="ea2c3f55-95e8-4971-972b-a1dfbad34bfc"
ANG=18; EAVE=15.0; TOTAL=17.5
WALL=[0.42, 0.2, 0.16]; ROOF=[0.28, 0.27, 0.26]; ACCENT=[0.12, 0.12, 0.13]; TEXTURE="brick"
ANCHOR=(-71.47031926666666, 41.72660849444444)
FOOTPRINTS=[
 {'gersId': 'ea2c3f55-95e8-4971-972b-a1dfbad34bfc', 'version': 2, 'outline': [[-71.4700386, 41.7265621], [-71.4701226, 41.7265416], [-71.470285, 41.7265943], [-71.470255, 41.7266487], [-71.4694543, 41.7268468], [-71.4692245, 41.7263298], [-71.469066, 41.7263674], [-71.4691929, 41.7266335], [-71.4692826, 41.7268218], [-71.4693853, 41.727053], [-71.4700666, 41.7268844], [-71.4700944, 41.7269468], [-71.4701925, 41.7269225], [-71.4701691, 41.7268699], [-71.4705084, 41.7267859], [-71.4705352, 41.7268461], [-71.4708365, 41.7267715], [-71.470826, 41.7267477], [-71.4718578, 41.7264934], [-71.4717976, 41.7263557], [-71.4717896, 41.7263378], [-71.4715354, 41.7264008], [-71.4715308, 41.7263904], [-71.4707648, 41.72658], [-71.4707417, 41.7265282], [-71.4706863, 41.7265419], [-71.4707196, 41.7264818], [-71.4704017, 41.7263837], [-71.4703466, 41.7264831], [-71.470174, 41.7264271], [-71.4701329, 41.7264977], [-71.4700215, 41.7265249], [-71.4699962, 41.7264696], [-71.4696727, 41.7265524], [-71.4697327, 41.7266831], [-71.4700562, 41.7266004], [-71.4700386, 41.7265621]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000025000000e3b6c71c15de51c0ad01a5fcffdc444012071a7d16de51c07d97ad50ffdc444029b3412619de51c0e2fac10a01dd4440f3716da818de51c0281719d302dd4440dc5d0c8a0bde51c0e399e15009dd4440d87e32c607de51c01c8ef85ff8dc4440986a662d05de51c0b6f0619bf9dc4440fc40a84107de51c0c956975302dd44403de5e2b908de51c08b822a7f08dd4440482ea4680ade51c0b6ba9c1210dd4440487c389215de51c07efc4a8c0add44401882d20616de51c047f7bd970cdd4440c49448a217de51c0001de6cb0bdd4440bf05234017de51c03079a8120add4440929f43cf1cde51c0d3d8035207dd44407ae7ab3f1dde51c0d25c024b09dd4440d7506a2f22de51c01a1538d906dd4440d106600322de51c0bbf8911106dd444033d70eeb32de51c043e158bcfddc444034958fee31de51c0b0613c39f9dc4440f2a501cd31de51c09f6c14a3f8dc4440007ad0a22dde51c0e5e48fb3fadc4440a143858f2dde51c06e10525cfadc4440e906af0221de51c0bef6cc9200dd44404397cba120de51c0954f45e0fedc4440374b6eb91fde51c03cd63153ffdc444084e5194520de51c0d2110a5bfddc4440e65ebb0f1bde51c07aec1d24fadc44403a32a0281ade51c061ccf165fddc44407d5bb05417de51c0cdb62e90fbdc444083914da816de51c0430f6be0fddc4440aeba0ed514de51c0669d96c4fedc4440a20ff16a14de51c0e4c4b2f4fcdc4440bd94151e0fde51c0486a46abffdc44402717be1910de51c02887aaf303dd44400d92996615de51c059a1ed3d01dd4440e3b6c71c15de51c0ad01a5fcffdc4440",-71.47031926666666,41.72660849444444)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    # stage-5: stucco wings (trim) distinct from centre-mill brick (wall);
    # subsidiary buildings of the 38-building complex not modelled (merged footprint)
    s.walls(-125.5,-36.0,9.0,27.4,0,13.5,mat="trim"); s.roof_gable(-125.5,-36.0,9.0,27.4,13.5,15.2,axis="u",gable="trim")
    s.walls(-36.0,20.7,-7.0,23.5,0,15.0); s.roof_gable(-36.0,20.7,-7.0,23.5,15.0,16.4,axis="u")
    s.walls(20.7,74.0,-4.2,22.8,0,13.0,mat="trim"); s.roof_gable(20.7,74.0,-4.2,22.8,13.0,14.6,axis="u",gable="trim")
    s.walls(49.0,90.8,-57.5,-4.2,0,9.5,mat="trim"); s.roof_hip(49.0,90.8,-57.5,-4.2,9.5,11.0,8.0)
    # stage-5: Lombard connector with a real archway opening (void + lintel + recessed panel)
    s.walls(-14.0,12.0,-22.8,-7.0,0,8.0); s.walls(26.0,49.0,-22.8,-7.0,0,8.0)  # brick connector (archway photo)
    s.box(12.0,26.0,-22.8,-7.0,6.2,8.0,mat="wall")  # brick lintel over opening
    s.box(12.0,26.0,-15.4,-14.6,0,6.2,mat="accent")  # recessed dark back panel
    s.roof_gable(-14.0,49.0,-22.8,-7.0,8.0,9.4,axis="u")
    # stage-5: projecting stair tower raised, with belfry stage + pyramid cap
    s.walls(-6.0,6.0,20.0,30.0,0,19.5)
    s.box(-6.4,6.4,19.6,30.4,18.9,19.5,mat="trim")  # tower cornice slab
    s.walls(-2.6,2.6,24.6,29.8,19.5,22.0)  # belfry
    s.pyramid(0.0,27.2,3.1,3.1,22.0,24.3); s.box(-0.18,0.18,27.02,27.38,24.3,25.1,mat="accent")
    # stage-5: company store extracted as distinct brick block at east end,
    # tall mansard (steep hip) clear of the stucco east wing
    s.walls(74.0,89.2,4.0,22.8,0,7.5); s.roof_hip(74.0,89.2,4.0,22.8,7.5,11.8,2.8)
    # stage-2 identity/openings
    # stage-5: dense regular mill bays (~3.2 m spacing)
    for (u0,u1,v,fl) in [(-120,-40,27.4,4),(-32,18,23.5,4),(25,72,22.8,4),(-120,-40,9.0,3),(-32,18,-7.0,3),(25,72,-4.2,3)]:
        n=max(3,int((u1-u0)/3.2))
        for i in range(n):
            u=u0+(u1-u0)*(i+0.5)/n
            for f in range(fl):
                s.win(((u0,v),(u1,v)),(u-u0)/(u1-u0),1.15,1.3+f*3.2,3.3+f*3.2,"arch")
    for f in range(4):
        s.win(((-6.0,30.0),(6.0,30.0)),0.5,1.4,1.6+f*3.8,3.8+f*3.8,"arch")
    s.win(((-6.0,30.0),(6.0,30.0)),0.5,2.2,0.1,3.4,"door")
    # stage-5: belfry arched openings; store segmental dormers (north, photo side), regular bays
    s.win(((-2.6,29.8),(2.6,29.8)),0.5,1.7,19.9,21.7,"arch")
    s.win(((2.6,24.6),(2.6,29.8)),0.5,1.7,19.9,21.7,"arch"); s.win(((-2.6,29.8),(-2.6,24.6)),0.5,1.7,19.9,21.7,"arch")
    for u in (77.5,81.6,85.7):
        s.dormer(u,22.8,"N",8.0,w=1.5,h=1.8,depth=1.7)
        s.win(((74.0,22.8),(89.2,22.8)),(u-74.0)/15.2,1.25,1.2,3.4,"arch"); s.win(((74.0,22.8),(89.2,22.8)),(u-74.0)/15.2,1.25,4.4,6.6,"arch")
    for _v in (8.0,13.4,18.8):
        s.win(((89.2,4.0),(89.2,22.8)),(_v-4.0)/18.8,1.25,1.2,3.4,"arch"); s.win(((89.2,4.0),(89.2,22.8)),(_v-4.0)/18.8,1.25,4.4,6.6,"arch")
    # stage-5: archway piers flanking the real opening, both faces
    for _u0,_u1 in ((11.6,12.4),(25.6,26.4)):
        s.box(_u0,_u1,-7.45,-6.75,0,6.2,mat="wall"); s.box(_u0,_u1,-23.05,-22.35,0,6.2,mat="wall")
    # stage-3 materials/refinement
    s.box(-36.0,20.7,23.4,23.65,11.1,11.45,mat="trim")  # dentilled cornice, north face
    s.box(-36.0,20.7,23.4,23.65,14.6,15.0,mat="trim")
    s.band(74.0,89.2,4.0,22.8,7.05,7.5,mat="trim",off=0.14)  # paired modillion course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Centre eave 15.0m (4 storeys) tower 17.5m; wings 12-14m, south/east additions 8-10m from storeys/photos; Overture height 8.4m/4 floors is a complex average, not centre total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()
