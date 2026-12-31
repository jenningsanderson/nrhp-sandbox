#!/usr/bin/env python3
"""Lippitt Mill (74000053), West Warwick, Kent County, RI.
Evidence: 1809-10 original 106x34ft, designed two stories+basement+attic, third story added in construction; wood-framed, wood shingles exterior, gable roof with continuously-windowed clerestory on NW/SE elevations, bell cupola above main entrance centre of NE elevation facing Main St, stair tower midway NW elevation.
Evidence: Later asphalt/asbestos shingles; much added on southern half: No.2 Mill, boiler/cloth/engine/wheel houses, picker/elevator tower (brick, western corner NW elevation), water-closet tower (brick, southern corner SE), office along Main NW of original.
Evidence: Photos: NE gable end shingled with cupola (square base, octagonal belfry, spire), sign band plain, long SE elevation regular windows + clerestory, brick tower at far end. Lettering not modelled.
Match: Chosen 4335e7a2 score 90.0 point-in-footprint dist 0 area 2516.7m2 (>=34); outline is original mill + southern additions + office merged. Identity: certain, footprint merged; original block modelled dominant, additions subordinate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -29 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000053"; NAME="Lippitt Mill"; GERS="4335e7a2-423c-44d2-8ed9-ddc11c5143b5"
ANG=-29; EAVE=11.0; TOTAL=17.8
WALL=[0.45, 0.38, 0.32]; ROOF=[0.3, 0.29, 0.27]; ACCENT=[0.28, 0.15, 0.12]; TEXTURE="shingle"  # stage-5: accent = brick towers/dark openings; walls shingled
ANCHOR=(-71.52673166999999, 41.71992707333334)
FOOTPRINTS=[
 {'gersId': '4335e7a2-423c-44d2-8ed9-ddc11c5143b5', 'version': 4, 'outline': [[-71.5268573, 41.7200094], [-71.5267012, 41.7199449], [-71.5269149, 41.7196569], [-71.5266357, 41.7195415], [-71.5266608, 41.7195078], [-71.5266197, 41.7194908], [-71.5266049, 41.7195107], [-71.5262785, 41.7193758], [-71.5261739, 41.7195168], [-71.5264716, 41.7196398], [-71.5264114, 41.719721], [-71.5266105, 41.7198033], [-71.5264639, 41.720001], [-71.5265953, 41.7200553], [-71.5266271, 41.7200124], [-71.5267585, 41.7200667], [-71.5265925, 41.7202904], [-71.5267034, 41.7203362], [-71.5267818, 41.7202305], [-71.5268229, 41.7202474], [-71.5268524, 41.7202076], [-71.5268155, 41.7201923], [-71.5268905, 41.7200912], [-71.5269336, 41.720109], [-71.5269461, 41.7200922], [-71.5270631, 41.7201405], [-71.5271188, 41.7200654], [-71.5270469, 41.7200358], [-71.5270788, 41.7199929], [-71.5269186, 41.7199267], [-71.5268573, 41.7200094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f0000002b4aae07b8e151c003e89c4429dc4440e530f378b5e151c004368c2727dc44409bd145f9b8e151c09deba0b71ddc4440fd193966b4e151c0b14e95ef19dc4440740580cfb4e151c0c41be3d418dc44407a3b1d23b4e151c0eee2474618dc444074da09e5b3e151c0a0cf36ed18dc4440a185048caee151c05544978114dc444090204bd5ace151c01776622019dc44407511f0b5b1e151c033f32e281ddc444076cf70b9b0e151c0499f56d11fdc4440bcce86fcb3e151c0c586b88322dc44409341a495b1e151c02d0b26fe28dc44408ceec5bcb3e151c0de67a6c52adc4440fdeb2642b4e151c0745bc75d29dc4440f6984869b6e151c025b847252bdc4440697407b1b3e151c0b7cfcf7932dc44404a6c2d82b5e151c0fd8f02fa33dc444031c802cbb6e151c0768a558330dc44402b926577b7e151c0b7031a1131dc44406cf420f3b7e151c0532a3cc32fdc4440a8e15b58b7e151c05faae3422fdc4440ad84ee92b8e151c09611cdf22bdc444078cab447b9e151c013471e882cdc44404e90227cb9e151c0678d30fb2bdc44406b5bde66bbe151c036035c902ddc4440d5c67d50bce151c097fd5f1a2bdc444053bdeb22bbe151c07f7912222adc44408e1ab8a8bbe151c0156d33ba28dc4440dda9ca08b9e151c03402e08e26dc44402b4aae07b8e151c003e89c4429dc4440",-71.52673166999999,41.71992707333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(3.0,15.5,-14.0,17.9,0,11.0); s.roof_gable(3.0,15.5,-14.0,17.9,11.0,14.6,axis="v")
    # stage-5: southern additions + office subordinated so 106x34ft original dominates
    s.walls(1.2,34.3,-35.0,-14.0,0,7.0); s.roof_gable(1.2,34.3,-35.0,-14.0,7.0,8.6,axis="u")
    s.walls(34.3,62.5,-35.0,-17.2,0,5.8); s.roof_hip(34.3,62.5,-35.0,-17.2,5.8,7.2,6.0)
    s.walls(-20.0,3.0,9.5,40.7,0,6.0); s.roof_gable(-20.0,3.0,9.5,40.7,6.0,7.6,axis="v")
    s.walls(-35.5,-13.5,-7.6,7.3,0,5.2); s.roof_gable(-35.5,-13.5,-7.6,7.3,5.2,6.6,axis="u")
    # stage-5: brick picker/elevator tower (accent=brick) + brick water-closet tower SE corner
    s.walls(0.5,6.0,-19.5,-13.5,0,15.0,mat="accent"); s.roof_hip(0.5,6.0,-19.5,-13.5,15.0,16.2,1.8)
    s.walls(13.5,17.5,-17.5,-13.5,0,12.5,mat="accent"); s.roof_hip(13.5,17.5,-17.5,-13.5,12.5,13.7,1.4)
    # stage-2 identity/openings
    # stage-5: denser regular fenestration on both long elevations
    for _i in range(12):
        v=-12.2+_i*2.65
        for f,h0 in ((0,1.4),(1,4.8),(2,8.2)):
            s.win(((15.5,-14.0),(15.5,17.9)),(v+14.0)/31.9,1.25,h0,h0+2.2)
            s.win(((3.0,17.9),(3.0,-14.0)),(17.9-v)/31.9,1.25,h0,h0+2.2)
    for u in (5.5,9.25,13.0):
        for h0 in (1.4,4.8,8.2):
            if not (u==9.25 and h0<8): s.win(((3.0,17.9),(15.5,17.9)),(u-3.0)/12.5,1.2,h0,h0+2.2)
    s.win(((3.0,17.9),(15.5,17.9)),0.5,1.6,0.1,3.2,"door"); s.win(((3.0,17.9),(15.5,17.9)),0.5,1.3,4.8,7.0,"door")
    s.win(((3.0,17.9),(15.5,17.9)),0.5,0.8,12.2,13.4)
    # stage-5: continuously-windowed clerestory on long NW/SE elevations only
    for _i in range(14):
        v=-12.8+_i*2.25
        s.win(((15.5,-14.0),(15.5,17.9)),(v+14.0)/31.9,1.7,10.18,10.92)
        s.win(((3.0,17.9),(3.0,-14.0)),(17.9-v)/31.9,1.7,10.18,10.92)
    # stage-5: prominent cupola above NE entrance — square base, octagonal belfry, spire
    s.box(6.9,11.6,12.2,16.9,13.8,16.2,mat="wall"); s.box(6.7,11.8,12.0,17.1,16.2,16.45,mat="trim")
    s.cyl(9.25,14.55,1.9,16.45,17.9,seg=8); s.cone(9.25,14.55,2.35,17.9,19.7,seg=8)
    s.box(9.1,9.4,14.4,14.7,19.7,20.4,mat="accent")
    for seg in (((7.6,16.9),(10.9,16.9)),((11.6,16.4),(11.6,12.7))):
        s.win(seg,0.5,1.1,14.6,15.9,"arch")
    for u in range(6,32,5):
        s.win(((1.2,-35.0),(34.3,-35.0)),(u-1.2)/33.1,1.2,1.4,3.6,"arch"); s.win(((1.2,-35.0),(34.3,-35.0)),(u-1.2)/33.1,1.2,4.8,7.0,"arch")
    s.box(5.2,13.3,17.85,18.05,6.9,7.6,mat="accent")  # plain sign band, no lettering
    # stage-3 materials/refinement
    s.band(3.0,15.5,-14.0,17.9,0,0.8,mat="accent",off=0.08)
    s.band(3.0,15.5,-14.0,17.9,10.85,11.05,mat="trim",off=0.09)
    s.band(1.2,34.3,-35.0,-14.0,6.8,7.0,mat="trim",off=0.08)
    # stage-5: tower windows read against brick
    for _h0 in (2.0,6.0,10.0,13.0):
        s.win(((0.5,-19.5),(6.0,-19.5)),0.5,1.1,_h0,_h0+1.9,"arch")
    for _h0 in (2.0,6.0,9.5):
        s.win(((17.5,-17.5),(17.5,-13.5)),0.5,1.0,_h0,_h0+1.8,"arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Original eave 11.0m (3 storeys+basement) ridge 14.6m cupola total 17.8m from photos; additions 7-9m, brick elevator tower 15m; Overture height 6.87m is merged average.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    import json as _j
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    _p.write_text(_j.dumps(_d,separators=(",",":")))
if __name__=="__main__":
    main()
