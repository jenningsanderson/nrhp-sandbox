#!/usr/bin/env python3
"""St. Mary's Church and Cemetery (78000065), Crompton, Kent County, RI.
Evidence: 1845 wood-framed gable one-storey nave originally 30x50ft, white-painted shingles, fieldstone/granite foundation, four bays each side, flat-headed stained-glass windows; slender brick chimney SW corner (photo 1).
Evidence: 1856 chancel east + north/south gabled transepts (cruciform plan); 1859 square 45ft frame tower in front of west entrance with vestibule/choir loft/belfry, Italianate nearly-flat widely overhanging bracketed roof + low balustrade, Gothic pointed portal/windows/louvred belfry.
Evidence: Stone retaining wall/steps up from Church St at west front; cross on tower roof in photo 1.
Match: Chosen candidate 0 (2ec2e451) score 44.8, name 'Saint Mary Mission Church', polygon-overlap 1.00, area 409.2m2: cruciform/tower plan west tower + nave + transepts + east chancel/parish block converges; dist 118.8m is to cemetery/district point, not building. Rejected candidate 1 (173.7m2, unnamed, east) as ancillary building.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="78000065"; NAME="St. Mary's Church and Cemetery"; GERS="2ec2e451-bcca-4e03-8142-9b0a8925e6b9"
ANG=0; EAVE=5.6; TOTAL=13.7
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.93, 0.92, 0.88]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.46, 0.29, 0.23]; TEXTURE="shingle"
ANCHOR=(-71.51982882105263, 41.68725603157895)
FOOTPRINTS=[
 {'gersId': '2ec2e451-bcca-4e03-8142-9b0a8925e6b9', 'version': 4, 'outline': [[-71.5200547, 41.6873047], [-71.5200569, 41.687227], [-71.5198197, 41.6872233], [-71.5198208, 41.6871822], [-71.5197904, 41.6871817], [-71.5197909, 41.687166], [-71.5197629, 41.6871656], [-71.5197624, 41.6871829], [-71.5197368, 41.6871825], [-71.5197359, 41.6872121], [-71.5196653, 41.687211], [-71.5196621, 41.6873265], [-71.5197339, 41.6873276], [-71.5197331, 41.6873542], [-71.5198239, 41.6873556], [-71.519825, 41.6873176], [-71.519959, 41.6873197], [-71.5200067, 41.6873204], [-71.5200072, 41.687304], [-71.5200547, 41.6873047]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000006428829348e151c08c71b499f9d74440c963bc9c48e151c0cff6e80df7d7444042d4d8b944e151c04c46dfeef6d74440f5f175be44e151c059b21996f5d744409631f43e44e151c070f4e791f5d744408a100d4144e151c02976340ef5d74440254b9ccb43e151c0d677d90af5d74440316c83c943e151c06beff89bf5d74440c6a1235e43e151c017f19d98f5d74440a8435d5a43e151c02f75eb90f6d744406d173f3242e151c0c939b187f6d74440201ed32442e151c04a969350fad74440d8c7f95143e151c0b0d1cd59fad7444084c99e4e43e151c056e2f038fbd74440788b76cb44e151c0795caf44fbd744402aa913d044e151c08cfbea05fad74440b2101d0247e151c0c2b28817fad74440db8c2eca47e151c0d3ef671dfad74440cf6b47cc47e151c07a34d593f9d744406428829348e151c08c71b499f9d74440",-71.51982882105263,41.68725603157895)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-14.8,0.8,-3.6,7.0,0,5.6); s.roof_gable(-14.8,0.8,-3.6,7.0,5.6,9.0,axis="u")
    # stage-5 transept cut back to footprint notches; narrow south projection
    s.walls(0.3,8.0,-8.2,10.9,0,5.4); s.roof_gable(0.3,8.0,-8.2,10.9,5.4,8.8,axis="v")
    s.walls(3.15,5.52,-10.0,-8.2,0,5.0); s.roof_gable(3.15,5.52,-10.0,-8.2,5.0,7.4,axis="v")
    # stage-5 east chancel stepped down from parish block
    s.walls(7.7,10.5,-4.9,7.9,0,5.0); s.roof_gable(7.7,10.5,-4.9,7.9,5.0,7.6,axis="u")
    s.walls(10.5,13.8,-5.0,7.8,0,4.2); s.roof_gable(10.5,13.8,-5.0,7.8,4.2,6.4,axis="u")
    s.walls(-19.0,-14.8,-3.2,5.4,0,12.4); s.box(-19.55,-14.25,-3.75,5.95,12.4,12.85,mat="roof")
    s.chimney(-13.6,-2.6,6.5,10.0,w=0.7,mat="accent")
    # stage-2 identity/openings
    s.win(((-19.0,-0.6),(-19.0,2.8)),0.5,1.7,0.1,3.6,"gothic")
    for v in (-1.4,1.1,3.6):
        s.win(((-19.0,v-0.55),(-19.0,v+0.55)),0.5,0.85,4.6,8.6,"gothic")
    s.win(((-19.0,0.0),(-19.0,2.2)),0.5,1.5,9.2,11.9,"gothic")
    for u in (-11.5,-8.0,-4.5,-1.0):
        s.win(((u-0.7,-3.6),(u+0.7,-3.6)),0.5,1.0,1.6,4.6); s.win(((u-0.7,7.0),(u+0.7,7.0)),0.5,1.0,1.6,4.6)
    s.win(((3.55,-10.0),(5.15,-10.0)),0.5,1.1,1.7,4.7,"gothic"); s.win(((3.35,10.9),(4.95,10.9)),0.5,1.1,1.7,4.7,"gothic")  # stage-5 transept ends centred
    for u in (9.5,12.0): s.win(((u-0.7,-5.0),(u+0.7,-5.0)),0.5,0.95,1.3,3.6)
    s.steps(((-19.0,-0.6),(-19.0,2.8)),0.5,w=2.4,top=0.7,n=4)
    # stage-3 materials/refinement
    s.band(-19.0,-14.8,-3.2,5.4,8.85,9.1,mat="trim",off=0.1); s.band(-19.0,-14.8,-3.2,5.4,12.05,12.4,mat="trim",off=0.12)
    for a,b in [((-19.4,-3.6),(-14.4,-3.6)),((-19.4,5.8),(-14.4,5.8)),((-19.4,-3.6),(-19.4,5.8)),((-14.4,-3.6),(-14.4,5.8))]:
        s.rail((a,b),12.85,13.35,n=9)
    s.brackets(((-19.5,-3.6),(-14.3,-3.6)),12.4,n=10)
    s.box(-17.05,-16.75,0.95,1.25,12.85,14.15,mat="trim"); s.box(-17.45,-16.35,1.02,1.18,13.55,13.85,mat="trim")
    # stage-5 tower side Gothic windows, chancel Gothic windows, belfry louvres, retaining wall
    for u in (-17.9,-15.9):
        s.win(((u,-3.2),(u+1.1,-3.2)),0.5,0.85,4.6,8.6,"gothic"); s.win(((u,5.4),(u+1.1,5.4)),0.5,0.85,4.6,8.6,"gothic")
    for u in (8.6,9.7):
        s.win(((u-0.4,-4.9),(u+0.4,-4.9)),0.5,0.65,2.0,4.3,"gothic"); s.win(((u-0.4,7.9),(u+0.4,7.9)),0.5,0.65,2.0,4.3,"gothic")
    for h in (9.7,10.25,10.8,11.35): s.box(-19.14,-18.98,0.25,1.95,h,h+0.13,mat="trim")
    s.box(-21.3,-20.7,-4.2,6.2,0,1.15,mat="roof"); s.box(-21.42,-20.58,-4.2,6.2,1.15,1.32,mat="trim")
    s.band(-14.8,0.8,-3.6,7.0,0,0.7,mat="roof",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 13.7m from documented storeys/form and nomination photos; Overture height 3.0285916328430176.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
