#!/usr/bin/env python3
"""Belton Court (76000037), Barrington, Bristol County, RI.
Evidence: U-shaped complex facing south, built in stages 1905-28, rough granite masonry, segmental relieving arches, steep red-tiled gables, parapet gable ends with chimneys.
Evidence: 1905-06 east wing 2.5 stories, three cross-gable pavilions on east front, dormer bank behind, wraparound porch/porte cochere. 1927-28 larger north/west addition forms U court facing south, same massing/height/material, more medieval.
Evidence: North living wing: long gabled structure broken by two cross-gable pavilions front and rear; courtyard side pavilions flank crenellated central section fronted by stone porte cochere; four-story crenellated tower at northeast corner containing water tank. Western section stables/domestics; connecting one-story corridor and story-and-a-half library between wings.
Evidence: Photos: p.1 courtyard from south (north wing centre, tower right-of-centre, east wing right); east wing from southeast with stone porch, dormers, gable chimney.
Match: COMPLEX, partial model: reassigned from top candidate bfedb602 (score 67.7, 303.4m2) which is only the north fragment of the 1905 east wing, and baccdd8e (59.0, south fragment of same wing) - modelling either fragment alone would misrepresent the building. Chosen 407ad3ce score 47.5 dist 22.5m polygon-overlap 1.00 area 957.2m2, the complete 1927-28 north living wing including NE tower and courtyard projections, the largest and most identifiable single building of the U. East wing, west stable wing (292bf4b3/b0f6d505 fragments) and connecting library are NOT modelled and are flagged here; identity of modelled wing confident, complex completeness partial.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="76000037"; NAME="Belton Court"; GERS="407ad3ce-5207-41a2-905f-c8b7b3eddc11"
ANG=0; EAVE=8.0; TOTAL=16.0
WALL=[0.48, 0.44, 0.40]; ROOF=[0.50, 0.22, 0.16]; ACCENT=[0.20, 0.17, 0.15]; TEXTURE="stone"; TRIM=[0.60, 0.56, 0.50, 1]
ANCHOR=(-71.33237122727273, 41.760221618181816)
FOOTPRINTS=[
 {'gersId': '407ad3ce-5207-41a2-905f-c8b7b3eddc11', 'version': 4, 'outline': [[-71.3325124, 41.760281], [-71.3325131, 41.7603018], [-71.3328309, 41.7602964], [-71.3328264, 41.7601484], [-71.3326521, 41.7601514], [-71.3326509, 41.7601106], [-71.3325556, 41.7601122], [-71.332557, 41.7601582], [-71.3323494, 41.7601617], [-71.3323483, 41.7601257], [-71.3322691, 41.760127], [-71.3322704, 41.7601718], [-71.3321632, 41.7601736], [-71.332166, 41.7602648], [-71.3320963, 41.7602659], [-71.3320952, 41.76023], [-71.3320832, 41.7602302], [-71.3320866, 41.760341], [-71.3321709, 41.7603395], [-71.3321698, 41.7603027], [-71.3324003, 41.7602988], [-71.3323999, 41.7602829], [-71.3325124, 41.760281]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000ede016e247d551c0956247e350e14440767f06e547d551c0830bc39151e144404aa6f9194dd551c01ea2766451e14440b5cf19074dd551c0a90df38a4ce14440879c082c4ad551c01a811da44ce144400a1f00274ad551c0e52bdc4d4be144408286489748d551c03325485b4be1444093c3279d48d551c0a36428dd4ce1444018f66a3645d551c0fc9584fa4ce1444066d8cd3145d551c0b02c87cc4be144402b7e9de543d551c03ee76ed74be14440725b11eb43d551c0b52b3e4f4de14440d23b702942d551c02ca4575e4de14440f6b52e3542d551c06626625b50e14440d9e7d61041d551c0cb619c6450e1444026ca390c41d551c013b875374fe1444044e3e4d940d551c03d3723394fe14440269c27e840d551c06a6798da52e14440b40bbc4942d551c0b22d03ce52e1444002ee1e4542d551c0bec74f9951e144408f6be80b46d551c01298987851e1444065ec3a0a46d551c0a19a37f350e14440ede016e247d551c0956247e350e14440",-71.33237122727273,41.760221618181816)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 judge fix: PARTIAL complex - only the 1927-28 north wing is
    # modelled (east wing, west stable wing, connecting library are NOT;
    # no footprints/GERS for them in this record). Tower made compact/
    # square at NE corner, invented dormer banks removed, segmental-arch
    # openings, parapet gable ends with gable chimneys, porte cochere
    # centred between the courtyard pavilions.
    s.walls(-38.0,17.0,-7.0,8.5,0,8.0); s.roof_gable(-38.0,17.0,-7.0,8.5,8.0,12.0,axis="u")
    s.walls(-23.2,-15.3,-12.2,-7.0,0,8.0); s.roof_gable(-23.2,-15.3,-12.2,-1.0,8.0,11.2,axis="v")
    s.walls(1.9,8.5,-10.6,-5.5,0,8.0); s.roof_gable(1.9,8.5,-10.6,0.5,8.0,11.0,axis="v")
    s.walls(17.0,23.2,-5.3,6.2,0,8.0); s.roof_gable(17.0,23.2,-5.3,6.2,8.0,11.0,axis="u")
    s.walls(17.0,23.7,6.2,13.0,0,15.0)  # compact square NE tower, 6.7x6.8m
    s.box(17.25,23.45,6.45,12.75,15.0,15.28,mat="accent")  # flat cap inside crenellation
    for i in range(7):
        s.box(17.0+i*1.02,17.62+i*1.02,12.5,13.05,15.25,16.0,mat="wall")
        s.box(17.0+i*1.02,17.62+i*1.02,6.15,6.7,15.25,16.0,mat="wall")
        s.box(23.2,23.75,6.2+i*1.02,6.82+i*1.02,15.25,16.0,mat="wall")
        s.box(16.95,17.5,6.2+i*1.02,6.82+i*1.02,15.25,16.0,mat="wall")
    south=((-38.0,-7.0),(17.0,-7.0)); north=((17.0,8.5),(-38.0,8.5))
    for u in (-34,-29,-12,11,14.5):
        s.win(south,(u+38)/55,1.15,1.1,3.3,"arch"); s.win(south,(u+38)/55,1.1,4.5,6.9,"arch")
    for u in (-32,-24,-16,-8,0,8,14):
        s.win(north,(17-u)/55,1.1,1.1,3.3,"arch"); s.win(north,(17-u)/55,1.05,4.5,6.9,"arch")
    for seg in (((-23.2,-12.2),(-15.3,-12.2)),((1.9,-10.6),(8.5,-10.6))):
        for t in (0.28,0.72): s.win(seg,t,1.15,1.1,3.4,"arch"); s.win(seg,t,1.1,4.6,7.0,"arch")
        s.win(seg,0.5,0.95,8.6,10.1,"arch")
    for v in (8.2,11.2):
        s.win(((23.7,6.2),(23.7,13.0)),(v-6.2)/6.8,1.0,4.5,6.8,"arch")
        s.win(((23.7,6.2),(23.7,13.0)),(v-6.2)/6.8,1.0,9.5,12.2,"arch")
        s.win(((23.7,6.2),(23.7,13.0)),(v-6.2)/6.8,0.85,13.1,14.6,"arch")
    s.win(((17.0,6.2),(23.7,6.2)),0.5,1.2,10.8,13.6,"arch")
    s.win(((23.2,-5.3),(23.2,6.2)),0.35,1.1,1.1,3.3,"arch")
    s.win(((23.2,-5.3),(23.2,6.2)),0.35,1.05,4.5,6.9,"arch")
    # stone porte cochere centred between pavilions (centre u=-6.7)
    for u in (-9.2,-4.2): s.column(u,-10.2,0,4.1,r=0.34,mat="wall")
    s.box(-9.9,-3.5,-10.7,-6.9,4.1,4.65,mat="wall")
    s.win(((-9.9,-10.7),(-3.5,-10.7)),0.5,3.6,0.1,4.05,"arch")
    for i in range(7):  # crenellated central section above porte cochere
        s.box(-11.4+i*1.55,-10.7+i*1.55,-7.35,-6.85,8.0,8.75,mat="wall")
    s.band(-38.0,17.0,-7.0,8.5,0,0.7,mat="accent",off=0.09)
    s.band(17.0,23.7,6.2,13.0,0,0.7,mat="accent",off=0.09)
    # parapet gable end (west) stepped to roof slope + gable chimneys
    for i in range(8):
        f=i/7
        s.box(-38.3,-37.95,-7.0+7.75*f,-6.2+7.75*f,8.0+4.0*f,8.55+4.0*f,mat="wall")
        s.box(-38.3,-37.95,8.5-7.75*f,7.7-7.75*f,8.0+4.0*f,8.55+4.0*f,mat="wall")
    s.chimney(-37.9,0.75,10.6,13.7,w=1.25,mat="wall")
    s.chimney(23.0,0.45,10.4,13.6,w=1.2,mat="wall")
    s.chimney(-19.25,-11.5,9.4,12.4,w=1.1,mat="wall")  # pavilion gable chimneys
    s.chimney(5.2,-9.9,9.2,12.2,w=1.1,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m (2.5-3 stories), ridge 12.0m, four-story tower 15.0m with crenellation to 16.0m; Overture height 7.88m for this footprint corroborates eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light texture + wall baseColorFactor so wall colour actually
    # renders (texture-only wall fell back to beige); TRIM sets trim colour.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
