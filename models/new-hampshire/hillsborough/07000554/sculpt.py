#!/usr/bin/env python3
"""Bedford Presbyterian Church (07000554), 4 Church Rd., Bedford.
Evidence: NPS Text+Photos: 1832 Federal/1894 Colonial Revival, 51x71ft single-story clapboard church facing east, deep Ionic portico (6 columns), pediment fanlight, 3-stage square tower (clock base, open belfry, octagonal drum, gold cushion roof, weathervane), N/S sides 3 bays paired 6/6 with semicircular fans, granite foundation; 1998 fellowship hall west linking 1870 vestry/parish house SW. Photos 1-3 viewed.
MATCH: confident merged-complex: score75.4 dist14.6 area1411.8; footprint is whole complex, church is east lobe (local x23-45,y2-18), fellowship/parish modelled low west/SW. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000554"; NAME='Bedford Presbyterian Church'; GERS="5976ab42-63d5-4d93-9e5e-1560ff127bcf"
ANG=0; EAVE=7.0; TOTAL=19.0
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.15, 0.15, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-71.5199609625, 42.945331270000004)
FOOTPRINTS=[{'gersId': '5976ab42-63d5-4d93-9e5e-1560ff127bcf', 'version': 5, 'outline': [[-71.5204214, 42.9452913], [-71.5204125, 42.9451209], [-71.5202955, 42.9451242], [-71.5202987, 42.9451851], [-71.5202509, 42.9451864], [-71.5202523, 42.9452135], [-71.5200894, 42.9452181], [-71.5200933, 42.9452944], [-71.5200597, 42.9452953], [-71.5200585, 42.9452726], [-71.5200211, 42.9452736], [-71.52002, 42.9452525], [-71.5199167, 42.9452554], [-71.519918, 42.9452798], [-71.5198822, 42.9452808], [-71.5198831, 42.9452978], [-71.5198324, 42.9452992], [-71.5198335, 42.9453209], [-71.5198063, 42.9453217], [-71.5198074, 42.9453426], [-71.5197569, 42.945344], [-71.5197576, 42.9453571], [-71.5194559, 42.9453655], [-71.5194575, 42.945396], [-71.5194055, 42.9453975], [-71.5194104, 42.9454913], [-71.5194669, 42.9454897], [-71.5194679, 42.9455078], [-71.519855, 42.9454968], [-71.5198511, 42.9454219], [-71.519892, 42.9454207], [-71.5198931, 42.9454412], [-71.520081, 42.9454359], [-71.5200797, 42.9454111], [-71.520184, 42.9454081], [-71.5201826, 42.9453805], [-71.5202488, 42.9453786], [-71.520247, 42.9453438], [-71.5202976, 42.9453424], [-71.5202951, 42.9452948], [-71.5204214, 42.9452913]]}]
UVPTS=[(-37.52, -4.42), (-36.79, -23.25), (-27.26, -22.89), (-27.52, -16.16), (-23.63, -16.01), (-23.74, -13.02), (-10.47, -12.51), (-10.78, -4.08), (-8.05, -3.98), (-7.95, -6.49), (-4.9, -6.37), (-4.81, -8.71), (3.61, -8.39), (3.5, -5.69), (6.42, -5.58), (6.34, -3.7), (10.48, -3.55), (10.39, -1.15), (12.6, -1.06), (12.51, 1.25), (16.63, 1.41), (16.57, 2.86), (41.16, 3.78), (41.03, 7.16), (45.26, 7.32), (44.86, 17.69), (40.26, 17.51), (40.18, 19.51), (8.63, 18.3), (8.95, 10.02), (5.62, 9.89), (5.53, 12.15), (-9.78, 11.57), (-9.68, 8.82), (-18.17, 8.49), (-18.06, 5.44), (-23.45, 5.23), (-23.31, 1.39), (-27.43, 1.23), (-27.23, -4.03)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000029000000de488f954ee151c0bf58294eff7845407ffb3a704ee151c00f22beb8f978454062307f854ce151c03fd46cd4f9784540af29eb924ce151c050954ad3fb784540bb4d6eca4be151c0de4f32defb784540cd8a4dd04be151c06d1e87c1fc784540c3ff0c2549e151c02b8b1de8fc7845409997683549e151c0c58b2a68ff784540eddd7aa848e151c00048b76fff784540706072a348e151c007674bb1fe784540b76e940648e151c0d7e2aeb9fe7845400551f70148e151c02bfbae08fe7845403bc9b15046e151c007af0221fe78454083a6255646e151c0e348b1edfe78454071b1fdbf45e151c0b3c414f6fe7845408f0fc4c345e151c089fdaf84ff784540ad591def44e151c0ad776e90ff7845406077baf344e151c0d6dc7646007945404eb0a48144e151c07dd92c4d0079454001ce418644e151c0ff417ffc00794540b4d771b243e151c023bc3d08017945403d7661b543e151c04dc5217601794540b68df5c33ee151c023a298bc017945405d8aabca3ee151c076e272bc0279454034f790f03de151c02e1c08c902794540f24c1e053ee151c08613e2db05794540b0b618f23ee151c0391a76ce0579454098744af63ee151c0748e4b660679454060eae74d45e151c0803c050a0679454089528c3d45e151c00ab6b69503794540ee5c18e945e151c010bba58b03794540a17ab5ed45e151c03f259d37047945405891d10149e151c06f7b270b0479454010b45dfc48e151c040e31d3b03794540c2f9d4b14ae151c0cf6ff32103794540b0bcf5ab4ae151c058e36c3a0279454021729fc14be151c04cab7c2a02794540e5b512ba4be151c0fa3c900601794540fd0b4e8e4ce151c0d6c2d1fa0079454038b1d1834ce151c0188a856bff784540de488f954ee151c0bf58294eff784540",-71.5199609625,42.945331270000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(23,42,2,18,0,7); s.roof_gable(23,42,2,18,7,10.8,axis='u',over=0.4)
    # fellowship hall constrained to the merged footprint's east/central lobe, abutting the church
    s.walls(0,23,0,16,0,5); s.roof_gable(0,23,0,16,5,7.6,axis='u',over=0.3)
    s.walls(-18,0,-2,9,0,4.5); s.roof_gable(-18,0,-2,9,4.5,6.8,axis='u',over=0.3)  # west link/vestry
    s.walls(-24,-8,-11,0,0,3.8); s.roof_gable(-24,-8,-11,0,3.8,5.6,axis='u',over=0.3)  # connector to parish house
    s.walls(-35,-24,-21,-6,0,4.5); s.roof_gable(-35,-24,-21,-6,4.5,7,axis='v',over=0.3)  # parish house, inside SW lobe, now connected
    s.box(42,45.3,3.6,16.4,6.6,7.3,mat='trim')
    s.walls(36,41,7.5,12.5,9,14); s.walls(36.6,40.4,8.1,11.9,14,16.8)
    s.cyl(38.5,10,1.9,16.8,18.0,seg=8); s.cone(38.5,10,2.1,18.0,19.0,mat='trim',seg=8)  # gold cushion roof (pale trim, was dark)


    for cu in (27.2,32.5,37.8):  # three bays: paired 6/6 sash under a semicircular fan
        for du in (-0.55,0.55):
            s.win(((23,18),(42,18)),(cu+du-23)/19,0.85,1.6,5.0); s.win(((42,2),(23,2)),(42-cu-du)/19,0.85,1.6,5.0)
        s.win(((23,18),(42,18)),(cu-23)/19,1.8,5.05,5.85,'arch'); s.win(((42,2),(23,2)),(42-cu)/19,1.8,5.05,5.85,'arch')
        s.win(((23,18),(42,18)),(cu-23)/19,1.4,0.3,1.2); s.win(((42,2),(23,2)),(42-cu)/19,1.4,0.3,1.2)
    s.win(((42,18),(42,2)),0.5,1.8,0.6,3.6,'door')
    s.win(((42,18),(42,2)),0.18,1.5,1.6,4.6); s.win(((42,18),(42,2)),0.82,1.5,1.6,4.6)
    for t in (0.2,0.4,0.6,0.8): s.win(((0,16),(23,16)),t,1.1,1.4,3.8); s.win(((23,0),(0,0)),t,1.1,1.4,3.8)
    for t in (0.3,0.7): s.win(((-18,9),(0,9)),t,1.0,1.3,3.4); s.win(((-35,-6),(-24,-6)),t,1.0,1.3,3.4)
    s.win(((-24,-11),(-8,-11)),0.5,1.1,0.2,2.6,'door')
    for seg in [((36,12.5),(41,12.5)),((41,7.5),(36,7.5)),((41,12.5),(41,7.5))]:
        s.win(seg,0.5,1.5,11.2,12.7,'disc')
        s.win(seg,0.5,1.6,14.6,16.4,'arch')


    for v in (4.3,6.5,8.7,11.3,13.5,15.7): s.column(44.9,v,0.6,6.6,0.32)
    s.box(42,45.3,3.6,16.4,7.3,7.9,mat='wall'); s.roof_gable(42,45.3,3.6,16.4,7.9,9.6,axis='u',over=0.25)
    s.win(((45.3,16.4),(45.3,3.6)),0.5,2.2,8.0,9.2,'disc')
    s.steps(((45.3,16.4),(45.3,3.6)),0.5,w=4.5,top=0.6,n=4)
    s.band(23,42,2,18,0,0.9,mat='accent',off=0.08); s.band(23,42,2,18,6.5,7.0,mat='trim',off=0.1)
    s.rail(((36,12.5),(41,12.5)),14.0,14.7,n=9); s.rail(((41,7.5),(36,7.5)),14.0,14.7,n=9)
    s.column(38.5,10,19.0,19.8,0.05,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 19.0m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
